---
name: skill-validate
description: Validate one managed skill or the complete local catalog when current QA evidence is required.
---

# Validate Skill

## Scope

This is an internal skill. Use it when a managed skill needs current format,
documentation, code-test, and QA evidence. It is responsible only for checking
the selected named skill or full catalog against its local records. Its
inputs are a selector (`{skill}` or `all`) and current
skill packages, and it produces refreshed `docs/validation.md` records and a skills info.
It has no user activation command; a calling workflow invokes it.
Catalog action: Validate a managed skill package.
Primary agent role: skill-agent.

## Workflow

1. Read the selected plan and confirm the selector names a managed flat skill and the required local records exist; ask for clarification when the intended target or missing evidence is ambiguous.
2. From the repository root, run `python3 -B skills/skill-validate/code/validate_catalog.py`
   with PyYAML installed. This checks all packages and their catalog entries.
   Inspect the selected package's documentation and run its tests where present.
3. Check the authoritative [minimal skill format](../skill-maintain/docs/skill_format.md),
   including exactly one primary agent-role declaration in each Scope, plan
   requirements, source documentation, and executable test units where code is
   delegated. Reconcile any legacy layout assumptions before relying on copied
   validation code.
4. Check the master index against topic overviews and publication registers, the README against the dispatcher and the skills index against package triggers, descriptions and evidence.
5. Check the project requirements, validation dashboard, package definitions and validation records, guides and templates for copied project identity, including names in link targets. Preserve the provenance of research sources.
6. Record actual outcomes in the package validation records and refresh the skills index.

For project-wide validation, run `python3 -B skills/skill-validate/code/validate_project.py` and follow the [full validation procedure](docs/full-validation.md). Report its aggregate status and the failed components in the project dashboard.

## Constraints

- Do not invent validation status, preserve a previous pass after changes, or change source artifacts to make validation pass.
- Every managed skill must use the authoritative minimal format.
- Non-goals include creating a skill, repairing its behavior, or deciding an unresolved requirement without user direction.

## Dependencies

- `code-document`
- `info-maintain`
