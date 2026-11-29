---
name: info-maintain
description: Rebuild local project and skills info documents when maintained records or QA evidence change.
---

# Maintain Info

## Scope

Use after a project record, skill package or topic changes. Refresh the master and skills indexes from topic records, publication registers and package evidence. For topic work, maintain the knowledge and topic INFO documents from local records.
Catalog action: Rebuild maintained info documents.
Primary agent role: information-agent.

## Workflow

1. Read the relevant maintained records and confirm each entry has a verified
   source; ask for clarification when ownership or scope is ambiguous.
2. Select the info document to maintain: root, skills, knowledge, or a
   topic-local document. Apply the exact applicable format in
   [info_format.md](docs/info_format.md).
3. For `Refresh master index`, run `python3 -B skills/info-maintain/code/render_master_index.py --write` from the root. Then run it with `--check`. Use the project name from the local definitions for the title. Generate only the three inventory tables in the specified order. Reconcile ambiguous older publication rows before regenerating.
4. Run `python3 -B skills/info-maintain/code/render_skills_info.py --write` to refresh the four-column skills index from the package trigger, description and validation evidence.
5. Check relative links and reconcile topic records with the knowledge index.

## Constraints

- Do not edit a requirement, plan, skill definition, or QA record to make an info document look complete.
- Do not manufacture a passing status; the info document reports recorded evidence only.
- Do not add sections, prose after the skills table, role classifications, or
  retired metadata to the master or skills index.
- Non-goals include creating skills, changing project behavior, and deciding missing source facts.
