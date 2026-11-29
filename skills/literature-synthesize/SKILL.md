---
name: literature-synthesize
description: "Use for a cross-paper evidence analysis or a reusable synthesis of an identified topic corpus."
---

# Synthesize a research corpus

## Scope

Use for a cross-paper evidence analysis or a reusable synthesis of an identified topic corpus.
Catalog action: Compare a bounded corpus and synthesize evidence for a question.
Primary agent role: literature-agent.

## Workflow

1. Confirm the topic, question, corpus boundary, intended depth and comparison dimensions. Read the [evidence synthesis model](docs/evidence-synthesis-model.md) and the [publication standard](../manuscript-develop/docs/publication-writing-standard.md). Label full-text, abstract-only and secondary evidence.
2. Choose the requested operation below.

   - `Analyze literature for {topic}: {question}` — Build a source inventory and evidence matrix. Compare populations, methods, outcomes, conflicts and applicability to the given question. Trace each conclusion to a source and mark your inference. Write `publications/literature-analysis-{slug}.md` with controls, selection note, comparative findings, uncertainty and references. Add a dated publication-index entry.
   - `Create synthesis for {topic}` — Use topic paper analyses and classifications to build a comparison table and dated synthesis in `publications/`. Show patterns, genuine disagreements, gaps, opportunities and which additional references could change the picture. Link the synthesis from the publication index, paper index and topic INFO.

3. Report the corpus and its limits, strongest supported conclusions and open questions. If a survey manuscript is requested, pass the selection record and evidence matrix to manuscript-develop.

For a saved synthesis or literature analysis, register the output as `report` in the topic publication index and invoke `Refresh master index`.

## Constraints

Do not extend a bounded corpus without a request. A vote count cannot establish truth; systematic coverage requires an actual documented selection method.

## Dependencies

- `manuscript-develop`
