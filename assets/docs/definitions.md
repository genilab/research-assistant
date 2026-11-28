---
project: Research-assistant
source_only_skills: []
release_profile: public
project_github: https://github.com/genilab/research-assistant.git
---

# Research-assistant Definitions

## Definitions

**Intention:** Provide a human-governed, multi-agent research practice that
turns an evolving portfolio of interests into traceable questions, hypotheses,
evidence, experiments, and scholarly manuscripts.

**Purposes:**

- Establish and periodically revisit research interests, core ideas, and core
  research questions before pursuing a research line.
- Curate references and source-backed knowledge, then connect it explicitly to
  research interests, claims, questions, and experiments.
- Develop and compare research lines, hypotheses, and candidate experiments
  while preserving uncertainty, alternatives, and explicit decision gates.
- Produce literature analyses, vision/challenges/opportunities papers, and
  empirical papers; revise manuscripts without inventing evidence or citations.
- Coordinate specialized agent roles under a human research lead. Agents advise,
  retrieve, synthesize, elaborate experiment designs, and draft; the human
  author approves consequential research, authorship, data, experiment, and
  publication decisions.

## Knowledge model

The research knowledge base extends Knowledge-worker's topic and provenance
model. Its authoritative layout is in [research-schema.md](research-schema.md):

- `knowledge/references/` catalogs works and evidence records.
- `knowledge/{topic-id}/` is one folder per confirmed main research interest,
  with a topic overview and source records.
- `knowledge/research/` retains ideas, research questions, hypotheses, research
  lines, experiment records, and manuscripts.

Every derived claim links to evidence or is marked as a proposal, inference, or
open question. The `INDEX.md` is a navigation and portfolio surface, not a
substitute for the records themselves.

## Operating cycle overview

This public project was copied from the Knowledge-worker baseline. The source
baseline's repository remains provenance only; it is not this project's
publication destination. A public repository destination and release process
must be explicitly configured before publishing.

The research cycle is **initialize portfolio → explore and curate → formulate
→ elaborate experiment → synthesize → communicate → reflect**. It is iterative, not
linear: each newly learned source, result, critique, or failed test can reopen
questions and cause the portfolio to be reconsidered. The dispatcher in
`AGENTS.md` assigns each action to a specialist skill and records decision
boundaries.

The canonical [research-cycle infographic](../diagrams/research-assistant-cycle-and-outputs.md)
links the seven stages to their outputs and shows how reflection reopens
research questions.

## Multi-agent operating model

The research lead is the accountable human. A coordinator routes a request to
specialists, consolidates outputs, and records only authorized changes. The
specialists are: portfolio steward, scout/curator, literature analyst,
research designer, experiment-design facilitator, manuscript author, and reviewer. They may
work sequentially or independently when their inputs are available; they do
not vote away the research lead's decisions.

Every handoff identifies inputs, output record paths, source evidence,
assumptions, unresolved questions, and the next decision. A result is never
presented as verified merely because an agent generated it. External retrieval,
data collection, compute spending, submission, contact with people, and
publication need explicit authorization at the action that causes them.

The project-development lifecycle remains **intention → requirements →
implementation → validation → documentation → verification → release**. It
governs the assistant itself; it does not replace the research cycle.

## Initialization boundary

This project was initialized from a copied Knowledge-worker baseline. Its public
README and baseline skills are retained as adapted project assets. Its configured
GitHub destination is https://github.com/genilab/research-assistant.git;
commits, synchronization, and publication remain separate authorized actions.
Research portfolio initialization remains the first operational action.

## Project folders

This project inherits TeamK project layout v1 from Knowledge-worker. See the [layout guide](../../skills/document-maintain/docs/project-layout.md).

- `knowledge/` Research interests, curated references, research records and manuscripts.
