#!/usr/bin/env python3
##
## Research-assistant - topic-based academic research.
## skills/code-document/code/validate_code_documentation.py - check Python file prologues.
##
"""
AI instruction:
- Inspect the project-relative header and module overview for each managed Python file.
- Read source with the AST parser and leave file contents intact.
"""
import argparse
import ast
import hashlib
import json
from pathlib import Path


def findings(root, path):
    """Return structural documentation findings for a single source file."""
    relative = path.relative_to(root).as_posix()
    body = path.read_text(encoding="utf-8")
    try:
        module = ast.parse(body, filename=relative)
    except SyntaxError as error:
        return [f"{relative}: {error}"]
    header = body.splitlines()[:module.body[0].lineno - 1] if module.body else []
    issues = []
    if not any(line.startswith(f"## {relative} - ") for line in header):
        issues.append(f"{relative}: missing project-relative file header")
    if not any(line.startswith("## Research-assistant - ") for line in header):
        issues.append(f"{relative}: missing project identity")
    overview = ast.get_docstring(module) or ""
    if not overview.startswith("AI instruction:\n") or sum(
        line.startswith("- ") for line in overview.splitlines()
    ) < 2:
        issues.append(f"{relative}: missing instruction overview with two bullets")
    return issues


def main():
    """Check selected Python files, or discover managed project code and tests."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument("files", nargs="*", type=Path)
    args = parser.parse_args()
    root = args.project.resolve()
    patterns = ("skills/*/code/**/*.py", "skills/*/tests/**/*.py", "src/**/*.py", "tests/**/*.py")
    paths = [(root / name).resolve() for name in args.files] or sorted(
        {path for pattern in patterns for path in root.glob(pattern)}
    )
    manifest = root / "skills/skill-validate/code/standards/portable-files.json"
    upstream = json.loads(manifest.read_text()) if manifest.is_file() else {}
    errors = []
    for path in paths:
        name = path.relative_to(root).as_posix()
        if name in upstream:
            if hashlib.sha256(path.read_bytes()).hexdigest() != upstream[name]:
                errors.append(f"{name}: inherited source differs from the pinned original")
        else:
            errors.extend(findings(root, path))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Source documentation and inherited-file integrity passed for {len(paths)} Python files.")


if __name__ == "__main__":
    main()
