# Skill Plan — document-maintain

Project requirements: R8, R9

## Summary

Learn one bounded scholarly-writing convention from supplied examples.

## Description

The skill turns researcher-approved patterns into reusable guidance while
preserving example provenance and avoiding imitation or unsupported generality.

## Script Requirements

- Use the configured project identity in requirements and validation records. Link acceptance criteria to observable checks and distinguish human review from automated evidence.
- Maintain project guides and templates using the configured identity, local paths and actual workflow owners.

- Require supplied examples or instructions and a stated writing context.
- Derive a scoped pattern, limits, and examples of appropriate use.
- Obtain confirmation before changing shared writing guidance.
- Do not copy source prose or rewrite a target paper.

## Delegation to Code

Use `validate_writing.py` for guide integrity, catalog checks and advisory phrase findings. Editors assess meaning, evidence and tone.

## Code Requirements

Use Python with PyYAML for the existing catalog validator. The full automated project validator runs the writing check and its unit tests. The installer copies the portable guides, checks and tests into initialized projects.
