"""Regression checks for the project-level validator."""

from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_project import COLUMNS, validate


class ProjectChecks(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        project = Path(__file__).resolve().parents[4]
        for name in ("skills", "assets"):
            shutil.copytree(project / name, self.root / name)
        for name in ("AGENTS.md", "README.md", "LICENSE"):
            shutil.copy(project / name, self.root / name)
        # Start with a clean portfolio even when the live project contains research.
        index = self.root / "INDEX.md"
        index.write_text("\n".join(
            f"## {section}\n\n| {' | '.join(cols)} |\n| {' | '.join(['---'] * len(cols))} |\n"
            for section, cols in COLUMNS.items()
        ))
        self.assertEqual(validate(self.root), [])

    def test_saved_record_requires_exactly_one_owning_row(self):
        record = self.root / "knowledge/research/ideas/idea.md"
        record.parent.mkdir(parents=True)
        record.write_text("# Idea\n")
        self.assertTrue(any("Research records" in e for e in validate(self.root)))
        index = self.root / "INDEX.md"
        row = "| Idea | [Idea](knowledge/research/ideas/idea.md) | Notes | Proposed |\n"
        registered = index.read_text().replace("\n## Curated references", row + "\n## Curated references")
        index.write_text(registered)
        self.assertEqual(validate(self.root), [])
        index.write_text(registered.replace(row, row + row))
        self.assertTrue(any("occurs 2 times" in e for e in validate(self.root)))

    def test_readme_action_drift_is_reported(self):
        readme = self.root / "README.md"
        readme.write_text(readme.read_text().replace("Elaborate experiment {question or research line}",
                                                    "Execute experiment {experiment}"))
        self.assertTrue(any("public research actions" in e for e in validate(self.root)))

    def test_missing_index_header_is_reported(self):
        index = self.root / "INDEX.md"
        index.write_text(index.read_text().replace("| Main research interest |", "| Name |"))
        self.assertTrue(any("incompatible table header" in e for e in validate(self.root)))
