"""Check Research-assistant's public actions, package catalog and artifact indexes."""

from collections import Counter
from pathlib import Path
import argparse
import re
from urllib.parse import unquote, urlsplit


def md_targets(line):
    return re.findall(r"\[[^\]]*\]\(([^)]+)\)", line)


COLUMNS = {
    "Research portfolio": ["Main research interest", "Scope", "Status"],
    "Research records": ["Type", "Record", "Topics", "Status"],
    "Curated references": ["Reference", "Year", "Topics", "Notes"],
    "Manuscripts": ["Manuscript", "Type", "Evidence status", "Stage"],
}


def rows(text, heading):
    section = re.search(r"^## " + re.escape(heading) + r"\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if section is None:
        raise ValueError(f"missing table section {heading}")
    lines = [line for line in section[1].splitlines() if line.startswith("|")]
    if len(lines) < 2 or [cell.strip() for cell in lines[0].strip("|").split("|")] != COLUMNS[heading]:
        raise ValueError(f"{heading}: missing or incompatible table header")
    return lines[2:]


def compare(label, actual, expected, errors):
    delta = Counter(actual)
    wanted = Counter(expected)
    for key in sorted(delta.keys() | wanted.keys()):
        if delta[key] != wanted[key]:
            errors.append(f"{label}: {key} occurs {delta[key]} times, expected {wanted[key]}")


def validate(root):
    errors = []
    catalog = (root / "skills/INDEX.md").read_text()
    dispatcher = (root / "AGENTS.md").read_text()
    readme = (root / "README.md").read_text()
    packages = {p.parent.name for p in root.glob("skills/*/SKILL.md")}
    compare("catalog", re.findall(r"\]\(([\w-]+)/SKILL\.md\)", catalog), packages, errors)
    compare("catalog evidence", re.findall(r"\]\(([\w-]+)/docs/validation\.md\)", catalog), packages, errors)
    compare("skill owners", set(re.findall(r"\]\(skills/([\w-]+)/SKILL\.md\)", dispatcher)), packages, errors)

    public = re.findall(r"^\| Research \| (?!Knowledge basics \|)[^|]+ \| ([^|]+?) \|", dispatcher, re.M)
    advertised = re.findall(r"^\| [^|]+ \| `([^`]+)` \|", readme, re.M)
    compare("public research actions", advertised, public, errors)
    requirements = (root / "assets/docs/requirements.md").read_text()
    ids = re.findall(r"^\| (R\d+)\.", requirements, re.M)
    compare("requirement coverage in catalog", set(re.findall(r"\bR\d+\b", catalog)), ids, errors)

    for file in root.rglob("*.md"):
        if ".git" in file.parts:
            continue
        fence = None
        for line in file.read_text().splitlines():
            mark = re.match(r"^\s*(`{3,}|~{3,})", line)
            if mark:
                if fence is None:
                    fence = mark[1]
                elif mark[1].startswith(fence):
                    fence = None
                continue
            if fence:
                continue
            for target in md_targets(re.sub(r"`[^`]*`", "", line)):
                parts = urlsplit(target)
                if parts.scheme or not parts.path:
                    continue
                if not (file.parent / unquote(parts.path)).exists():
                    errors.append(f"{file.relative_to(root)}: broken link {target}")

    kb = root / "knowledge"
    research = kb / "research"
    interests = [p for p in kb.glob("*") if p.is_dir() and p.name not in {"research", "references"}]
    tables = {
        "Research portfolio": [p / "info.md" for p in interests],
        "Research records": [p for kind in ("ideas", "questions", "hypotheses", "lines", "experiments")
                             for p in (research / kind).glob("*.md")],
        "Curated references": list((kb / "references").glob("*.md")),
        "Manuscripts": list((research / "manuscripts").glob("*.md")),
    }
    index = (root / "INDEX.md").read_text()
    for heading, paths in tables.items():
        # Only the artifact cell denotes ownership. Other cells may link to a topic.
        col = 2 if heading == "Research records" else 1
        links = []
        try:
            records = rows(index, heading)
        except ValueError as error:
            errors.append(str(error))
            continue
        for row in records:
            cells = re.split(r"(?<!\\)\|", row)
            if len(cells) != len(COLUMNS[heading]) + 2:
                errors.append(f"{heading}: malformed row {row}")
                continue
            links.extend(md_targets(cells[col]))
            if len(md_targets(cells[col])) != 1:
                errors.append(f"{heading}: expected one artifact link in {cells[col]}")
        compare(heading, [(root / dest).resolve() for dest in links],
                [path.resolve() for path in paths], errors)
    return errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path(__file__).resolve().parents[3])
    args = parser.parse_args()
    problems = validate(args.project.resolve())
    if problems:
        raise SystemExit("\n".join(problems))
    print("Public actions, skill owners, catalog coverage, local links and four artifact indexes agree.")
