# Research-assistant Validation

## Pending Actions

- Review the revised layout requirement and its automated evidence.

- Review the writing-standard rollout.

- Validate usefulness with the lead’s own research agenda, corpus and manuscript.
- Review the resulting research workflows and project controls with the lead.

## Latest Automated Validation

2026-11-28. TeamK project layout v1, the writing check and the skill catalog passed. Portable files match Knowledge-worker. All 15 tests passed. The writing check scanned 83 Markdown files with zero warnings and zero baseline errors. All 109 relative Markdown file links checked resolved. The domain checker reconciled all four research indexes, public actions and their skill owners. Three supporting guides now reside in their owning skills’ docs/ folders.

Earlier evidence for other requirements follows.

2026-11-28. TeamK writing v1 and the local catalog passed. The command checked 82 Markdown files with zero phrase warnings or baseline errors. All 12 tests passed in this checkout. Fresh TeamK and Knowledge-worker children each reported one warning on the authored test line. Quoted occurrences produced zero warnings. A second installation preserved the supplement and a single guide link.

Earlier validation evidence follows.

2026-11-28. Structural checks passed. All ten requirements have evidence for the scope
recorded in the register. Behavioral evidence comes from bounded, fictional
research scenarios. Human acceptance is pending.

Run these from the project root to repeat the automated checks.

```sh
python3 skills/skill-maintain/code/validate_skill_catalog.py --project .
python3 -B skills/project-verify/code/validate_project.py
python3 -m unittest discover -s skills/skill-maintain/code/tests -v
python3 -B -m unittest discover -s skills/project-verify/code/tests -v
```

All nine tests passed. The project checker compares public action names,
dispatcher owners, catalog and requirement coverage, local file links and the
four artifact indexes. Additional checks parsed the YAML headers, compared the
configured destination with the local origin and rendered the cycle diagram.

Independent sample tasks exercised the instructions. A scratch portfolio held
one confirmed interest, one idea, one question, one inline document with a
transcription, and one abstract-only reference. Its 13 local links resolved.
Checksums across the scratch files matched before and after repeating the
request and displaying the topic. In a second exercise the lead chose one of
three proposed study designs and received a protocol. Writing, review and
reflection exercises used fictional material. Internal review of a complete
pilot manuscript caught an unsupported causal interpretation. The revision
kept the observed counts and explained the missing denominator. See the requirement rows for
their scope and outstanding evidence.

## Validation Status

| Element | Evidence / attention required | Automated Validation | Human Validation |
| --- | --- | --- | --- |
| Folder structure | TeamK project layout v1 passed for the project controls, domain folders and 21 flat skill packages. | PASS | PENDING |
| Project definitions and requirements | The four-field project header, folder declarations and layout requirement R12 passed the local checks. | PASS | PENDING |
| Requirement alignment | [Requirements register](requirements.md). 12 PASS, 0 FAILED, 0 PENDING, 0 N/A. | PASS | PENDING |
| Skill alignment | [Catalog](../../skills/INDEX.md) — 21 PASS at package scope, 0 FAILED, 0 PENDING, 0 N/A. Each package has an evidence link and a dispatcher owner. | PASS | PENDING |
| Master index (INDEX.md) | Four tables match the empty project portfolio. Populated scratch and regression cases covered record ownership, duplicates and a malformed header. | PASS | PENDING |
| AGENTS.md | The dispatcher routes to cataloged skills. The entry point links the project controls, layout standard and writing guide. | PASS | PENDING |
| README.md | Action names match the dispatcher. The skill count, license, cycle and diagram match project assets. | PASS | PENDING |
| Infographics | Rendered and inspected the [cycle diagram](../diagrams/research-cycle.svg) at 1080 × 396. Seven stages, the feedback arrow and proposed protocols are visible. | PASS | PENDING |
