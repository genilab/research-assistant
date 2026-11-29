# Research-assistant requirements for literature-curate

## Intention and Purpose

- Package name: `literature-curate`.
- Catalog action: Find and curate individual papers for a research topic.
- Primary agent role: `literature-agent`.
- Discovery description: Use for a bounded academic search, ingesting a selected paper, analyzing its argument, or classifying it against topic criteria.
- Scope and decision conditions: Use for a bounded academic search, ingesting a selected paper, analyzing its argument, or classifying it against topic criteria.
- Dependencies: None.

## Requirements

- Return a traceable search log and candidate list for a bounded search, giving preference to primary papers and assessing quality independently of rank.
- Deduplicate learned references and gate archival of source files on explicit approval. Defer content claims and classification until assessed.
- Produce source-linked analytical notes and a reference record limited to accessible material.
- Apply traceable classification criteria to an analyzed paper and record unknown fields.

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.
