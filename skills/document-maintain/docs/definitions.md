# Research-assistant requirements for document-maintain

## Intention and Purpose

- Package name: `document-maintain`.
- Catalog action: Refine one scholarly writing convention.
- Primary agent role: `writing-agent`.
- Discovery description: Maintain project documentation or learn a scoped scholarly writing convention from supplied examples.
- Scope and decision conditions: Use for project guide and template maintenance. For a writing convention, use when the researcher supplies academic-paper examples or instructions and
asks to learn a writing convention. It receives the examples, intended paper
context, and requested convention; it produces a concise, evidence-linked
addition to the shared writing guidance. Ask for clarification when the example
set, context, or proposed rule is ambiguous.



Apply the [writing guide](../docs/writing-style.md) to authored prose. Keep research-specific conventions in the scholarly writing supplement.
- Dependencies: None.

## Requirements

- Use the configured project identity in requirements and validation records. Link acceptance criteria to observable checks and distinguish human review from automated evidence.
- Maintain project guides and templates using the configured identity, local paths and actual workflow owners.
- Require supplied examples or instructions and a stated writing context.
- Derive a scoped pattern, limits, and examples of appropriate use.
- Obtain confirmation before changing shared writing guidance.
- Do not copy source prose or rewrite a target paper.

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.

## Implementation

Python is justified for the following package responsibilities.

Use `validate_writing.py` for guide integrity, catalog checks and advisory phrase findings. Editors assess meaning, evidence and tone.
