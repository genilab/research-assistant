# Research-assistant requirements for readme-maintain

## Intention and Purpose

- Package name: `readme-maintain`.
- Catalog action: Maintain external GitHub documentation when required.
- Primary agent role: `publication-agent`.
- Discovery description: Create or refresh an accurate root README when an external project or an explicit request requires user-facing documentation.
- Scope and decision conditions: This is an internal skill. Use it when the project definitions declare a release profile or the user directly requests a README. It selects either the
public-release or private-repository template and maintains only the root
document. Its inputs are the declared visibility/profile, approved project
identity, verified implementation evidence, existing README, and available
assets. It produces an accurate README or a clear gap report. Use `Maintain README` to draft or refresh it. Use `Validate README` or
`Verify README` to assess the existing document and report findings.
- Dependencies: None.

## Requirements

- Explain the first research conversation, optional private backup and selective upstream skill refresh under the public template’s onboarding headings.
- List every public research and maintenance prompt once under Available actions, including `Refresh research skills`.
- Generate public copy from project-local definitions, actions and assets.
- Select the README profile in the project definitions and preserve its publication boundaries.
- For a public README, verify the overview diagram, evidence-backed badges in Agent Skills, Python version, skill count and license order, a centered operating cycle, benefit bullets, Getting started, and exact prompts written as sentences under Available actions.
- Use maintained project records, actual assets, and current validation evidence for public claims.
- Retain accurate content and report missing evidence for required claims.
- Include optional examples only when requested and supported by a verified scenario.

## Acceptance evidence

- `SKILL.md` retains supported front matter, one primary role, Scope, Workflow, and Constraints.
- `docs/plan.md` retains its five required plan sections.
- Every skill-specific requirement above remains represented in the current plan.
- Managed dependencies and the skills index entry resolve to active packages.
- QA is regenerated only after the full catalog and executable checks pass.
