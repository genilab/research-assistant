# Research-assistant requirements for info-maintain

## Intention and Purpose

- Package name: `info-maintain`.
- Catalog action: Rebuild maintained info documents.
- Primary agent role: `information-agent`.
- Discovery description: Rebuild local project and skills info documents when maintained records or QA evidence change.
- Scope and decision conditions: Use after a project record, skill package or topic changes. Refresh the master and skills indexes from topic records, publication registers and package evidence. For topic work, maintain the knowledge and topic INFO documents from local records.
- Dependencies: None.

## Requirements

- It must derive root navigation and the skills catalog from maintained records.
- Use the configured project name as the title and render only Papers in progress, Knowledge reports and Knowledge topics in order from maintained records. Preserve empty tables and report ambiguous or missing publication data before writing.
- It must render `skills/INDEX.md` as only `# Skills index` and one table with Skill, Trigger, Short description, and Requirement alignment columns.
- It must display recorded validation status or PENDING without inventing a pass.
- It must link each listed skill and its validation record using existing paths.

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.

## Implementation

Python is justified for the following package responsibilities.

Generate the master index from topic overviews and local publication registers. Generate the skills index from package records. Compare both with their expected contents during validation.
