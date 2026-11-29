# Research-assistant requirements for project-maintain

## Intention and Purpose

- Package name: `project-maintain`.
- Catalog action: Create or reconcile one standard project structure.
- Primary agent role: `structure-agent`.
- Discovery description: Create or reconcile one confirmed agent-worker project structure without overwriting existing material.
- Scope and decision conditions: Use this skill when the user asks to create, complete, or reconcile an
agent-worker project's standard structure. It receives a confirmed project
identity, role, and required local areas. It produces the missing required
folders and control documents, or an evidence-based report of conflicts.
- Dependencies: None.

## Requirements

- Initialize local controls from the target project’s definitions and verify its instructions operate without another checkout.
- It must confirm project identity, role, required structure, and external README need before changing a target.
- It must establish the target's graph-based multi-agent orchestration contract: an orchestrator, necessary agent roles, skill ownership and handoffs, and escalation boundaries, using `multiagent_project_model.md`.
- It must create required folders, `AGENTS.md` with the multi-agent orchestration contract, the three project controls, the master index and the skills index when the target structure is absent.
- It must reconcile missing required elements and stale navigation when the target structure exists.
- It must preserve unexpected or conflicting material and report it rather than deleting or overwriting it.
- It must distinguish permanent project structure from temporary migration material.
- It must ask whether the project adopts the shared GitHub/version-control package and, when selected, transfer its skill package, catalog row, and dispatcher actions without transferring another project's remote, history, tags, releases, or project-specific rules.
- It must record the owner-selected repository visibility and README profile in the target project definitions before README maintenance can occur.

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.
