---
name: topic-create
description: Create one topic node and index entry when asked to create a knowledge topic; preserve existing topics.
---

# Create Topic

Read [the knowledge schema](docs/knowledge-schema.md) and the project's
`assets/docs/research-schema.md`. This skill owns the inherited main-topic
schema; coordinate changes with learning and display skills. Resolve the project
root as the directory containing this package’s `skills/` tree, and use its
`knowledge/` directory and root `INDEX.md`. `references` and `research` are
reserved research containers, not topic IDs. Reject path escapes and symlinks
outside the root. Before writes, confirm ownership and the master index Research
portfolio / Main research interest / Scope table.

## Workflow

1. Read the schema and resolve the supplied name, scope and normalized ID. Request missing scope or resolve ambiguous identity before writing.
2. Check the knowledge root and master index for reserved IDs, ID/display-name collisions, invalid path segments, an existing destination and a compatible table. On any collision, report it without overwriting or merging. Confirm the index can be updated before creating the topic.
3. Create the topic directory, its `info.md` and empty `source/` subfolder using the schema. Summarize the confirmed topic scope and leave its Documents list empty; do not invent knowledge or create auxiliary files.
4. Add the new valid node to the root master index's Research portfolio table, with its scope, status and a relative link to `info.md`. Preserve existing rows and other research tables; stop on ambiguous or incompatible index structure.
5. Check that `info.md`, `source/` and the portfolio link and scope agree and that unrelated research tables are unchanged. Report failures and any partial changes without claiming success. Return the node path and fields created for review; learning is a separate action. Explain that an empty `source/` may not survive Git cloning and learning will recreate it when needed.

## Boundary

One complete empty node and an index entry; does not learn sources.
