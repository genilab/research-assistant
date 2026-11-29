## Research-assistant - topic-based academic research.
## skills/info-maintain/code/tests/test_render_skills_info.py - catalog rendering tests.
"""
AI instruction:
- Exercise catalog discovery and QA status handling with temporary records.
- Preserve coverage for missing evidence and historical QA formats.
"""
import importlib.util
import tempfile
import unittest
from pathlib import Path


MODULE = Path(__file__).parents[1] / "render_skills_info.py"
SPEC = importlib.util.spec_from_file_location("renderer", MODULE)
RENDERER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(RENDERER)


class RenderSkillsInfoTest(unittest.TestCase):
    def test_status_from_generated_qa(self):
        """Read the format produced by the project's QA writer."""
        with tempfile.TemporaryDirectory() as temp:
            qa = Path(temp) / "qa.md"
            self.assertEqual(RENDERER.status(qa), "PENDING")
            for value in ("VERIFIED", "FAILED"):
                qa.write_text(f"# QA\n\n- Overall status: {value}\n")
                self.assertEqual(RENDERER.status(qa), value)

    def test_renders_metadata_action_and_pending_status(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = root / "skills/alpha-check"
            (skill / "docs").mkdir(parents=True)
            (skill / "SKILL.md").write_text("---\nname: alpha-check\ndescription: Check alpha.\n---\n\n# Alpha\n\n## Scope\nCatalog action: Check alpha.\n")
            (skill / "docs/plan.md").write_text("# Plan\n\nProject requirements: R1\n")
            (skill / "docs/validation.md").write_text("Status: PENDING\n")
            rendered = RENDERER.render(root)
            self.assertIn("| [alpha-check](alpha-check/SKILL.md) | Check alpha. | Check alpha. | PENDING [R1]", rendered)
            self.assertNotIn("## ", rendered)
