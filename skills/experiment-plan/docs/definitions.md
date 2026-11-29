# Research-assistant requirements for experiment-plan

## Intention and Purpose

- Package name: `experiment-plan`.
- Catalog action: Plan one topic experiment.
- Primary agent role: `experiment-agent`.
- Discovery description: Design one topic-local experiment with a testable question, method, measures, validity checks, and decision conditions.
- Scope and decision conditions: Use `Elaborate experiment {question or research line}` for a design session.
The existing request `Plan experiment for {topic}` also accepts a
research question, claim, or decision to test. It receives the topic and
available constraints, then produces an experiment plan. Ask for clarification
when the question, comparison, measure, available materials, or ethical scope
is insufficiently defined.
- Dependencies: `findings-assess`

## Requirements

- Compare candidate designs with the researcher and record their choice or deferral before writing a proposed protocol.
- Require a research question, testable claim, and available constraints.
- Specify comparison, measures, procedure, analysis, and decision conditions.
- Record validity, ethical, and operational limits.
- Create and index a topic-local plan without reporting results.

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.
