# Skill Plan — skill-validate

Project requirements: R2, R8, R9

## Summary

Validate managed skills and refresh their QA evidence and catalog.

## Description

`skill-validate` is an internal skill used when one managed skill or the full
catalog needs current QA evidence. It selects named targets, runs format,
documentation, and executable-test checks, writes QA only from actual results,
and refreshes the skills catalog.

## Script Requirements

- Check master index freshness against the current publication and topic records.

- Check all project-authored documentation surfaces, including templates and generated records, for copied project identity.

- Run the full project gate for project layout and documentation identity and report the actual component findings independently of package QA.
- Use the repository's catalog validator and check the selected skills' format, plan, QA, source documentation, and test evidence.
- It must validate the required trigger, responsibility, input, outcome, clarification, and non-goal statements for newly managed skills.
- It must write QA results from current checks and report PENDING or FAILED evidence without inventing a pass.
- It must accept `{skill}` or `all` and refresh the skills catalog after validation.
- It must reject a managed skill that does not use the authoritative minimal
  format, including the Catalog action in Scope and exactly one
  primary agent-role declaration in its Scope.

## Delegation to Code

- Delegate target selection, catalog discovery, validation execution, QA writing, and catalog refresh to code.
- Code must resolve one named selector or all skills, invoke the shared validator, write actual QA outcomes, and refresh the skills info.

## Code Requirements

- It must resolve one flat skill selector or discover every registered skill.
- It must invoke the shared validator and report each selected skill's format, documentation, and executable-test results.
- It must detect a missing or duplicate primary agent-role declaration.
- It must refresh `skills/INDEX.md` after every validation run.
- It must prove selector handling and info refresh with executable test units.
