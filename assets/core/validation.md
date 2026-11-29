# Research-assistant validation

## Pending Actions

Human review of the project structure and research workflows is pending.

## Latest Automated Validation

**2026-11-29 · PASS.** The [full project validator](../../skills/skill-validate/docs/full-validation.md) passed all 18 checks in the working tree and in an isolated copy of the distributable files. Both runs used Python 3.9.6 and PyYAML 6.0.3.

All 37 tests passed across five suites. The writing check covered 113 Markdown files with zero warnings and zero baseline errors. The documentation identity check covered the [requirements register](requirements.md), this dashboard, all 21 skill packages, the starter knowledge guide and project templates. The 21 package requirements records and 21 validation records were regenerated using the configured project name. The dispatcher and README checks verified 19 Available actions, including 18 research prompts and `Refresh research skills`.

The [validation skill](../../skills/skill-validate/docs/full-validation.md#research-workflow-exercises) records earlier design, literature and paper-review exercises. This run assessed the implementation and its tests. Human acceptance is recorded separately.

## Validation Status

| Element | Evidence / attention required | Automated Validation | Human Validation |
| --- | --- | --- | --- |
| Folder structure | The layout checker found the project controls in `assets/core/` and verified their dispatcher links. The integrity manifest pins seven portable files. | PASS | PENDING |
| Project definitions and requirements | The four configuration fields and requirement register passed structural checks. | PASS | PENDING |
| Requirement alignment | The [register](requirements.md) gives each requirement an observable check. Every package plan references existing requirement IDs. | PASS | PENDING |
| Skill alignment | All 21 packages have conforming headers, definitions and validation records. The skills index matches the package inventory and evidence. | PASS | PENDING |
| Master index (INDEX.md) | The generated master index lists papers in progress, knowledge reports and topics. Its contents match the local records. | PASS | PENDING |
| Research knowledge index | The distributed knowledge inventory matches the empty topic directory set. | PASS | PENDING |
| AGENTS.md | Each of the 18 research actions has one dispatcher row, the original skill owner and a declared agent role. | PASS | PENDING |
| README.md | The four badges, action list, public format and local links passed. | PASS | PENDING |
| Infographics | The embedded research-cycle image resolves under assets/diagrams/. | PASS | PENDING |
