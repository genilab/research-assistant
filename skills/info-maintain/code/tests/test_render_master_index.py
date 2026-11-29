## Research-assistant - verify portfolio navigation against maintained topic records.
## skills/info-maintain/code/tests/test_render_master_index.py - exercise index lifecycle and failure handling.
"""AI instruction:
- Exercise empty, populated and completed publication inventories in a temporary project.
- Confirm ambiguous inputs leave the last usable master index intact.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import unittest

CODE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE))
from render_master_index import render


class MasterIndexTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        (self.root / "knowledge").mkdir()
        core = self.root / "assets/core"
        core.mkdir(parents=True)
        (core / "definitions.md").write_text("---\nproject: Field Notes\n---\n")

    def test_current_manuscripts_reports_and_topics(self):
        empty = render(self.root)
        self.assertEqual(empty.splitlines()[0], "# Field Notes — Project Index")
        self.assertEqual([s for s in empty.splitlines() if s.startswith("## ")],
                         ["## Papers in progress", "## Knowledge reports", "## Knowledge topics"])
        folder = self.root / "knowledge" / "robotics"
        pubs = folder / "publications"
        pubs.mkdir(parents=True)
        (folder / "INFO.md").write_text("# Robot learning\n\n## Scope\n\nNavigation | planning\n")
        (folder / "papers").mkdir()
        (folder / "papers/reference.md").write_text("# Collected reference")
        header = "| Publication | Kind | Stage | Purpose or corpus | Date |\n| --- | --- | --- | --- | --- |\n"
        for name in ("study draft", "findings", "old"):
            (pubs / (name + ".md")).write_text("# " + name)
        rows = ("| [Study](study%20draft.md) | paper | revision | methods | 2026-11-29 |\n"
                "| [Findings](findings.md) | report | reviewed | synthesis | 2026-11-29 |\n"
                "| [Old outline](old.md) | paper | superseded | outline | 2026-11-28 |\n")
        (pubs / "INFO.md").write_text(header + rows)
        active = render(self.root)
        self.assertIn("[Study](knowledge/robotics/publications/study%20draft.md)", active)
        self.assertIn("[Findings](knowledge/robotics/publications/findings.md)", active)
        self.assertIn(r"Navigation \| planning", active)
        self.assertNotIn("old.md", active)
        self.assertNotIn("reference.md", active)
        (pubs / "INFO.md").write_text(header + rows.replace("| revision |", "| published |"))
        self.assertEqual(render(self.root), "\n".join(s for s in active.split("\n") if "[Study]" not in s))
        (pubs / "new-draft.md").write_text("# Unregistered draft")
        with self.assertRaisesRegex(ValueError, "missing publication rows"):
            render(self.root)

    def test_rebuild_preserves_index_on_ambiguous_legacy_records(self):
        pubs = self.root / "knowledge/topic/publications"
        pubs.mkdir(parents=True)
        (pubs.parent / "INFO.md").write_text("# Older topic\n")
        register = pubs / "INFO.md"
        register.write_text("No publications yet.\n")
        dest = self.root / "INDEX.md"
        command = [sys.executable, "-B", str(CODE / "render_master_index.py"), "--project", str(self.root)]
        subprocess.run(command + ["--write"], check=True)
        snapshot = dest.read_bytes()
        self.assertIn(b"Scope not recorded.", snapshot)
        (pubs / "draft.md").write_text("# Draft")
        register.write_text("- [Draft](draft.md)\n")
        result = subprocess.run(command + ["--write"], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("reconcile the publication table", result.stderr)
        self.assertEqual(dest.read_bytes(), snapshot)
