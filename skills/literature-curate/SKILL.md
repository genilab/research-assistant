---
name: literature-curate
description: "Use for a bounded academic search, ingesting a selected paper, analyzing its argument, or classifying it against topic criteria."
---

# Curate research literature

## Scope

Use for a bounded academic search, ingesting a selected paper, analyzing its argument, or classifying it against topic criteria.
Catalog action: Find and curate individual papers for a research topic.
Primary agent role: literature-agent.

## Workflow

1. Resolve the topic, requested scope and source access. Check the paper index for an existing identifier before creating records. Perform the requested mode independently; search results do not trigger archival or analysis.
2. Choose the requested operation below.

   - `Search literature for {topic}` — Confirm the question, allowed sources, dates, depth and inclusion, exclusion and deduplication rules. Log queries, dates, sources, identifiers and selection reasons in the topic ideas record. Prioritize primary research. Present candidate papers with locators and limitations; ranking and citation counts alone do not establish quality. Let the researcher select which to learn.
   - `Learn this paper for {topic}` — Confirm the paper identity, provenance and topic relevance. Choose a collision-safe paper ID. Archive a supplied file unchanged only after explicit researcher approval. Keep the source locator when using a reference. Link the record from the paper index and topic INFO. Leave content claims and classification open until assessed.
   - `Analyze paper {paper} for {topic}` — Read the accessible source using the [paper analysis method](docs/paper-analysis-method.md) and [scholarly writing standard](../document-maintain/docs/scholarly-writing-standard.md). Separate extraction from interpretation of thesis, reasoning, framing, evidence and limitations. Write `papers/{paper-id}/analysis.md` and references.md with one paragraph per accessible bibliographic entry, marking missing or partial bibliographies and update the paper index.
   - `Classify paper {paper} for {topic}` — Use the existing analysis and the [classification schema](docs/classification-schema.md). Cite the source location or label the inference or unknown for each field. Save `papers/{paper-id}/classification.md` and update the paper index and topic INFO.

3. Return source locators, updated records, coverage and access limits. A corpus-level question belongs with literature-synthesize; a manuscript critique belongs with manuscript-edit.

## Constraints

A search hit is a candidate. Preserve original files and prior records. A paper analysis does not carry an editorial recommendation.
