## Research-assistant - TeamK compatibility assessment.
## skills/skill-validate/code/tests/test_validate_project.py - verify structural regression detection.
"""
AI instruction:
- Exercise project checks against temporary records and changed routing.
- Keep research data and parent checkouts outside the tests.
"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_project import documentation, documentation_identity, knowledge_index, portable_files, readme_format, research_routes, validate_layout, validate_skill_catalog


class CompatibilityTests(unittest.TestCase):
    """Cover defects that passed the legacy catalog validator."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()

    def test_legacy_catalog_is_insufficient(self):
        package = self.root / "skills/example"
        package.mkdir(parents=True)
        (package / "SKILL.md").write_text("---\nname: example\ndescription: Example.\nmetadata: {}\n---\n# Example\n")
        errors = "\n".join(validate_skill_catalog.validate(self.root))
        for message in ("skills/INDEX.md", "docs/definitions.md", "docs/validation.md", "front matter"):
            self.assertIn(message, errors)
        self.assertTrue(portable_files(self.root))
        self.assertIn("INDEX.md: missing or empty", validate_layout.validate(self.root))

    def test_project_identity_in_templates_guides_and_generated_records(self):
        for name in ("AGENTS.md", "INDEX.md", ".github/ISSUE_TEMPLATE/question.md",
                     "skills/example/docs/template.md", "skills/example/docs/exercises.md",
                     "assets/core/requirements.md", "assets/core/validation.md",
                     "docs/maintainers/requirements.rst", "skills/example/docs/validation.md",
                     "knowledge/INFO.md"):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("Use the local guide.\n[Guide](../TEAMK/guide.md)\n")
        source = self.root / "knowledge/paper/references/source.md"
        source.parent.mkdir(parents=True)
        source.write_text("TeamK appeared in the supplied study.")
        errors = documentation_identity(self.root)
        self.assertEqual(len(errors), 10)
        self.assertTrue(all(":2:" in error for error in errors))
        agents = self.root / "AGENTS.md"
        agents.write_text("# Field Notes\n## Working agreements\n")
        self.assertTrue(any("owning skills" in error for error in documentation_identity(self.root)))

    def test_unknown_dispatcher_owner(self):
        table = """### Action dispatcher
| Cycle | Subcycle | Action | Workflow | Owning skills |
| --- | --- | --- | --- | --- |
| Research | Portfolio | Initialize | Elicit and confirm | [owner](skills/missing/SKILL.md) |
"""
        errors = []
        validate_layout.check_dispatcher(table, {"portfolio-initialize"}, errors)
        self.assertIn("AGENTS.md: unresolved skill owner for Initialize", errors)

    def test_public_readme_rejects_superseded_formats(self):
        labels = ("Agent Skills", "Python: 3.9+", "Skills: 1")
        badges = "\n".join(f'<img alt="{label}" src="badge-{n}.svg">' for n, label in enumerate(labels))
        page = f'''<h1 align="center">Example</h1>

<p align="center">A research assistant.</p>

![Cycle](assets/diagrams/cycle.png)
<p align="center">
{badges}
</p>
## Overview

<p align="center"><strong>Read → Compare → Write</strong></p>

### Why do we need this?

The assistant helps researchers.

- **Compare sources.** Find conflicting claims.
## Getting started
Open the repository.
### Saving your copy
Create a private backup if desired.
### Keeping it up to date
Preview public skill updates.
## Available actions
- `Review` returns a critique.
'''
        self.assertEqual(readme_format(page, ["Review"], labels), [])
        for old, new in [("### Saving your copy", "### Backup"),
                         ("### Keeping it up to date", ""),
                         ("Compare sources.", "Compare sources with TeamK."),
                         ("Skills: 1", "Skills: 99"),
                         ("Python: 3.9+", "Python: 3.15"),
                         (badges, badges + '\n<a href="LICENSE"><img alt="License: MIT" src="mit.svg"></a>'),
                         (badges, '<img alt="Indicators" src="strip.svg">'),
                         ("**Compare sources.**", "Compare sources."),
                         ("Read → Compare → Write", "Research cycle"),
                         ('<h1 align="center">', '<h1>'),
                         ('<p align="center">A research assistant.</p>', 'A research assistant.'),
                         ("## Available actions", "## Publication actions"),
                         ("`Review` returns", "`Review` - Returns"),
                         ("- `Review` returns a critique.", "| Review | Get a critique. |"),
                         ("`Review`", "`Unknown`"),
                         ("returns a critique.", "returns a critique.\n\nSee the full catalog."),
                         ("## Available actions", "## Folder Structure\n## Available actions")]:
            with self.subTest(replacement=new):
                self.assertTrue(readme_format(page.replace(old, new), ["Review"], labels))

    def test_topic_inventory_and_dangling_diagram(self):
        kb = self.root / "knowledge"
        kb.mkdir()
        (kb / "INFO.md").write_text("## Knowledge topics\n\nNo topics yet.\n")
        self.assertEqual(knowledge_index(self.root), [])
        (kb / "unlisted-topic").mkdir()
        self.assertTrue(knowledge_index(self.root))
        (self.root / "README.md").write_text("![Cycle](assets/diagrams/missing.png)")
        self.assertTrue(any("missing.png" in problem for problem in documentation(self.root)))
        diagrams = self.root / "assets/diagrams"
        diagrams.mkdir(parents=True)
        (diagrams / "badge.svg").write_text("<svg/>")
        (self.root / "README.md").write_text('<img src="assets/diagrams/badge.svg">')
        self.assertTrue(any("overview image" in problem for problem in documentation(self.root)))

    def test_existing_but_wrong_research_owner(self):
        (self.root / "README.md").write_text("## Available actions\n- `Review` returns a critique.\n")
        skill = self.root / "skills/edit/SKILL.md"
        skill.parent.mkdir(parents=True)
        skill.write_text("Use `Review` for a critique.")
        table = """### Action dispatcher
| Cycle | Subcycle | Action | Workflow | Owning skills |
| --- | --- | --- | --- | --- |
| Research | Writing | Review | Critique | [owner](skills/edit/SKILL.md) |
"""
        instructions = self.root / "AGENTS.md"
        instructions.write_text(table)
        self.assertEqual(research_routes(self.root), [])
        extra = "| Research | Writing | Unlisted | Draft | [owner](skills/edit/SKILL.md) |\n"
        instructions.write_text(table + extra)
        self.assertIn("Research dispatcher and public inventory differ", research_routes(self.root))
        instructions.write_text(table.replace("skills/edit/", "skills/search/"))
        self.assertTrue(research_routes(self.root))
