#!/usr/bin/env python3
##
## Research-assistant - validates managed skill packages and QA evidence.
## skills/skill-validate/code/validate_catalog.py - checks catalog, package,
## plan, dependency, and role conformance; optionally regenerates QA records.
##
"""
AI instruction:
- Provides structural validation and deterministic QA-record generation through
  `check` and `write_qa_records`.
- Preserves project skill content and reports validation failures; it does not
  infer successful real-world research outcomes.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import yaml


ALLOWED_FRONT_MATTER = {"name", "description"}
REQUIRED_SKILL_SECTIONS = ("Scope", "Workflow", "Constraints")
REQUIRED_PLAN_SECTIONS = (
    "Summary",
    "Description",
    "Script Requirements",
    "Delegation to Code",
    "Code Requirements",
)
ACTION = re.compile(r"^Catalog action: (.+)$", re.M)
ROLE = re.compile(r"^Primary agent role: ([a-z][a-z0-9-]*)\.$", re.M)


def _packages(project: Path) -> list[Path]:
    """Return active, flat skill packages in deterministic catalog order."""
    return sorted(path for path in (project / "skills").iterdir() if path.is_dir())


def _front_matter(source: str) -> dict[str, object]:
    """Parse supported YAML front matter or return an empty mapping."""
    match = re.match(r"^---\n(.*?)\n---", source, re.S)
    data = yaml.safe_load(match.group(1)) if match else {}
    return data if isinstance(data, dict) else {}


def _agent_roles(project: Path) -> set[str]:
    """Read the declared capability roles from the active AGENTS contract."""
    agents_path = project / "AGENTS.md"
    if not agents_path.is_file():
        return set()
    agents = agents_path.read_text()
    return set(re.findall(r"^\| `([a-z][a-z0-9-]*)` \|", agents, re.M))


def _dependencies(source: str) -> list[str]:
    """Return declared managed-skill dependencies from the optional section."""
    section = re.search(r"^## Dependencies\n(.*?)(?=^## |\Z)", source, re.M | re.S)
    return re.findall(r"^- `([^`]+)`$", section.group(1), re.M) if section else []


def _section(source: str, heading: str) -> str:
    """Return a second-level Markdown section body without its heading."""
    match = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", source, re.M | re.S)
    return match.group(1).strip() if match else ""


def _script_requirements(plan: str) -> list[str]:
    """Return the plan's explicitly stated, skill-specific requirements."""
    section = _section(plan, "Script Requirements")
    items = re.findall(r"^- ([^\n]+(?:\n[ \t]+[^\n]+)*)", section, re.M)
    return [" ".join(item.split()) for item in items]


def check(project: Path, require_requirements: bool = True) -> list[str]:
    """Return active catalog and package validation errors.

    The check verifies deterministic structure and documentation conformance. It
    intentionally does not claim that a conversational research workflow has
    been exercised against a live topic or paper.
    """
    skills_root = project / "skills"
    packages = _packages(project)
    package_names = {package.name for package in packages}
    roles = _agent_roles(project)
    errors: list[str] = []
    actions: dict[str, str] = {}

    for package in packages:
        skill = package / "SKILL.md"
        plan = package / "docs/plan.md"
        qa = package / "docs/validation.md"
        requirements = package / "docs/definitions.md"
        if not all(path.is_file() for path in (skill, plan, qa)):
            errors.append(f"{package.name}: missing SKILL.md, plan, or QA")
            continue
        if require_requirements and not requirements.is_file():
            errors.append(f"{package.name}: missing extended requirements record")

        source = skill.read_text()
        data = _front_matter(source)
        if set(data) - ALLOWED_FRONT_MATTER:
            errors.append(f"{package.name}: unsupported front matter")
            continue
        triggers = ACTION.findall(_section(source, "Scope"))
        if data.get("name") != package.name or len(triggers) != 1:
            errors.append(f"{package.name}: expected matching name and one catalog action in Scope")
            continue
        if not isinstance(data.get("description"), str) or not data["description"].strip():
            errors.append(f"{package.name}: missing description")
        actions[package.name] = triggers[0]

        for section in REQUIRED_SKILL_SECTIONS:
            if not re.search(rf"^## {re.escape(section)}$", source, re.M):
                errors.append(f"{package.name}: missing {section} section")
        if not re.search(r"^1\. ", source, re.M):
            errors.append(f"{package.name}: workflow has no numbered first step")
        if "TODO" in source or "TBD" in source:
            errors.append(f"{package.name}: unfinished instruction placeholder")

        declared_roles = ROLE.findall(source)
        if len(declared_roles) != 1:
            errors.append(f"{package.name}: requires exactly one primary agent role")
        elif declared_roles[0] not in roles:
            errors.append(f"{package.name}: primary role is not declared in AGENTS.md")

        for dependency in _dependencies(source):
            if dependency not in package_names:
                errors.append(f"{package.name}: unknown dependency {dependency}")

        plan_text = plan.read_text()
        for section in REQUIRED_PLAN_SECTIONS:
            if not re.search(rf"^## {re.escape(section)}$", plan_text, re.M):
                errors.append(f"{package.name}: plan missing {section} section")
        if "TODO" in plan_text or "TBD" in plan_text:
            errors.append(f"{package.name}: plan has unfinished placeholder")
        if require_requirements and requirements.is_file():
            requirements_text = requirements.read_text()
            if "## Intention and Purpose" not in requirements_text or "## Acceptance evidence" not in requirements_text:
                errors.append(f"{package.name}: incomplete extended requirements record")
            for requirement in _script_requirements(plan_text):
                if requirement not in requirements_text:
                    errors.append(f"{package.name}: requirements record omits plan requirement")

    catalog = (skills_root / "INDEX.md").read_text() if (skills_root / "INDEX.md").is_file() else ""
    rows = dict(re.findall(r"^\| \[([^]]+)\]\([^)]*\) \| (.*?) \| [^|]+ \|", catalog, re.M))
    if list(rows) != list(actions):
        errors.append("Skills index does not list packages alphabetically")
    for name, action in actions.items():
        if rows.get(name) != action:
            errors.append(f"{name}: catalog action mismatch")
    return errors


def project_name(project: Path) -> str:
    """Read the owning project from the local definitions used by both record writers."""
    config = _front_matter((project / "assets/core/definitions.md").read_text())
    name = config.get("project")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Project definitions must name the owner of the generated records")
    return name.strip()


def write_requirement_records(project: Path) -> None:
    """Regenerate extended, per-skill requirements from current plans and scopes."""
    errors = check(project, require_requirements=False)
    if errors:
        raise ValueError("Cannot write requirements until base validation passes: " + "; ".join(errors))

    owner = project_name(project)
    for package in _packages(project):
        skill_text = (package / "SKILL.md").read_text()
        plan_text = (package / "docs/plan.md").read_text()
        action = ACTION.findall(_section(skill_text, "Scope"))[0]
        role = ROLE.findall(skill_text)[0]
        definition = ROLE.sub("", _section(skill_text, "Scope"))
        definition = ACTION.sub("", definition).strip()
        # The scope moves from the package root to a file inside docs/.
        definition = re.sub(
            r"(\]\()(?![a-z]+:|/|#)([^)]+)\)",
            lambda match: f"{match[1]}../{match[2]})", definition,
        )
        script_requirements = _script_requirements(plan_text)
        listed_requirements = "\n".join(f"- {item}" for item in script_requirements)
        dependencies = _dependencies(skill_text)
        dependency_text = ", ".join(f"`{item}`" for item in dependencies) if dependencies else "None."
        requirements = f"""# {owner} requirements for {package.name}

## Intention and Purpose

- Package name: `{package.name}`.
- Catalog action: {action}
- Primary agent role: `{role}`.
- Discovery description: { _front_matter(skill_text)['description'] }
- Scope and decision conditions: {definition}
- Dependencies: {dependency_text}

## Requirements

{listed_requirements}

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.
"""
        if any((package / "code").rglob("*.py")):
            rationale = _section(plan_text, "Delegation to Code")
            requirements += f"\n## Implementation\n\nPython is justified for the following package responsibilities.\n\n{rationale}\n"
        (package / "docs/definitions.md").write_text(requirements)


def write_audit_process(project: Path) -> None:
    """Write the deterministic one-by-one regeneration sequence for maintainers."""
    rows = "\n".join(
        f"| {position:02d} | `{package.name}` | `skills/{package.name}/docs/definitions.md` |"
        for position, package in enumerate(_packages(project), start=1)
    )
    process = f"""# Skill Regeneration and QA Process

Use this process one skill at a time after a behavior or scope change.

1. Read the current `SKILL.md`, `docs/plan.md`, and `docs/definitions.md`.
2. Confirm the scope, action, primary agent role, dependencies, constraints,
   and each skill-specific requirement remain correct.
3. Revise the plan first when requirements change, then regenerate the skill
   instructions from that confirmed plan.
4. Run `validate_catalog.py --project <project> --regenerate-all`.
5. Run any package test suite and inspect the regenerated `docs/validation.md`.
6. Record a live operational example separately when the skill is used on a
   topic, paper, or experiment; do not present structural QA as that evidence.

## Active review order

| Order | Skill | Extended requirements |
| --- | --- | --- |
{rows}
"""
    (project / "skills/skill-validate/docs/skill-regeneration-process.md").write_text(process)


def write_qa_records(project: Path, validation_date: str) -> None:
    """Regenerate evidence-based structural QA records after a passing check."""
    errors = check(project)
    if errors:
        raise ValueError("Cannot write QA records until validation passes: " + "; ".join(errors))

    owner = project_name(project)
    # Run every executable suite before recording a pass for any package.
    for package in _packages(project):
        for tests in sorted({path.parent for path in package.rglob("test_*.py")}):
            subprocess.run(
                [sys.executable, "-B", "-m", "unittest", "discover", "-s", str(tests.resolve())],
                cwd=project.resolve(), check=True,
            )

    for package in _packages(project):
        has_code = any((package / "code").rglob("*.py"))
        action = ACTION.findall(_section((package / "SKILL.md").read_text(), "Scope"))[0]
        evidence = f"""# {owner} validation for {package.name}

## Structural Validation

Overall status: VERIFIED
Validation date: {validation_date}

The package header, instruction sections, primary role and dependencies passed catalog validation.

## Requirements Assessment

The [package requirements](definitions.md) cover the operations specified in the [skill plan](plan.md). The [skills index](../../INDEX.md) lists the verified trigger “{action.rstrip(".")}”.
"""
        if has_code:
            evidence += "\n- Code validation [PASSED] -- The package test suite passed with unittest discovery under code/tests/.\n"
        (package / "docs/validation.md").write_text(evidence)

    subprocess.run(
        [sys.executable, "-B", "skills/info-maintain/code/render_skills_info.py", "--write"],
        cwd=project.resolve(), check=True,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", type=Path, default=Path("."))
    parser.add_argument("--write-qa", action="store_true")
    parser.add_argument("--write-requirements", action="store_true")
    parser.add_argument("--regenerate-all", action="store_true")
    parser.add_argument("--date", default=date.today().isoformat())
    args = parser.parse_args()
    if args.write_requirements or args.regenerate_all:
        write_requirement_records(args.project)
        write_audit_process(args.project)
    errors = check(args.project)
    if errors:
        raise SystemExit("\n".join(errors))
    if args.write_qa or args.regenerate_all:
        write_qa_records(args.project, args.date)
    print("Research-assistant catalog and skill records are valid.")
