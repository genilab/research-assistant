---
name: experiment-plan
description: Design one topic-local experiment with a testable question, method, measures, validity checks, and decision conditions.
---

# Plan Experiment

## Scope

Use `Elaborate experiment {question or research line}` for a design session.
The existing request `Plan experiment for {topic}` also accepts a
research question, claim, or decision to test. It receives the topic and
available constraints, then produces an experiment plan. Ask for clarification
when the question, comparison, measure, available materials, or ethical scope
is insufficiently defined.
Catalog action: Plan one topic experiment.
Primary agent role: experiment-agent.

## Workflow

1. Read `docs/experimentation-standard.md`, topic ideas, and relevant evidence. Use the [design session guide](docs/experiment-design-session.md) to compare alternatives.
2. Restate the decision and what observation could challenge the hypothesis. Elicit the researcher's constraints. Generate materially different candidate designs, including an alternative explanation or disconfirming test.
3. Compare each design's baseline, measures, expected result patterns, threats to validity, access, cost and feasibility. Recommend a design with reasons and ask which to develop. If the choice is deferred, return the alternatives and open decision.
4. After the researcher selects a design, specify materials, procedure, analysis, reproducibility and stop conditions. Link the question, alternatives and choice in the proposed plan under `experiments/{experiment-id}-plan.md`. Update the experiment index once and link it from topic INFO.
5. Record expected patterns as predictions. Observed results supplied later belong to `findings-assess`.

## Constraints

- Do not invent data access, approval, feasibility, or expected findings.
- Do not execute an experiment, alter data, or write a result report here.

## Dependencies

- `findings-assess`
