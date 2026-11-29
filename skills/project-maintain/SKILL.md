---
name: project-maintain
description: Create or reconcile one confirmed agent-worker project structure without overwriting existing material.
---

# Manage Project Structure

## Scope

Use this skill when the user asks to create, complete, or reconcile an
agent-worker project's standard structure. It receives a confirmed project
identity, role, and required local areas. It produces the missing required
folders and control documents, or an evidence-based report of conflicts.
Catalog action: Create or reconcile one standard project structure.
Primary agent role: structure-agent.

## Workflow

1. Read `docs/plan.md`, the target `AGENTS.md` if it exists, the transferable
   [graph-based multi-agent project model](docs/multiagent_project_model.md),
   and relevant INFO documents. Confirm project identity, role, expected
   permanent structure, its orchestrator and required agent-role graph,
   repository visibility, README profile (`public-release`, `private`, or
   none), and whether the project owner selects the shared GitHub/version-control package.
2. Inspect the target filesystem. If the expected structure is absent, create
   the required folders, `AGENTS.md` including the multi-agent orchestration
   contract, master and skills indexes, and the project definitions, requirements and validation record under `assets/core/`. Use the target identity in operational instructions and templates.
   Create `README.md` only when external documentation is explicitly required.
3. If the structure already exists, add only missing required elements and
   reconcile stale navigation. Preserve extra or conflicting material and
   report it for a user decision.
4. Do not create topic content, product code, or local skills outside the
   confirmed scope. When GitHub versioning is selected, transfer the complete
   `github-maintain` package and its version-control reference, add its Skills
   Info entry, and add the portable GitHub action block to the maintenance dispatcher in `AGENTS.md`. Record the selected repository visibility and README profile in
   the project definitions. Report the resulting structure, changes made, and open decisions.

For derived projects, include the document-maintain and skill-validate packages and run `python3 -B skills/document-maintain/code/inherit_writing.py TARGET` from the source project. Run the target’s full automated project validator after installation. Keep custom research conventions in the project supplement.

## Constraints

- Do not overwrite, delete, or reclassify existing material without explicit
  authorization.
- Do not infer a project role or treat README as internal navigation.
- Do not invent persistent external agents. Record agent roles as capability
  nodes and require user confirmation before an external agent is deployed or
  given a new authority.
- Keep migration material only under the target project's `temp/` directory.
- Escalate an ambiguous project identity, ownership conflict, or incompatible
  existing structure.
