#!/usr/bin/env python3
## Research-assistant - topic-based academic research.
## skills/info-maintain/code/render_skills_info.py - render the skills catalog.
"""
AI instruction:
- Render the catalog from package metadata and recorded QA status.
- Preserve historical QA formats and report missing evidence as PENDING.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import yaml


def status(qa: Path) -> str:
    """Return current QA status, retaining PENDING when evidence is absent."""
    if not qa.is_file():
        return "PENDING"
    match = re.search(
        r"(?:^Overall status:\s*|^Status:\s*|^- Overall status:\s*|Overall status\s*\|\s*)([A-Z]+)\b",
        qa.read_text(), re.M,
    )
    return match.group(1) if match else "PENDING"


def metadata(skill: Path) -> dict:
    """Read one skill's supported YAML front matter."""
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    front = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not front:
        raise ValueError(f"{skill.name}: missing front matter")
    data = yaml.safe_load(front.group(1))
    if not isinstance(data, dict) or data.get("name") != skill.name:
        raise ValueError(f"{skill.name}: folder and metadata name differ")
    triggers = re.findall(r"^Catalog action: (.+)$", text, re.M)
    if len(triggers) != 1 or not data.get("description"):
        raise ValueError(f"{skill.name}: expected a description and one catalog action")
    data["trigger"] = triggers[0]
    return data


def render(project: Path) -> str:
    """Render the four-column skills index from the packages and their evidence."""
    skills = project / "skills"
    rows = ["# Skills index", "", "| Skill | Trigger | Short description | Requirement alignment |", "| --- | --- | --- | --- |"]
    for skill in sorted(path for path in skills.iterdir() if (path / "SKILL.md").is_file()):
        data = metadata(skill)
        evidence = f"{skill.name}/docs/validation.md"
        plan = (skill / "docs/plan.md").read_text()
        alignment = re.search(r"^Project requirements: (R\d+(?:, R\d+)*)$", plan, re.M)
        if not alignment:
            raise ValueError(f"{skill.name}: plan must name the project requirements it serves")
        result = status(skills / evidence)
        rows.append(
            f"| [{skill.name}]({skill.name}/SKILL.md) | {data['trigger']} | "
            f"{data['description']} | {result} [{alignment[1]}](../assets/core/requirements.md) · [Evidence]({evidence}) |"
        )
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", type=Path, default=Path("."))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    output = render(args.project)
    if args.write:
        (args.project / "skills/INDEX.md").write_text(output, encoding="utf-8")
    else:
        print(output, end="")
