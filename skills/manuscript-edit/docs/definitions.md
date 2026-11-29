# Research-assistant requirements for manuscript-edit

## Intention and Purpose

- Package name: `manuscript-edit`.
- Catalog action: Review or revise an existing manuscript within the requested scope.
- Primary agent role: `writing-agent`.
- Discovery description: Use for a critique, an author-directed revision, or work on a single named section of a supplied manuscript.
- Scope and decision conditions: Use for a critique, an author-directed revision, or work on a single named section of a supplied manuscript.
- Dependencies: None.

## Requirements

- Refresh an indexed manuscript after a saved revision changes its title, path or stage. Keep a chat-only critique read-only.
- Return a genre-aware critique and preserve the input manuscript.
- Revise the agreed passages and account for unresolved editorial or evidence requests.
- Limit a section edit to the named target and preserve its surrounding argument.

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.
