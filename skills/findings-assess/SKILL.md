---
name: findings-assess
description: "Use after observations exist and the researcher asks to record, interpret or report them."
---

# Assess observed findings

## Scope

Use after observations exist and the researcher asks to record, interpret or report them.
Catalog action: Catalog, interpret, or report supplied experiment observations.
Primary agent role: experiment-agent.

## Workflow

1. Identify the plan, experiment ID, data or artifact locator, conditions and measures. Read the [experimentation standard](../experiment-plan/docs/experimentation-standard.md). If evidence is missing, identify what is needed for the requested output.
2. Choose the requested operation below.

   - `Catalog results for {topic}` — Record provenance, units, conditions, transformations, exclusions, deviations and actual outcomes. Link raw artifacts unchanged. Write `experiments/{experiment-id}-results.md` and update the experiment index and topic INFO. Keep the original observations distinct from interpretation.
   - `Analyze findings for {topic}` — Compare catalogued observations with the planned baseline, measures and decision rule. Identify what was unmeasured, rival explanations and limits to generalization. Append the analysis to the result record and update the experiment index and topic INFO.
   - `Report experiment for {topic}` — Use the plan, results record and [scholarly writing standard](../document-maintain/docs/scholarly-writing-standard.md). Describe the question, design, materials, results, interpretation, limitations and implications. Link each outcome to its record, including null and conflicting results. Save `publications/experimental-report-{slug}.md` and link it from the publication and experiment indexes and topic INFO. Register the saved report as `report` and invoke `Refresh master index`.

3. Return the linked record and specify which conclusions the design supports. An empirical manuscript is a separate request to manuscript-develop.

## Constraints

Use supplied observations. Do not execute experiments or analysis code, alter raw data, or turn predictions into results.
