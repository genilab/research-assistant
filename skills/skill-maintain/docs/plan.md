# Skill Plan — skill-maintain

Project requirements: R2, R8

## Summary

Create or revise a managed skill from its completed local plan.

## Description

`skill-maintain` is an internal workflow that creates or revises a managed Agent
Skill. It begins with the completed target skill plan, creates the target
instruction script and only the supporting artifacts required by that plan,
then validates the result and refreshes the skills info. It may invoke
`code-document`, `skill-validate`, and `info-maintain`.

## Script Requirements

- It must create a named flat skill with name and description front matter, a bounded Catalog action in Scope, and only the
  support folders the operation needs.
- It must create a self-contained `docs/plan.md`, `docs/definitions.md`, `docs/validation.md`, test starter when code is delegated, and an updated skills info.
- It must require a bounded action and workflow before creating a skill.
- It must require the completed target plan before creating or revising the target `SKILL.md`, code, or test units.
- It must create the target `SKILL.md` to cover every target Script Requirement.
- It must create every target `SKILL.md` in the authoritative ideal minimal Codex skill format: valid name and description metadata, one title, focused Scope, Workflow, Constraints, and Dependencies only when another managed skill is invoked.
- It must make each target `SKILL.md` minimally well-described by stating its trigger, bounded responsibility, inputs, expected outcome, clarification conditions, and non-goals within the allowed sections.
- It must assign exactly one primary agent role declared by the owning
  `AGENTS.md` graph, state it in the target Scope, and record any required
  graph handoff without claiming an undeployed external agent.
- It must reject invalid names, groups, existing destinations, unsupported resources, and catchall or incomplete requests.
- It must apply the source-code standard whenever the target skill has code or test units, including the factual `AI instruction:` context block and readable code structure.
- It must preserve the role, activation, and associated workflow skills declared for the target skill.
- It must record actual validation evidence and refresh the skills info without manufacturing a passing status.

## Delegation to Code

Validate package names, headers, supporting controls and catalog entries across the active skill inventory. Report missing tests or invalid code before recording evidence. The agent scaffolds new packages from their plans.

## Code Requirements

- Check every active package and its index entry.
- Detect mismatched names, unsupported front matter, missing evidence and untested code.
- Exercise accepted and rejected package formats using disposable test fixtures.
