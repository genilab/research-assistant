##
## Research-assistant - topic-based academic research.
## skills/code-document/code/tests/test_validate_code_documentation.py - check prologue diagnostics.
##
"""
AI instruction:
- Exercise header and overview checks on temporary Python files.
- Cover valid source and mismatched paths independently.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_code_documentation import findings


class PrologueTests(unittest.TestCase):
    """Check source diagnostics before the CLI reports success."""

    def test_valid_and_invalid_source(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "demo.py"
            body = '## Research-assistant - test.\n## demo.py - test.\n"""AI instruction:\n- Read.\n- Verify.\n"""\n'
            path.write_text(body)
            self.assertEqual(findings(root, path), [])
            path.write_text(body.replace("## demo.py", "## wrong.py"))
            self.assertEqual(len(findings(root, path)), 1)
            path.write_text("pass\n")
            self.assertEqual(len(findings(root, path)), 3)
