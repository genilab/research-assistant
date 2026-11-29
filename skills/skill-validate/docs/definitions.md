# Research-assistant requirements for skill-validate

## Intention and Purpose

- Package name: `skill-validate`.
- Catalog action: Validate a managed skill package.
- Primary agent role: `skill-agent`.
- Discovery description: Validate one managed skill or the complete local catalog when current QA evidence is required.
- Scope and decision conditions: This is an internal skill. Use it when a managed skill needs current format,
documentation, code-test, and QA evidence. It is responsible only for checking
the selected named skill or full catalog against its local records. Its
inputs are a selector (`{skill}` or `all`) and current
skill packages, and it produces refreshed `docs/validation.md` records and a skills info.
It has no user activation command; a calling workflow invokes it.
- Dependencies: `code-document`, `info-maintain`

## Requirements

- Check master index freshness against the current publication and topic records.
- Check all project-authored documentation surfaces, including templates and generated records, for copied project identity.
- Run the full project gate for project layout and documentation identity and report the actual component findings independently of package QA.
- Use the repository's catalog validator and check the selected skills' format, plan, QA, source documentation, and test evidence.
- It must validate the required trigger, responsibility, input, outcome, clarification, and non-goal statements for newly managed skills.
- It must write QA results from current checks and report PENDING or FAILED evidence without inventing a pass.
- It must accept `{skill}` or `all` and refresh the skills catalog after validation.
- It must reject a managed skill that does not use the authoritative minimal format, including the Catalog action in Scope and exactly one primary agent-role declaration in its Scope.

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.

## Implementation

Python is justified for the following package responsibilities.

- Delegate target selection, catalog discovery, validation execution, QA writing, and catalog refresh to code.
- Code must resolve one named selector or all skills, invoke the shared validator, write actual QA outcomes, and refresh the skills info.
