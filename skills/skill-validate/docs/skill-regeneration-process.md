# Skill Regeneration and QA Process

Use this process one skill at a time after a behavior or scope change.

1. Read the current `SKILL.md`, `docs/plan.md`, and `docs/definitions.md`.
2. Confirm the scope, action, primary agent role, dependencies, constraints,
   and each skill-specific requirement remain correct.
3. Revise the plan first when requirements change, then regenerate the skill
   instructions from that confirmed plan.
4. Run `validate_catalog.py --project <project> --regenerate-all`.
5. Run any package test suite and inspect the regenerated `docs/validation.md`.
6. Record a live operational example separately when the skill is used on a
   topic, paper, or experiment; do not present structural QA as that evidence.

## Active review order

| Order | Skill | Extended requirements |
| --- | --- | --- |
| 01 | `agents-file-manage` | `skills/agents-file-manage/docs/definitions.md` |
| 02 | `behavior-refine` | `skills/behavior-refine/docs/definitions.md` |
| 03 | `code-document` | `skills/code-document/docs/definitions.md` |
| 04 | `document-maintain` | `skills/document-maintain/docs/definitions.md` |
| 05 | `experiment-plan` | `skills/experiment-plan/docs/definitions.md` |
| 06 | `findings-assess` | `skills/findings-assess/docs/definitions.md` |
| 07 | `github-maintain` | `skills/github-maintain/docs/definitions.md` |
| 08 | `info-maintain` | `skills/info-maintain/docs/definitions.md` |
| 09 | `info-present` | `skills/info-present/docs/definitions.md` |
| 10 | `inquiry-develop` | `skills/inquiry-develop/docs/definitions.md` |
| 11 | `literature-curate` | `skills/literature-curate/docs/definitions.md` |
| 12 | `literature-synthesize` | `skills/literature-synthesize/docs/definitions.md` |
| 13 | `manuscript-develop` | `skills/manuscript-develop/docs/definitions.md` |
| 14 | `manuscript-edit` | `skills/manuscript-edit/docs/definitions.md` |
| 15 | `portfolio-initialize` | `skills/portfolio-initialize/docs/definitions.md` |
| 16 | `project-maintain` | `skills/project-maintain/docs/definitions.md` |
| 17 | `readme-maintain` | `skills/readme-maintain/docs/definitions.md` |
| 18 | `research-topic` | `skills/research-topic/docs/definitions.md` |
| 19 | `skill-maintain` | `skills/skill-maintain/docs/definitions.md` |
| 20 | `skill-validate` | `skills/skill-validate/docs/definitions.md` |
| 21 | `topic-maintain` | `skills/topic-maintain/docs/definitions.md` |
