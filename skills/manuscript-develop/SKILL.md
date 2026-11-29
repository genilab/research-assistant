---
name: manuscript-develop
description: "Use for a new manuscript or a paper blueprint when a topic and intended contribution are known."
---

# Develop a research manuscript

## Scope

Use for a new manuscript or a paper blueprint when a topic and intended contribution are known.
Catalog action: Propose, outline, or draft a topic manuscript in its requested genre.
Primary agent role: writing-agent.

## Workflow

1. Confirm topic, audience, requested deliverable, contribution, scope and available evidence. Apply the [publication standard](docs/publication-writing-standard.md) and [genre guide](docs/manuscript-genres.md). Read the topic records and the evidence required for the selected genre.
2. Choose the requested operation below.

   - `Propose {Type_Paper} Paper for {topic}` — Choose the requested Vision, Survey, Experimentation, Results or Positioning form. Specify each section’s purpose, claims, evidence, relationship to neighboring sections and gaps. Save `publications/{paper-type}-{slug}-proposal.md`. A proposal stops at a blueprint.
   - `Structure paper for {topic}: {title}` — Map the central question or thesis, burden of proof, counterarguments and section dependencies. Preserve a contested thesis as an open choice. Save `publications/{paper-slug}-outline.md` with a section-by-section evidence map.
   - `Write literature review for {topic}` — Use the question, corpus, selection method and comparisons. Request literature-synthesize when comparative work is needed. Draft `publications/literature-review-{slug}.md` with a bounded account of selection, findings and limits.
   - `Write vision paper for {topic}` — Confirm audience, horizon and vision. Ground challenges and opportunities in cited evidence and name the assumptions, risks and indicators that would change the outlook. Save `publications/vision-paper-{slug}.md`.
   - `Write positioning paper for {topic}` — State the decision, proposed position and criteria. Develop defensible alternatives and rebuttals, including where value judgments affect the recommendation. Save `publications/positioning-paper-{slug}.md`.
   - `Write results paper for {topic}` — Require a linked plan and catalogued observations. Trace every empirical claim to a result, including negative and inconclusive findings. Distinguish inference from observation. Save `publications/results-paper-{slug}.md`.

3. Record type, status, purpose or corpus, date and a relative link in `publications/INFO.md`. Maintain one current paper row per manuscript using the [index format](../info-maintain/docs/info_format.md). Update topic INFO and invoke `Refresh master index` after saving or superseding a proposal, outline or draft. Report evidence gaps and open editorial decisions.

## Constraints

Draft within the requested scope. Missing methods, data, citations and stakeholder agreement stay explicit. Editing an existing manuscript belongs with manuscript-edit.

## Dependencies

- `literature-synthesize`
