<h1 align="center">Research-assistant</h1>

<p align="center">A human-governed, multi-agent practice for developing rigorous academic research.</p>

![Interests, questions and papers feed the seven-stage research cycle and produce references, proposed protocols and manuscripts.](assets/diagrams/research-cycle.svg)

<p align="center">
  <img alt="Agent Skills: 21" src="https://img.shields.io/badge/Agent%20Skills-21-6A1B9A">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-2E8B57"></a>
</p>

## Overview

Research-assistant is a public specialization of Knowledge-worker for academic
research. It helps a researcher turn an evolving portfolio of interests into
traceable ideas, questions, hypotheses, related work, proposed experiments, and
scholarly manuscripts. Its specialist agents curate knowledge, explore competing
views, synthesize literature, develop research designs, draft papers, and review
manuscripts—while the human research lead remains accountable for every
consequential decision.

<p align="center"><strong>Initialize portfolio → Explore & curate → Formulate → Elaborate experiment → Synthesize → Communicate → Reflect</strong></p>

The experiment stage ends when the lead chooses a proposed protocol or records
an open design decision.

### Why do we need this?

- **Keep research coherent.** Maintain a portfolio of main interests, core
  ideas, open questions, hypotheses, and research lines instead of losing them
  across notes and conversations.
- **Build on evidence.** Catalog related work with its original source, use
  cited literature analysis, and distinguish verified evidence from inference,
  proposals, and unknowns.
- **Explore without premature commitment.** Compare alternative viewpoints,
  explanations, and study designs before selecting a direction.
- **Make research assets reusable.** Connect references, ideas, questions,
  research assets, proposed experiments, and papers through a navigable
  knowledge graph.
- **Preserve human judgment.** The research lead controls priorities, ethics,
  data access, interpretation, authorship, and publication.

## How it works

Research-assistant has two complementary layers:

- A **research portfolio** starts with confirmed main research interests. Each
  interest receives a topic overview and source-backed knowledge.
- A **research record system** captures ideas, questions, hypotheses, research
  lines, proposed experiments, and manuscripts as separate, linked artifacts.

The knowledge base is organized as follows:

```text
knowledge/
├── references/              # curated scholarly works and evidence records
├── {topic-id}/              # one folder for each main research interest
│   ├── info.md
│   └── source/
└── research/
    ├── ideas/
    ├── questions/
    ├── hypotheses/
    ├── lines/
    ├── experiments/
    └── manuscripts/
```

Each record preserves its status, associated topics, evidence, relationships,
and open decisions. The full schema is available in
[research-schema.md](assets/docs/research-schema.md).

## Getting started

This project is ready to use from a local checkout. Its public destination is
[genilab/research-assistant](https://github.com/genilab/research-assistant).
Use the repository once its first project release or commit has been published.

1. Open the project with an agent that can read [AGENTS.md](AGENTS.md).
2. Request `Initialize research portfolio`.
3. Confirm your main research interests, core ideas, initial questions, and
   portfolio priorities.
4. Continue with curation, analysis, design, authoring, or review actions as
   the portfolio develops.

The initialization step is intentionally first: it grounds later work in the
researcher's own interests rather than letting a tool invent a research agenda.

## Available actions

These are requests to the research assistant, not shell commands. Detailed
workflows and boundaries are listed in the [skills catalog](skills/INDEX.md).

| Need | Request | Result |
| --- | --- | --- |
| Establish a research agenda | `Initialize research portfolio` | Confirmed main interests, core ideas, and initial research questions. |
| Reassess priorities | `Review research portfolio` | A decision-ready view of active, stalled, and emerging research lines. |
| Generate new directions | `Explore research {topic}` | Competing viewpoints, gaps, candidate questions, and provisional directions. |
| Build a related-work collection | `Curate references for {topic}` | Provenance-preserving reference records linked to relevant research assets. |
| Understand a field | `Analyze literature for {topic}` | A bounded, cited synthesis of findings, methods, disagreements, and gaps. |
| Turn a question into a study | `Design research {question}` | A hypothesis, competing explanations and the evidence needed to distinguish them. |
| Develop an experiment | `Elaborate experiment {question or research line}` | A proposed protocol developed through structured brainstorming and feasibility checks. |
| Draft or revise a manuscript | `Write or revise paper {manuscript}` | An evidence-bounded vision, literature, or empirical-paper draft. |
| Assess a manuscript | `Review paper {manuscript}` | Actionable review of argument, evidence, methods, reporting, and limitations. |

For topic-level knowledge work, use `Create topic {name}`, `Learn info about
{topic}`, or `Show knowledge [ALL or topic]`. The topic overview keeps the
documents and summaries together.

## Research safeguards

Research-assistant is designed to make uncertainty visible. It does not invent
citations, data, experimental results, or reviewer consensus. It preserves
negative and inconclusive findings, records access limitations, and separates
what a source establishes from what the researcher may want to test next.

External retrieval, data collection, access to restricted systems, expenditure,
contact with people, submission, and publication require explicit authorization
at the point of action. See [AGENTS.md](AGENTS.md) for the complete operating
principles and action dispatcher.

## Project status

The project has a public release profile and uses the [MIT License](LICENSE).
The configured destination is [genilab/research-assistant](https://github.com/genilab/research-assistant).
The validation record documents the implemented capability set and the remaining
operational exercises in [validation.md](assets/docs/validation.md).
