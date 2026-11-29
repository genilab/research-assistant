<h1 align="center">Research-assistant</h1>

<p align="center">A multi-agent research assistant for maintaining research projects, designing studies, and helping with publications.</p>

![A human research lead works with a writer, curator, analyst, and experimenter. Research interests, sources, and questions feed a cycle that produces linked references, research assets, ideas, experiments, and papers.](assets/diagrams/research-assistant-cycle-and-outputs.png)

<p align="center">
  <img alt="Agent Skills" src="assets/diagrams/implementation.svg">
  <img alt="Python: 3.9+" src="assets/diagrams/python.svg">
  <img alt="Skills: 21" src="assets/diagrams/skills.svg">
  <a href="LICENSE"><img alt="License: MIT" src="assets/diagrams/license.svg"></a>
</p>

## Overview

Research-assistant keeps a Markdown portfolio organized by research topic. Each topic connects questions and hypotheses to papers, study plans, findings, and manuscripts. You can trace a claim in a draft back to the paper or observation that supports it.

The research cycle works as follows.

<p align="center"><strong>Initialize portfolio → Explore and curate → Formulate questions → Design a study → Synthesize → Communicate → Reflect</strong></p>

You can enter the cycle at any stage. You choose the research line and decide which study design to develop. In the diagram, “Execute” is the step where you carry out the study. The assistant can help interpret the observations you supply. A new paper or a critique can reopen an earlier question.

### Why do we need this?

Research-assistant helps researchers keep track of the decisions between reading a paper and writing one.

- **Keep claims traceable.** Follow a manuscript claim to the source, observation, or open question behind it.
- **Understand disagreements.** Compare study populations, methods, and outcomes to see whether two papers answer the same question.
- **Choose a useful experiment.** Compare rival explanations and decide which design could distinguish them.
- **Write from the evidence.** Keep proposals, observations, and interpretations distinct through drafting and revision.

## Getting started

Clone the repository into a folder for your research portfolio.

```sh
git clone https://github.com/genilab/research-assistant.git my-research-portfolio
cd my-research-portfolio
```

Open the clone with an assistant and request `Initialize research portfolio`. Tell it which areas interest you, what sparked your curiosity, and what you’d like to understand. If you already have a paper, notes, or a rough idea, share what you’d like to build on. The assistant will ask follow-up questions, help you turn those ideas into research questions, and compare possible lines of inquiry with you. You decide which line to explore first, or what you’d like to learn before choosing.

### Saving your copy

You can work entirely on your computer. Once you start collecting notes or drafting a paper, we recommend saving your portfolio to a **private GitHub repository**. That gives you an off-device copy of the work you push and lets you choose who can access it.

Create an empty private repository in your GitHub account. Commit the research files you want to save, then run these commands once from your portfolio folder, replacing `YOUR-ACCOUNT` and the repository name with your own. [GitHub’s repository creation guide](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)

```sh
git remote rename origin upstream
git remote add origin https://github.com/YOUR-ACCOUNT/my-research-portfolio.git
git push -u origin HEAD
```

After that, commit your changes and run `git push` whenever you want to save another copy.

### Keeping it up to date

Ask your assistant to `Refresh research skills`. It fetches the latest version from the public Research-assistant repository and shows you what changed in `skills/`. You choose which updates to bring into your copy. If you’ve customized a skill, the assistant shows you the overlap so you can decide what to keep.

The refresh works with a local-only portfolio too. It updates the selected skills while preserving your research notes, references, experiments, and manuscripts.

## Available actions

Send these requests to the assistant in chat. Replace each placeholder with your topic, question, paper, or manuscript path. The [skills catalog](skills/INDEX.md) describes the underlying workflows.

- `Initialize research portfolio` elicits your interests, compares candidate lines, and records your choice.
- `Create topic {topic}` creates the topic and its indexes for sources, experiments, and manuscripts.
- `Show info {topic}` displays the topic’s current index.
- `Explain topic {topic}` summarizes what is known, which directions are active, and which decisions remain open.
- `Learn info about {topic}` adds supplied material with its source and records tentative ideas separately.
- `Brainstorm about {topic}` develops questions, hypotheses, competing explanations, and next steps.
- `Search literature for {topic}` finds candidate papers and records how they were selected.
- `Learn this paper for {topic}` registers a supplied paper with its provenance and relevance.
- `Analyze paper {paper} for {topic}` examines one paper’s claims, methods, evidence, and limitations.
- `Analyze literature for {topic}: {question}` compares what a defined set of papers can establish about a question.
- `Create synthesis for {topic}` brings together findings across papers and identifies disagreements and gaps.
- `Elaborate experiment {question or research line}` compares candidate designs and drafts a proposed protocol once you choose one.
- `Propose {Type_Paper} Paper for {topic}` outlines the sections, evidence needs, and open decisions for the chosen paper type.
- `Write literature review for {topic}` drafts a survey with its selection method, comparative findings, and limitations.
- `Write vision paper for {topic}` develops a research vision, its challenges and opportunities, and the assumptions behind it.
- `Write results paper for {topic}` drafts an empirical paper linking its claims to the study plan and observed findings.
- `Review paper {manuscript}` returns a critique with evidence and revision priorities.
- `Revise paper {manuscript}` applies requested edits and flags unresolved questions for the author.
- `Refresh research skills` previews updates from the public repository and applies the skill changes you choose.
