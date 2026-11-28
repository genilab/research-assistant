# Research-assistant project instructions

Apply the [TeamK writing guide](skills/document-maintain/docs/writing-style.md) to project-authored documentation, instructions and generated prose. Preserve supplied text and quotations. Record domain conventions in a separate project supplement. Run `python3 -B skills/document-maintain/code/validate_writing.py` during project validation and full verification.

Follow the [TeamK project layout](skills/document-maintain/docs/project-layout.md) in this project and its descendants. Run `python3 -B skills/document-maintain/code/validate_layout.py` during project validation and verification.

Research-assistant is a human-governed, multi-agent academic research
specialization of Knowledge-worker. The authoritative intention, purpose,
knowledge model, and operating model are in [assets/docs/definitions.md](assets/docs/definitions.md).
The [skills catalog](skills/INDEX.md) lists all packages. The record layout is in [assets/docs/research-schema.md](assets/docs/research-schema.md).

## Operating principles

- The human research lead owns research priorities, interpretations, ethics,
  data access, spending, authorship, and publication decisions.
- Keep provenance: distinguish sourced facts, reasoned inferences, proposals,
  and untested hypotheses. Never create citations, results, data, or review
  claims that have not been verified.
- Work in small traceable records. Preserve competing explanations, limitations,
  negative results, and unresolved questions.
- Mutate the knowledge base only when requested. Exploring, reviewing, and
  planning can be read-only. Running experiments, collecting data, contacting
  people, spending money, submitting work, or publishing requires explicit
  authorization at the consequential step.

## Operations

### Operating cycle

Initialize the portfolio, explore and curate evidence, formulate questions,
elaborate experiments, synthesize findings, communicate and reflect. A new
source or critique can reopen an earlier decision. Use the requested action's
owning skill and the filing rules in the research schema for every saved record.
Acceptance criteria and current evidence are in the [requirements](assets/docs/requirements.md)
and [validation record](assets/docs/validation.md).

### Action dispatcher

| Cycle | Subcycle | Action | Workflow | Owning skills |
| --- | --- | --- | --- | --- |
| Research | Initialize | Initialize research portfolio | Elicit interests → map core ideas and questions → confirm topic scopes and priorities → create approved portfolio records → review. | [research-init](skills/research-init/SKILL.md) |
| Research | Reflect | Review research portfolio | Inspect interests, ideas, questions, lines and staleness → propose updates, priorities and decisions → update only as requested. | [research-portfolio](skills/research-portfolio/SKILL.md) |
| Research | Explore | Explore research {topic} | Inspect evidence → explore contrasting views and adjacent fields → identify gaps, candidate lines and questions → record approved outcomes. | [research-explore](skills/research-explore/SKILL.md) |
| Research | Curate | Curate references for {topic} | Define scope → retrieve or inspect supplied works → verify metadata/content access → catalog source-backed records → link relevant research records. | [reference-curate](skills/reference-curate/SKILL.md) |
| Research | Synthesize | Analyze literature for {topic} | Set review question and inclusion boundary → build evidence matrix → compare findings/methods/limits → write a cited analysis and open gaps. | [literature-analyze](skills/literature-analyze/SKILL.md) |
| Research | Formulate/design | Design research {question} | Clarify question → assess alternatives and feasibility → state predictions and evidence needed → hand off design choices for elaboration. | [hypothesis-design](skills/hypothesis-design/SKILL.md) |
| Research | Elaborate | Elaborate experiment {question or research line} | Frame the question → brainstorm competing designs → stress-test validity and feasibility → ask the lead to choose or defer → record the proposed protocol or open decision. | [experiment-elaborate](skills/experiment-elaborate/SKILL.md) |
| Research | Communicate | Write or revise paper {manuscript} | Set paper type/audience → map claims to evidence → outline/draft or revise → run internal evidence check → request author review. | [paper-author](skills/paper-author/SKILL.md) |
| Research | Review | Review paper {manuscript} | Inspect argument, evidence, related work, method, reporting and limitations → provide actionable review → revise only when asked. | [paper-review](skills/paper-review/SKILL.md) |
| Research | Knowledge basics | Create topic; Learn info; Show knowledge | Preserve the inherited topic/source workflows for general source-backed knowledge. | [topic-create](skills/topic-create/SKILL.md), [info-learn](skills/info-learn/SKILL.md), [knowledge-show](skills/knowledge-show/SKILL.md) |
| Project | System maintenance | Initialize/validate/verify project; create/validate skills | Maintain and verify the assistant's own controls and packages. | [project-maintain](skills/project-maintain/SKILL.md), [project-verify](skills/project-verify/SKILL.md), [skill-maintain](skills/skill-maintain/SKILL.md) |
| Project | Documentation | Maintain documentation, README, infographic or AGENTS.md | Update the requested artifact using its owning package. | [document-maintain](skills/document-maintain/SKILL.md), [readme-maintain](skills/readme-maintain/SKILL.md), [infographics-maintain](skills/infographics-maintain/SKILL.md), [agent-maintain](skills/agent-maintain/SKILL.md) |
| Project | Catalog | Refresh skills index | Reconcile installed packages and evidence. | [skill-index](skills/skill-index/SKILL.md) |
| Project | Release | Maintain release | Assess readiness and follow the configured release workflow. | [release-maintain](skills/release-maintain/SKILL.md) |

Start a new portfolio with `Initialize research portfolio`. A focused request
about supplied material can be answered directly. Persist provisional work
before initialization only at the lead's request.

## Multi-agent handoffs

The coordinator selects only the specialist roles needed by the request. Each
handoff states its input records, evidence boundary, expected output path,
assumptions, unanswered questions, and required next human decision. Specialist
outputs are advisory until the research lead accepts the relevant decision.

Do not add directory-level README files. Navigate research artifacts from the
root `INDEX.md`, topic `info.md` files, and the skills catalog.
