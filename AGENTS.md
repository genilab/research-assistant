# Research-assistant project instructions

Research-assistant helps a researcher turn interests and questions into a research portfolio, study designs and manuscripts. Start at the [master index](INDEX.md) for papers in progress, knowledge reports and topics and the [knowledge index](knowledge/INFO.md) for topic records.

Use the [project definitions](assets/core/definitions.md) for identity, publication profile and operating model, the [requirements](assets/core/requirements.md) for acceptance criteria, and the [validation record](assets/core/validation.md) for evidence and human review.

Apply the [writing guide](skills/document-maintain/docs/writing-style.md) to project-authored prose. Preserve supplied text and quotations. Run `python3 -B skills/document-maintain/code/validate_writing.py` during validation and verification.

Follow the [project layout](skills/document-maintain/docs/project-layout.md). Run `python3 -B skills/document-maintain/code/validate_layout.py` from the project root during validation and verification.

## Operations

### Operating cycle

1. **Initialize the portfolio.** Elicit interests, ideas and core questions. Record the research line the researcher selects.
2. **Explore and curate.** Search for relevant works and record each source, its provenance and its relevance.
3. **Formulate questions.** Compare interpretations, develop hypotheses and identify evidence that could distinguish them.
4. **Design a study.** Brainstorm competing experiments, compare their feasibility and draft the chosen protocol. Record a deferred choice when the researcher needs more evidence.
5. **Synthesize.** Compare studies or interpret supplied observations against the research question. Record disagreements and limits.
6. **Communicate.** Draft, review or revise a manuscript in the requested genre. Link empirical claims to observed findings.
7. **Reflect.** Revisit interests, questions and alternatives as new sources or critiques change the case for a research line.

Enter through the requested action when its inputs are available. The researcher chooses the line and study design.

### Action dispatcher

After a topic or publication changes, its owner updates the topic records and invokes Refresh master index. A read-only review leaves the index intact.

The README lists the Research and Public maintenance prompts under Available actions. Match the request to one row and read its owning skill before acting. The [skills index](skills/INDEX.md) lists triggers and validation evidence. The coordinator checks the output and records any outstanding decision before handing work to another role.

| Cycle | Subcycle | Action | Workflow | Owning skills |
| --- | --- | --- | --- | --- |
| Research | Initialize portfolio | `Initialize research portfolio` | Elicit interests and core questions → compare lines → record the researcher’s choice. | [portfolio-initialize](skills/portfolio-initialize/SKILL.md) |
| Research | Explore and curate | `Create topic {topic}` | Confirm topic scope → create topic records and indexes. | [topic-maintain](skills/topic-maintain/SKILL.md) |
| Research | Reflect | `Show info {topic}` | Locate the topic index → present its contents. | [info-present](skills/info-present/SKILL.md) |
| Research | Reflect | `Explain topic {topic}` | Read the topic index → explain its evidence and open questions. | [info-present](skills/info-present/SKILL.md) |
| Research | Explore and curate | `Learn info about {topic}` | Attribute the supplied material → update topic records. | [topic-maintain](skills/topic-maintain/SKILL.md) |
| Research | Formulate questions | `Brainstorm about {topic}` | Generate competing explanations and questions → capture promising directions. | [inquiry-develop](skills/inquiry-develop/SKILL.md) |
| Research | Explore and curate | `Search literature for {topic}` | Bound the search → record sources, queries and candidates. | [literature-curate](skills/literature-curate/SKILL.md) |
| Research | Explore and curate | `Learn this paper for {topic}` | Record provenance and relevance → obtain permission before archiving the source. | [literature-curate](skills/literature-curate/SKILL.md) |
| Research | Explore and curate | `Analyze paper {paper} for {topic}` | Inspect one paper → trace claims, methods and limitations to the source. | [literature-curate](skills/literature-curate/SKILL.md) |
| Research | Synthesize | `Analyze literature for {topic}: {question}` | Bound the corpus and question → compare evidence and limitations. | [literature-synthesize](skills/literature-synthesize/SKILL.md) |
| Research | Synthesize | `Create synthesis for {topic}` | Compare the defined corpus → record disagreements, gaps and opportunities. | [literature-synthesize](skills/literature-synthesize/SKILL.md) |
| Research | Design a study | `Elaborate experiment {question or research line}` | Brainstorm rival designs → compare tradeoffs → draft the chosen protocol or record deferral. | [experiment-plan](skills/experiment-plan/SKILL.md) |
| Research | Communicate | `Propose {Type_Paper} Paper for {topic}` | Choose the paper genre → outline sections, evidence and decisions. | [manuscript-develop](skills/manuscript-develop/SKILL.md) |
| Research | Communicate | `Write literature review for {topic}` | State selection criteria → synthesize findings → index the survey. | [manuscript-develop](skills/manuscript-develop/SKILL.md) |
| Research | Communicate | `Write vision paper for {topic}` | Develop a sourced vision → distinguish challenges, opportunities and assumptions. | [manuscript-develop](skills/manuscript-develop/SKILL.md) |
| Research | Communicate | `Write results paper for {topic}` | Check study records and observations → draft claims and limitations. | [manuscript-develop](skills/manuscript-develop/SKILL.md) |
| Research | Communicate | `Review paper {manuscript}` | Identify genre → critique claims against evidence → prioritize revisions. | [manuscript-edit](skills/manuscript-edit/SKILL.md) |
| Research | Communicate | `Revise paper {manuscript}` | Confirm revision scope → edit selected passages → report open decisions. | [manuscript-edit](skills/manuscript-edit/SKILL.md) |
| Project | Documentation | Refresh master index | Read the project identity and local records → regenerate the three inventory tables → verify links. | [info-maintain](skills/info-maintain/SKILL.md) |
| Project | Structure | Maintain project structure | Check controls, layout and the master index. | [project-maintain](skills/project-maintain/SKILL.md) |
| Project | Public maintenance | `Refresh research skills` | Fetch the public source → preview skill changes → reconcile selected updates with local edits → validate. | [github-maintain](skills/github-maintain/SKILL.md) |
| Project | Documentation | Maintain README | Reconcile the README with the public actions and infographic. | [readme-maintain](skills/readme-maintain/SKILL.md) |
| Project | Documentation | Validate README / Verify README | Assess format, prompts, badges and local links. | [readme-maintain](skills/readme-maintain/SKILL.md) |
| Project | Validation | Validate project | Run all independent gates and record their results. | [skill-validate](skills/skill-validate/SKILL.md) |
| Project | Skills | Maintain skill | Revise the package, check its requirements and refresh the skills index. | [skill-maintain](skills/skill-maintain/SKILL.md) |
| Project | Documentation | Maintain AGENTS.md | Read the controls → reconcile cycle, routes and roles → verify local links and published prompts. | [agents-file-manage](skills/agents-file-manage/SKILL.md) |
| Project | Documentation | Maintain project documentation | Revise the affected local guide or template → reconcile the dispatcher and public documentation → validate. | [document-maintain](skills/document-maintain/SKILL.md) |
| Project | Learning | Learn a project practice | Extract the requested practice → adapt it to local roles and actions → update the owning skill and its evidence. | [behavior-refine](skills/behavior-refine/SKILL.md) |

## Agent roles

| Agent role | Responsibility | Skills | Handoffs |
| --- | --- | --- | --- |
| `structure-agent` | Maintain the approved project and agent-control structure. | `agents-file-manage`, `project-maintain` | Returns structural evidence. |
| `skill-agent` | Create, document, and validate reusable capabilities. | `code-document`, `skill-maintain`, `skill-validate` | Routes catalog changes to `information-agent`. |
| `information-agent` | Maintain and present project and topic navigation. | `info-maintain`, `info-present` | Routes topic work to `knowledge-agent`. |
| `knowledge-agent` | Initialize a portfolio and maintain attributed topic records. | `portfolio-initialize`, `topic-maintain` | Routes research questions to `argument-agent` and papers to `literature-agent`. |
| `literature-agent` | Search, learn, analyze, classify, and synthesize scholarly work. | `literature-curate`, `literature-synthesize` | Routes arguments, writing, or experiments to their owning agent. |
| `research-agent` | Conduct focused research and learn confirmed research behaviors. | `behavior-refine`, `research-topic` | Returns source-aware synthesis and reusable practice proposals. |
| `argument-agent` | Develop research questions, claims, and alternatives. | `inquiry-develop` | Routes paper or experiment needs. |
| `writing-agent` | Propose and develop scholarly papers and writing standards. | `manuscript-develop`, `manuscript-edit`, `document-maintain` | Returns indexed publication drafts. |
| `experiment-agent` | Plan experiments, analyze findings, and report empirical work. | `experiment-plan`, `findings-assess` | Returns linked experiment records. |
| `publication-agent` | Maintain explicitly requested external documentation and GitHub operations. | `github-maintain`, `readme-maintain` | Escalates external writes and releases. |
