# Research-assistant requirements for topic-maintain

## Intention and Purpose

- Package name: `topic-maintain`.
- Catalog action: Maintain topic records and reconcile the knowledge index.
- Primary agent role: `knowledge-agent`.
- Discovery description: Create a confirmed topic, record supplied learning in an existing topic, or reconcile navigation against the folders on disk.
- Scope and decision conditions: Create a confirmed topic, record supplied learning in an existing topic, or reconcile navigation against the folders on disk.
- Dependencies: None.

## Requirements

- Initialize topic scope and a publication register. Rebuild the master index after creating or reconciling a topic.
- Create the full topic schema and exactly one index entry for a confirmed topic.
- Store supplied sources, attributed information and tentative ideas in their respective records.
- Reconcile navigation against verified folders and preserve an empty starter.

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.
