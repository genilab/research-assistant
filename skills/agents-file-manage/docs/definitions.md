# Research-assistant requirements for agents-file-manage

## Intention and Purpose

- Package name: `agents-file-manage`.
- Catalog action: Create or maintain one standard `AGENTS.md`.
- Primary agent role: `structure-agent`.
- Discovery description: Create or maintain one project AGENTS.md from confirmed operating decisions.
- Scope and decision conditions: Use this skill when a project needs its initial `AGENTS.md` or when confirmed
changes affect its identity, navigation, permanent structure, operating rules,
shared resources, or boundaries. It produces a new or minimally revised
operating contract for one project.
- Dependencies: None.

## Requirements

- Write the operating contract in the project’s own vocabulary with local controls, an operating cycle, a single dispatcher and a final Agent roles table.
- It must confirm project identity, role, resource locations, and boundaries before creating or revising `AGENTS.md`.
- It must establish or preserve the graph-based multi-agent contract: a bounded orchestrator, agent-role graph, skill ownership and handoffs, and escalation rules, following `multiagent_project_model.md`.
- It must create a complete operating contract when the file is absent.
- It must preserve existing guidance and make only confirmed changes when the file is present.
- It must identify stale links, conflicting guidance, and decisions requiring escalation.
- It must distinguish operating guidance from durable knowledge and INFO navigation.
- It must not represent a capability role as a persistent external agent without an explicit deployment decision.

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.
