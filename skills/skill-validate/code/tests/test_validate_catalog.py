##
## Research-assistant - topic-based academic research.
## skills/skill-validate/code/tests/test_validate_catalog.py - Exercise catalog rejection cases with temporary skill records.
##
"""
AI instruction:
- Exercise catalog rejection cases with temporary skill records.
- Preserve evidence for missing roles and inconsistent catalog actions.
"""
import importlib.util
import re
import tempfile
import unittest
from pathlib import Path


MODULE = Path(__file__).parents[1] / "validate_catalog.py"
SPEC = importlib.util.spec_from_file_location("catalog", MODULE)
CATALOG = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CATALOG)


class ValidateCatalogTest(unittest.TestCase):
    def test_agent_graph_assigns_every_package_exactly_once(self):
        """Detect orphaned packages, duplicate owners and retired routing entries."""
        project = Path(__file__).resolve().parents[4]
        assigned = []
        for line in (project / "AGENTS.md").read_text().splitlines():
            if line.startswith("| `"):
                cells = line.split("|")
                role = cells[1].strip(" `")
                assigned.extend((name, role) for name in re.findall(r"`([\w-]+)`", cells[3]))
        declared = [(path.parent.name, CATALOG.ROLE.search(path.read_text())[1])
                    for path in (project / "skills").glob("*/SKILL.md")]
        self.assertCountEqual(assigned, declared)

    def test_research_actions_resolve_to_their_skill_and_agent(self):
        """Walk the actual public dispatch table and the owning role for each action."""
        project = Path(__file__).resolve().parents[4]
        instructions = (project / "AGENTS.md").read_text()
        advertised = (project / "README.md").read_text().partition("## Available actions")[2].split("\n## ", 1)[0]
        dispatcher = instructions.split("### Action dispatcher", 1)[1].split("\n## ", 1)[0]
        pattern = r"^- `([^`]+)`"
        public = re.findall(pattern, advertised, re.M)
        routes = [row for row in dispatcher.splitlines() if row.startswith(("| Research |", "| Project | Public maintenance |"))]
        self.assertIn("Refresh research skills", public)
        self.assertCountEqual(public, [row.split("|")[3].strip(" `") for row in routes])
        self.assertEqual(len(public), len(set(public)))
        for route in routes:
            action = route.split("|")[3].strip(" `")
            owner = re.search(r"\(skills/([\w-]+)/SKILL\.md\)", route)[1]
            skill = (project / "skills" / owner / "SKILL.md").read_text()
            self.assertIn(action, " ".join(skill.split()), owner)
            role = CATALOG.ROLE.search(skill)[1]
            row = next(line for line in instructions.splitlines() if line.startswith(f"| `{role}` |"))
            self.assertIn(f"`{owner}`", row)

    def test_multiline_requirements_keep_their_qualifiers(self):
        """Preserve the condition on the second line of a plan requirement."""
        plan = "## Script Requirements\n\n- Archive a source file only\n  after approval.\n- Keep its provenance.\n"
        self.assertEqual(CATALOG._script_requirements(plan),
                         ["Archive a source file only after approval.", "Keep its provenance."])

    def test_rejects_catalog_action_mismatch(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = root / "skills/alpha-check"
            (skill / "docs").mkdir(parents=True)
            (skill / "SKILL.md").write_text("---\nname: alpha-check\ndescription: Check alpha.\n---\n\n# Alpha\n\n## Scope\nCatalog action: Check alpha.\n\nPrimary agent role: alpha-agent.\n")
            (skill / "docs/plan.md").write_text("# Plan\n")
            (skill / "docs/validation.md").write_text("Status: PENDING\n")
            (root / "skills/INDEX.md").write_text("# SKILLS Info\n\n| Skill | Action | Status | Plan | QA |\n| --- | --- | --- | --- | --- |\n| [alpha-check](alpha-check/SKILL.md) | Wrong. | PENDING | [Plan](alpha-check/docs/plan.md) | [QA](alpha-check/docs/validation.md) |\n")
            self.assertIn("alpha-check: catalog action mismatch", CATALOG.check(root))

    def test_rejects_missing_primary_agent_role(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = root / "skills/alpha-check"
            (skill / "docs").mkdir(parents=True)
            (skill / "SKILL.md").write_text("---\nname: alpha-check\ndescription: Check alpha.\n---\n\n# Alpha\n\n## Scope\nCatalog action: Check alpha.\n")
            (skill / "docs/plan.md").write_text("# Plan\n")
            (skill / "docs/validation.md").write_text("Status: PENDING\n")
            (root / "skills/INDEX.md").write_text("# SKILLS Info\n\n| Skill | Action | Status | Plan | QA |\n| --- | --- | --- | --- | --- |\n| [alpha-check](alpha-check/SKILL.md) | Check alpha. | PENDING | [Plan](alpha-check/docs/plan.md) | [QA](alpha-check/docs/validation.md) |\n")
            self.assertIn("alpha-check: requires exactly one primary agent role", CATALOG.check(root))
