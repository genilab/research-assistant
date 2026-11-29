# Research-assistant requirements for portfolio-initialize

## Intention and Purpose

- Package name: `portfolio-initialize`.
- Catalog action: Initialize or resume the research portfolio.
- Primary agent role: `knowledge-agent`.
- Discovery description: Elicit research interests, core ideas and questions. Record the researcher's choice of a line in its owning topic.
- Scope and decision conditions: Use `Initialize research portfolio` for this public action. Elicit research interests, core ideas and questions. Record the researcher's choice of a line in its owning topic.
- Dependencies: `topic-maintain`

## Requirements

- Refresh the topic inventory in the master index after the researcher confirms new interests.
- Inspect the existing topic index and linked records. Ask about the researcher's interests, motivating observations, tentative explanations and questions.
- Invite optional background material and use the researcher’s observations to develop candidate questions together.
- Compare candidate lines by the contribution, available evidence and first tractable question. Invite the researcher to choose, refine or defer. Retain an existing selection until the researcher changes it.
- Once confirmed, use topic-maintain for each missing interest and reuse matching topics. File ideas, questions, selection status and open decisions in the owning topic's ideas record. Link shared records from the other interests and update their topic INFO. Check the knowledge index for duplicate entries.
- Return the portfolio map and the selected line or open choice. On a repeat request present current records and apply only requested changes.

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.
