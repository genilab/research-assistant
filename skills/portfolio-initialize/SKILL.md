---
name: portfolio-initialize
description: Elicit research interests, core ideas and questions. Record the researcher's choice of a line in its owning topic.
---

# Initialize research portfolio

## Scope

Use `Initialize research portfolio` for this public action. Elicit research interests, core ideas and questions. Record the researcher's choice of a line in its owning topic.
Catalog action: Initialize or resume the research portfolio.
Primary agent role: knowledge-agent.

## Workflow

1. Read `docs/plan.md`.
2. Inspect the existing topic index and linked records. Ask about the researcher's interests, motivating observations, tentative explanations and questions. Invite the researcher to share a paper, notes or a rough idea if they have one. Ask what drew their attention and use their answer to frame candidate questions together.
3. Compare candidate lines by the contribution, available evidence and first tractable question. Invite the researcher to choose, refine or defer. Retain an existing selection until the researcher changes it.
4. Once confirmed, use topic-maintain for each missing interest and reuse matching topics. File ideas, questions, selection status and open decisions in the owning topic's ideas record. Link shared records from the other interests and update their topic INFO. Check the knowledge index for duplicates, then refresh the master index after confirmed topic changes.
5. Return the portfolio map and the selected line or open choice. On a repeat request present current records and apply only requested changes.

## Constraints

A proposed idea retains its status until the researcher confirms a change. Ask about ambiguous topic matches before writing.

## Dependencies

- `topic-maintain`
