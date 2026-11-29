#!/usr/bin/env python3
## Research-assistant - maintain the portfolio and knowledge inventories.
## skills/info-maintain/code/render_master_index.py - render or check the root project index.
"""AI instruction:
- Build the index from topic overviews and their publication registers.
- Validate every input before replacing the index and preserve source records.
"""
import argparse
import os
import re
import tempfile
from pathlib import Path
from urllib.parse import quote, unquote

import yaml

REGISTER = ["Publication", "Kind", "Stage", "Purpose or corpus", "Date"]
ACTIVE = {"proposal", "outline", "draft", "in review", "reviewed", "revision", "submitted"}
CLOSED = {"completed", "published", "withdrawn", "archived", "superseded"}


def cell(text):
    """Escape literal table delimiters without doubling existing escapes."""
    return text.replace(r"\|", "|").replace("|", r"\|")


def link(label, path):
    """Render one local file link relative to the root index."""
    label = cell(label).replace("[", r"\[").replace("]", r"\]")
    return f"[{label}]({quote(path.as_posix(), safe='/.-_')})"


def publication_rows(folder):
    """Read a publication register, allowing an older empty topic to remain empty."""
    register = folder / "INFO.md"
    lines = register.read_text().splitlines()
    rows = [[c.strip() for c in re.split(r"(?<!\\)\|", line.strip()[1:-1])]
            for line in lines if line.strip().startswith("|") and line.strip().endswith("|")]
    if not rows and not any(p != register and p.is_file() for p in folder.iterdir()) and not any("](" in line for line in lines):
        return []
    if len(rows) < 2 or rows[0] != REGISTER or len(rows[1]) != len(REGISTER) or not all(
        re.fullmatch(r":?-{3,}:?", item) for item in rows[1]
    ):
        raise ValueError(f"{register}: reconcile the publication table using the index format guide")
    entries = []
    seen = set()
    for row in rows[2:]:
        if len(row) != len(REGISTER):
            raise ValueError(f"{register}: incomplete publication row")
        reference, kind, stage, _, _ = row
        target = re.fullmatch(r"\[(.+)\]\(([^)]+)\)", reference)
        if not target:
            raise ValueError(f"{register}: expected a local publication link in {reference}")
        path = (folder / unquote(target[2])).resolve()
        if path in seen or not path.is_relative_to(folder) or not path.is_file() or path == register:
            raise ValueError(f"{register}: duplicate, missing or invalid publication target {target[2]}")
        seen.add(path)
        if kind.casefold() not in {"paper", "report", "other"}:
            raise ValueError(f"{register}: unknown publication kind {kind}")
        if kind.casefold() == "paper" and stage.casefold() not in ACTIVE | CLOSED:
            raise ValueError(f"{register}: unknown paper stage {stage}")
        entries.append((target[1], path, kind.casefold(), stage))
    unregistered = sorted(p.name for p in folder.glob("*.md")
                          if p != register and p.resolve() not in seen)
    if unregistered:
        raise ValueError(f"{register}: missing publication rows for {', '.join(unregistered)}")
    return entries


def table(heading, headers, rows):
    """Render a header-only table for an empty inventory."""
    return [f"## {heading}", "", "| " + " | ".join(headers) + " |",
            "| " + " | ".join("---" for _ in headers) + " |",
            *("| " + " | ".join(row) + " |" for row in rows)]


def render(root):
    """Collect all three inventories in stable topic and publication order."""
    root = root.resolve()
    definitions = (root / "assets/core/definitions.md").read_text()
    header = re.match(r"\A---\n(.*?)\n---(?:\n|$)", definitions, re.S)
    config = yaml.safe_load(header[1]) if header else None
    name = config.get("project") if isinstance(config, dict) else None
    if not isinstance(name, str) or not name.strip() or len(name.strip().splitlines()) != 1:
        raise ValueError("assets/core/definitions.md: expected a single-line project name")
    project_title = f"# {name.strip()} — Project Index"
    papers, reports, topics = [], [], []
    for topic in sorted((root / "knowledge").iterdir()):
        if not topic.is_dir() or topic.name.startswith("."):
            continue
        overview = topic / "INFO.md"
        directory = topic / "publications"
        if not overview.resolve().is_relative_to(root) or not (directory / "INFO.md").resolve().is_relative_to(root):
            raise ValueError(f"{topic}: topic records must be local to the project")
        body = overview.read_text()
        title = re.search(r"^# (.+)$", body, re.M)
        if not title:
            raise ValueError(f"{overview}: missing topic title")
        topic_link = link(title[1], overview.relative_to(root))
        scope = re.search(r"^## Scope\s*\n(.*?)(?=^#|\Z)", body, re.M | re.S)
        summary = " ".join(scope[1].split()) if scope else ""
        topics.append((topic_link, cell(summary or "Scope not recorded.")))
        for name, path, kind, stage in sorted(publication_rows(directory), key=lambda r: (r[0].casefold(), r[1])):
            artifact = link(name, path.relative_to(root))
            if kind == "paper" and stage.casefold() in ACTIVE:
                papers.append((artifact, topic_link, stage))
            elif kind == "report":
                reports.append((artifact, topic_link))
    return "\n".join([project_title, "",
        *table("Papers in progress", ["Paper", "Topic", "Stage"], papers), "",
        *table("Knowledge reports", ["Report", "Topic"], reports), "",
        *table("Knowledge topics", ["Topic", "Scope"], topics), ""])


def main():
    """Print, verify or atomically replace the generated index."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path(__file__).resolve().parents[3])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    dest = args.project / "INDEX.md"
    try:
        output = render(args.project)
        if args.check:
            if dest.read_text() != output:
                raise ValueError("INDEX.md is stale. Refresh it from the topic and publication records.")
        elif args.write:
            with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as tmp:
                scratch = Path(tmp.name)
            try:
                scratch.write_text(output)
                scratch.chmod(dest.stat().st_mode & 0o777 if dest.exists() else 0o644)
                os.replace(scratch, dest)
            finally:
                scratch.unlink(missing_ok=True)
        else:
            print(output, end="")
    except (ValueError, OSError, yaml.YAMLError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
