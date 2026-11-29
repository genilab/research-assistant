#!/usr/bin/env python3
## Research-assistant - validate project structure, inventories, and research workflows.
## skills/skill-validate/code/validate_project.py - run the full compatibility gate.
"""
AI instruction:
- Compare the current checkout with the pinned parent contracts and evidence.
- Run every independent check and return failure if any component fails.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "skills/document-maintain/code"))
sys.path.insert(0, str(ROOT / "skills/skill-maintain/code"))
import validate_layout
import validate_skill_catalog

REFERENCE = Path(__file__).with_name("standards")


def portable_files(root):
    """Check the inherited files even in a standalone clone without a parent checkout."""
    errors = []
    manifest = json.loads((REFERENCE / "portable-files.json").read_text())
    for name, digest in manifest.items():
        path = root / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            errors.append(f"{name}: missing or differs from the project integrity manifest")
    return errors


def documentation_identity(root):
    """Check shipped project guidance, including template text and link destinations."""
    errors = []
    candidates = []
    for directory, folders, files in os.walk(root):
        base = Path(directory)
        # The starter guide is project documentation. Topic records belong to the researcher.
        if base == root / "knowledge":
            folders.clear()
        else:
            folders[:] = sorted(name for name in folders
                                if (not name.startswith(".") or name == ".github")
                                and name not in {"__pycache__", "node_modules"}
                                and base / name != root / "temp")
        candidates.extend(base / name for name in files)
    for path in sorted(candidates):
        if not path.is_file() or path.suffix.lower() not in {".md", ".markdown", ".rst", ".txt", ".adoc", ".html", ".htm"}:
            continue
        if path.stem.casefold() in {"license", "licence", "copying", "notice"}:
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if path == root / "AGENTS.md" and re.fullmatch(r"#{1,6}\s+working agreements\s*#*\s*", line, re.I):
                errors.append(f"AGENTS.md:{number}: keep action-specific agreements in their owning skills")
            if re.search(r"team[ _-]?k(?![a-z])", line, re.I):
                errors.append(f"{path.relative_to(root)}:{number}: use the configured project identity")
    return errors


def configuration(root):
    """Check profile values and the research project's identity in the actual YAML header."""
    definitions = root / "assets/core/definitions.md"
    if not definitions.is_file():
        return ["assets/core/definitions.md: cannot verify identity, profile and source-only skills"]
    header = re.match(r"\A---\n(.*?)\n---\n", definitions.read_text(), re.S)
    config = yaml.safe_load(header[1]) if header else None
    if not isinstance(config, dict):
        return ["assets/core/definitions.md: expected a YAML configuration mapping"]
    errors = []
    if config.get("project") != "Research-assistant" or config.get("release_profile") != "public":
        errors.append("Project identity or release profile disagrees with the public Research-assistant configuration")
    destination = str(config.get("project_github", "")).removesuffix(".git")
    if destination.lower() not in {"git@github.com:genilab/research-assistant",
                                   "https://github.com/genilab/research-assistant"}:
        errors.append("Project GitHub destination differs from the configured repository")
    names = config.get("source_only_skills")
    if not isinstance(names, list) or any(not isinstance(n, str) or not re.fullmatch(r"[a-z0-9-]+", n) or
            not (root / "skills" / n / "SKILL.md").is_file() for n in names):
        errors.append("source_only_skills must list existing packages or be empty")
    register = (root / "assets/core/requirements.md").read_text()
    ids = set(re.findall(r"^\| (R\d+)\.", register, re.M))
    for plan in root.glob("skills/*/docs/plan.md"):
        alignment = re.search(r"^Project requirements: (R\d+(?:, R\d+)*)$", plan.read_text(), re.M)
        if not alignment or not set(alignment[1].split(", ")) <= ids:
            errors.append(f"{plan.relative_to(root)}: missing or unknown project requirement")
    return errors


def public_routes(instructions, errors):
    """Select the dispatcher rows published under Available actions."""
    dispatcher = instructions.partition("### Action dispatcher\n")[2].split("\n## ", 1)[0]
    rows = validate_layout.check_table(dispatcher, validate_layout.DISPATCH, "AGENTS.md", errors)
    return [row for row in rows if row[0] == "Research" or row[:2] == ["Project", "Public maintenance"]]


def research_routes(root):
    """Compare all published actions and their owners with the dispatcher."""
    errors = []
    routes = public_routes((root / "AGENTS.md").read_text(), errors)
    readme = (root / "README.md").read_text().partition("## Available actions")[2].split("\n## ", 1)[0]
    advertised = re.findall(r"^- `([^`]+)`", readme, re.M)
    actions = [row[2].strip("`") for row in routes]
    if not advertised or sorted(actions) != sorted(advertised) or len(actions) != len(set(actions)):
        errors.append("Research dispatcher and public inventory differ")
    for row, action in zip(routes, actions):
        owner = re.fullmatch(r"\[[^\]]+\]\((skills/[\w-]+/SKILL\.md)\)", row[4])
        path = root / owner[1] if owner else None
        if not path or not path.is_file() or action not in " ".join(path.read_text().split()):
            errors.append(f"AGENTS.md: expected one owning skill that declares {action}")
    return errors


def knowledge_index(root):
    """Reconcile topic directories in both directions and validate the inherited topic schema."""
    knowledge = root / "knowledge"
    master = knowledge / "INFO.md"
    if not master.is_file():
        return ["knowledge/INFO.md: missing topic index"]
    section = re.search(r"^## Knowledge topics\n(.*?)(?=^## |\Z)", master.read_text(), re.M | re.S)
    if not section:
        return ["knowledge/INFO.md: missing Knowledge topics section"]
    listed = sorted(re.findall(r"\]\(([^()]+?)/?\)", section[1]))
    topics = sorted(p for p in knowledge.iterdir() if p.is_dir() and not p.name.startswith("."))
    errors = []
    if listed != [p.name for p in topics]:
        errors.append("knowledge/INFO.md: listed topics differ from the folder inventory or contain duplicates")
    for topic in topics:
        required = [f"{topic.name}_{suffix}.md" for suffix in ("ideas", "info", "refs")]
        required.extend(f"{sub}/INFO.md" for sub in ("papers", "experiments", "publications"))
        if not (topic / "references").is_dir():
            errors.append(f"knowledge/{topic.name}/references/: missing source directory")
        index = topic / "INFO.md"
        body = index.read_text() if index.is_file() else ""
        for filename in required:
            if not (topic / filename).is_file() or f"]({filename})" not in body:
                errors.append(f"knowledge/{topic.name}/{filename}: missing file or topic-index link")
    return errors


def readme_format(body, public_actions, badge_labels, license_files=()):
    """Check the public README layout and reconcile its action list with the catalog."""
    errors = []
    if re.search(r"\bTeamK\b", body, re.I):
        errors.append("README.md: use the project’s independent identity in public copy")
    headings = ["## Overview", "### Why do we need this?", "## Getting started", "## Available actions"]
    actual = re.findall(r"^#{2,3} .+$", body, re.M)
    required = headings[:3] + ["### Saving your copy", "### Keeping it up to date", headings[3]]
    if actual not in (required, required + ["## Examples"]):
        errors.append("README.md: expected Overview, bulleted rationale, Getting started with backup and update subsections, and Available actions")

    top = body.partition("## Overview")[0]
    header = re.fullmatch(
        r'\s*<h1 align="center">[^<>\n]+</h1>\s*'
        r'<p align="center">[^<>\n]+</p>\s*'
        r'!\[[^\]\n]+\]\([^\n)]+\)\s*(.*)', top, re.S,
    )
    if not header:
        errors.append("README.md: center the title and tagline above the overview infographic")
    after_diagram = header[1] if header else ""
    row = re.fullmatch(r'\s*<p align="center">\s*(.*?)</p>\s*', after_diagram, re.S)
    content = row[1] if row else ""
    badges = re.findall(r'<img\b[^>]*>', content)
    labels = [match[1] for badge in badges if (match := re.search(r'\balt="([^"]+)"', badge))]
    sources = [match[1] for badge in badges if (match := re.search(r'\bsrc="([^"]+)"', badge))]
    expected = list(badge_labels)
    if labels and labels[-1].startswith("License: "):
        linked = re.search(r'<a href="([^"]+)">\s*<img\b[^>]*>\s*</a>\s*$', content)
        if linked and linked[1] in license_files:
            expected.append(labels[-1])
    if labels != expected or len(badges) != len(expected) or len(set(sources)) != len(expected):
        errors.append("README.md: center the applicable Agent Skills, Python version, skill count and evidenced license badges in order")

    overview = body.partition(headings[0])[2].partition(headings[1])[0]
    if not re.search(r'<p align="center">\s*<strong>[^<>]+→[^<>]+</strong>\s*</p>', overview):
        errors.append("README.md: introduce the operating cycle as a centered bold sequence of stages")
    rationale = body.partition(headings[1])[2].partition(headings[2])[0].strip()
    intro, separator, benefits = rationale.partition("\n- ")
    entries = benefits.split("\n- ")
    if not separator or not intro.strip() or not all(re.match(r"\*\*[^*]+\*\*\s+\S", item) for item in entries):
        errors.append("README.md: introduce the benefit list and give each bullet a bold lead and explanation")
    actions = body.partition(headings[3])[2].partition("## Examples")[0]
    items = re.findall(r"^- `([^`\n]+)` [a-z][^\n]*$", actions, re.M)
    if not public_actions or sorted(items) != sorted(public_actions):
        errors.append("README.md: write each public prompt once as the subject of a sentence under Available actions")
    tail = actions.partition("\n- ")[2].splitlines()
    if any(line.strip() and not line.startswith(("- ", "  ")) for line in tail[1:]):
        errors.append("README.md: the Available actions list contains a footer or non-list entry")
    return errors


def documentation(root):
    """Resolve authored relative links and confirm the public README embeds a shipped diagram."""
    errors = []
    diagram = False
    readme = root / "README.md"
    if not readme.is_file():
        return ["README.md: missing public README"]
    agents = root / "AGENTS.md"
    routes = agents.read_text() if agents.is_file() else ""
    public_actions = [row[2].strip("`") for row in public_routes(routes, errors)]
    guide = root / "skills/skill-validate/docs/full-validation.md"
    version = re.search(r"Python (\d+\.\d+) or later", guide.read_text()) if guide.is_file() else None
    labels = ["Agent Skills"]
    if version:
        labels.append(f"Python: {version[1]}+")
    labels.append(f"Skills: {len(list((root / 'skills').glob('*/SKILL.md')))}")
    licenses = {p.name for p in root.iterdir() if p.is_file() and p.stem.upper() in {"LICENSE", "LICENCE", "COPYING"}}
    errors.extend(readme_format(readme.read_text(), public_actions, labels, licenses))
    areas = [root / n for n in ("assets", "skills", "knowledge")]
    documents = list(root.glob("*.md"))
    for area in areas:
        documents.extend(area.rglob("*.md"))
    for doc in documents:
        # Template links resolve in their destination; preserved research sources are inputs.
        if "template" in doc.stem or (root / "knowledge" in doc.parents and "references" in doc.parts):
            continue
        body = re.sub(r"(?ms)^\s*```[^\n]*\n.*?^\s*```[^\n]*$", "", doc.read_text())
        for link in re.finditer(r'(!?\[[^\]\n]*\]\()([^)\n]+)\)|(<img\b[^>]*?\bsrc=")([^"]+)"', body):
            href = link[2] or link[4]
            if "{" in href or href.startswith("#") or urlsplit(href).scheme:
                continue
            path = (doc.parent / unquote(urlsplit(href).path)).resolve()
            if Path(href).is_absolute() or not path.is_relative_to(root) or not path.exists():
                errors.append(f"{doc.relative_to(root)}: unresolved local target {href}")
            elif doc == readme and (link[1] or "").startswith("!") and path.is_relative_to(root / "assets/diagrams"):
                diagram |= path.is_file() and path.suffix.lower() in {".svg", ".png", ".jpg", ".jpeg", ".webp"}
    if not diagram:
        errors.append("README.md: a local project overview image under assets/diagrams/ must be embedded")
    return errors


def reference_layout(root, baseline):
    """Verify structure locally and, on request, check the supplied reference revision."""
    if baseline is None or (baseline / ".github/workflows/project-standards.yml").is_file():
        return validate_layout.validate(root, baseline)
    errors = validate_layout.validate(root)
    manifest = json.loads((REFERENCE / "reference-files.json").read_text())
    for name, digest in manifest.items():
        path = baseline / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            errors.append(f"{name}: supplied reference differs from the recorded revision")
    return errors


def run_full(root, baseline=None):
    """Run structural, domain, inventory and executable gates without stopping at the first failure."""
    failures = []
    def assess(label, check):
        try:
            errors = check()
        except (OSError, ValueError, yaml.YAMLError) as exc:
            errors = [str(exc)]
        print(f"{'FAILED' if errors else 'PASS'}  {label}", flush=True)
        for error in errors:
            print(f"  {error}", flush=True)
        if errors:
            failures.append(label)

    def command(args):
        result = subprocess.run([sys.executable, "-B", *map(str, args)], cwd=root)
        return [f"exit {result.returncode}"] if result.returncode else []

    assess("Project layout v1", lambda: reference_layout(root, baseline))
    assess("Portable file integrity", lambda: portable_files(root))
    assess("Project configuration", lambda: configuration(root))
    assess("Skill packages and skills index", lambda: validate_skill_catalog.validate(root))
    assess("Dispatcher coverage of public actions", lambda: research_routes(root))
    assess("Master index freshness", lambda: command(["skills/info-maintain/code/render_master_index.py", "--check"]))
    assess("Research topic inventory", lambda: knowledge_index(root))
    assess("Project documentation identity", lambda: documentation_identity(root))
    assess("Project links and public documentation", lambda: documentation(root))
    for label, script in [
        ("Research package requirements and roles", "skills/skill-validate/code/validate_catalog.py"),
        ("Writing and skill catalog", "skills/document-maintain/code/validate_writing.py"),
        ("Managed source documentation", "skills/code-document/code/validate_code_documentation.py"),
    ]:
        assess(label, lambda: command([script]))

    def catalog_freshness():
        result = subprocess.run([sys.executable, "-B", "skills/info-maintain/code/render_skills_info.py"],
                                cwd=root, stdout=subprocess.PIPE)
        if result.returncode or result.stdout != (root / "skills/INDEX.md").read_bytes():
            return ["skills/INDEX.md differs from the current package triggers, descriptions or validation records"]
        return []
    assess("Research catalog freshness", catalog_freshness)
    suites = sorted({p.parent for p in (root / "skills").rglob("test_*.py")})
    if not suites:
        assess("Executable test discovery", lambda: ["No package tests discovered"])
    for suite in suites:
        assess(str(suite.relative_to(root)), lambda: command(["-m", "unittest", "discover", "-s", suite]))
    print(f"Overall {'FAILED' if failures else 'PASS'} ({len(failures)} failed gates)")
    return int(bool(failures))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, help="also compare against a supplied reference checkout")
    args = parser.parse_args()
    sys.exit(run_full(ROOT, args.baseline))
