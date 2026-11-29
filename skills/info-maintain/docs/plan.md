# Skill Plan — info-maintain

Project requirements: R2, R3, R8

## Summary

Maintain the project’s master and skills index formats from
current project records and skill evidence.

## Description

`info-maintain` is an internal skill used after project records, managed
skills, or QA evidence change. It maintains the master `INDEX.md` and the local
`skills/INDEX.md` from authoritative records without modifying the evidence
that supplies them. The durable formats are defined in `info_format.md`.

## Script Requirements

- It must derive root navigation and the skills catalog from maintained records.
- Use the configured project name as the title and render only Papers in progress, Knowledge reports and Knowledge topics in order from maintained records. Preserve empty tables and report ambiguous or missing publication data before writing.
- It must render `skills/INDEX.md` as only `# Skills index` and one table with
  Skill, Trigger, Short description, and Requirement alignment columns.
- It must display recorded validation status or PENDING without inventing a pass.
- It must link each listed skill and its validation record using existing paths.

## Delegation to Code

Generate the master index from topic overviews and local publication registers. Generate the skills index from package records. Compare both with their expected contents during validation.

## Code Requirements

- It must generate the master and skills index documents from current maintained records.
- It must render no retired sections or columns.
- It must read each skill's action and current QA status from its package.
- It must prove that missing evidence remains PENDING and no passing status is manufactured.
