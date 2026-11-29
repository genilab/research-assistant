---
name: topic-maintain
description: "Create a confirmed topic, record supplied learning in an existing topic, or reconcile navigation against the folders on disk."
---

# Maintain research topics

## Scope

Create a confirmed topic, record supplied learning in an existing topic, or reconcile navigation against the folders on disk.
Catalog action: Maintain topic records and reconcile the knowledge index.
Primary agent role: knowledge-agent.

## Workflow

1. Resolve the topic name through knowledge/INFO.md. Identify whether the requested change concerns the topic schema, a supplied source, or the index. Clarify a collision or ambiguous destination before writing.
2. Choose the requested operation below.

   - `Create topic {topic}` — Derive a lowercase hyphenated slug. Create references/, the information, ideas and references Markdown records named for the slug, and the papers, experiments and publications INFO indexes. Use the [topic template](docs/topic-info-template.md) for topic INFO. Seed only the confirmed discussion or empty states and add the topic link to knowledge/INFO.md. Record the confirmed scope in topic INFO and initialize the publication register using the [index format](../info-maintain/docs/info_format.md).
   - `Learn info about {topic}` — Accept `Absorb info about {topic}` and the earlier `$info-learn` wording for this mode. Copy a supplied source unchanged to references/ under a collision-safe name, or retain its precise locator. Record date, source type and relevance in the refs record. Append attributed learning to the info record and proposals or questions to the ideas record. For a supplied academic paper, obtain explicit approval before archiving its file.
   - `Reconcile the knowledge base` — Compare each folder with the required schema and verified topic links. Rebuild navigation from those folders, preserving an empty index in a new starter. Report missing records or ambiguous identities. Supply verified topic facts for README work only when its profile requires them.

3. Refresh the affected topic summary and knowledge index, then invoke `Refresh master index` when topic names, scopes, paths or publications change. Report changed paths and unresolved provenance. Preserve existing records on repeat requests; surface conflicting claims.

## Constraints

Learning requires an existing topic. Reconciliation repairs navigation only. Preserve source material and research decisions.
