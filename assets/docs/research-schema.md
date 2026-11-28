# Research Knowledge Schema

All paths are relative to the project root. IDs are lowercase ASCII with
internal hyphens; do not overwrite, merge, or rename an existing record without
an explicit request.

```text
knowledge/
├── references/
│   └── {reference-id}.md
├── {topic-id}/
│   ├── info.md
│   └── source/
│       └── {document-id}_info.md
└── research/
    ├── ideas/{idea-id}.md
    ├── questions/{question-id}.md
    ├── hypotheses/{hypothesis-id}.md
    ├── lines/{line-id}.md
    ├── experiments/{experiment-id}.md
    └── manuscripts/{manuscript-id}.md
```

`knowledge/references/` contains a record for each curated work. It preserves a
durable source locator, bibliographic facts actually available, a concise
source-backed contribution summary, limitations, and links to relevant topic or
research records. Do not fabricate authors, venue, year, DOI, findings, or
access to a full text.

Each `knowledge/{topic-id}/info.md` follows the inherited topic schema and is
the overview for one main research interest. The initial portfolio action is
the only action that creates a main topic without a separate request.

Every `knowledge/research/*/{id}.md` begins with a small status block: `Status`,
`Topics`, `Evidence`, `Related records`, `Created`, and `Last reviewed`. It then
states the record's content and open decisions. Use links relative to the
record. A proposed relationship remains a proposal until backed by recorded
evidence.

Experiment records add `Question`, `Hypothesis`, `Candidate designs`, `Method`,
`Data/materials`, `Analysis plan`, `Expected result patterns`, `Limitations`,
and `Reproducibility`. `Results` remains empty or absent until a separately
authorized future execution process produces evidence. Manuscript records add
`Type`, `Audience`, `Claim/evidence map`, `Status`, and `Revision notes`.
Preserve null/unknown values rather than filling gaps with plausible content.

## Filing and retrieval

Use the root index as the entry point. Register each artifact once in its owning
table when saving it, with a link relative to the index. Links within records
resolve relative to the record. Create missing parent directories during the
first authorized write. On a retry, reuse the same record and row. Resolve ID
or source conflicts with the lead before writing.

| Artifact | Root index table | Detail |
| --- | --- | --- |
| Main interest | Research portfolio | Link to the topic overview. The topic's Documents list owns its source entries. |
| Curated work | Curated references | One record per work, linked to every relevant interest. Record the access level and original locator. |
| Idea, question, hypothesis, line, proposed experiment | Research records | Include type, topics and current status. Link the originating question and supporting evidence as available. |
| Survey, vision paper, empirical paper | Manuscripts | For a saved standalone literature synthesis, use manuscript type `survey`. A related-work section belongs to its parent manuscript. |

Check the new row, record links and status together before reporting completion.
For a conversation-only draft or review, return the text in the conversation.
