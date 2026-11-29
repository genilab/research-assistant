# Research-assistant requirements for findings-assess

## Intention and Purpose

- Package name: `findings-assess`.
- Catalog action: Catalog, interpret, or report supplied experiment observations.
- Primary agent role: `experiment-agent`.
- Discovery description: Use after observations exist and the researcher asks to record, interpret or report them.
- Scope and decision conditions: Use after observations exist and the researcher asks to record, interpret or report them.
- Dependencies: None.

## Requirements

- Register a saved experiment report in the master index through its owning topic.
- Catalog supplied observations with provenance separately from interpretations.
- Interpret the result record against the planned baseline, measures and decision rule.
- Index a report whose outcomes trace to catalogued observations, including null and mixed results.

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.
