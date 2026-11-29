---
project: Research-assistant
source_only_skills: []
release_profile: public
project_github: https://github.com/genilab/research-assistant.git
---

# Research-assistant definitions

## Project description

A multi-agent research assistant for maintaining research projects, designing studies, and helping with publications.

## Intention and purpose

Help a researcher develop an academic research portfolio, connect scholarly claims to sources, compare competing hypotheses and designs, and write manuscripts supported by the available evidence.

## Operating model

Start by eliciting research interests, ideas and questions, then let the researcher select a line. The coordinator routes the requested action to its owning skill. Literature and findings inform new questions, alternative explanations and revisions. Experiment elaboration compares candidate designs before the researcher selects a protocol. The writing workflows distinguish vision and survey papers from reports of observed results. The [dispatcher](../../AGENTS.md) specifies each handoff.

## Project folders

Research-assistant uses project layout v1. Core component documentation lives in `assets/core/`. Keep published visuals, including README badges, in `assets/diagrams/`. Each skill keeps its methods and validation evidence in its own `docs/` directory. Research outputs are indexed under their topic in `knowledge/`. The [layout guide](../../skills/document-maintain/docs/project-layout.md) defines the local controls. Each research topic keeps attributed information, ideas, references and indexes for papers, experiment records and publications.

- `knowledge/` holds the topic inventory. Each confirmed topic links its sources, ideas, papers, experiment records and manuscripts. The distributed starter contains only the knowledge index.
- `temp/` may hold disposable local migration work. Git excludes this folder from the starter.
