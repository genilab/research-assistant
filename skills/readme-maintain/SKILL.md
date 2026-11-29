---
name: readme-maintain
description: Create or refresh an accurate root README when an external project or an explicit request requires user-facing documentation.
---

# Maintain Readme

## Scope

This is an internal skill. Use it when the project definitions declare a release profile or the user directly requests a README. It selects either the
public-release or private-repository template and maintains only the root
document. Its inputs are the declared visibility/profile, approved project
identity, verified implementation evidence, existing README, and available
assets. It produces an accurate README or a clear gap report. Use `Maintain README` to draft or refresh it. Use `Validate README` or
`Verify README` to assess the existing document and report findings.
Catalog action: Maintain external GitHub documentation when required.
Primary agent role: publication-agent.

## Workflow

1. Read the release profile and repository identity from the [project definitions](../../assets/core/definitions.md). Use the public-release template for a public project.
2. For `public-release`, use the
   [public-release template](docs/public_release_template.md) and
   [public README process](docs/public_readme_process.md); for `private`,
   use the [private-repository template](docs/private_repo_template.md).
3. Use approved identity, verified capabilities, validation evidence, real
   assets, and accurate existing README material. Do not expose private
   operating details or planned capabilities as present facts.
4. For a public README, follow the template’s centered identity, overview diagram, applicable badges, centered operating cycle, benefit bullets, Getting started and Available actions. Use the onboarding sequence in the public template for the first research conversation, optional private backup and skill-only updates. List each Research and Public maintenance prompt from the dispatcher once under Available actions, including `Refresh research skills`. In assessment mode, check the existing README against the same template and report findings without rewriting it.
5. Ask for clarification about any material gap before creating the affected
   section. Do not infer public claims, access rules, or release details.
6. Produce the updated README and a concise gap report for any unanswered
   question or unavailable required asset.

## Constraints

- Do not invent setup steps, capabilities, integrations, support channels, banners, or release claims.
- Preserve accurate existing material and use only real assets. If the infographic is required but unavailable, report the gap rather than adding a broken reference.
- Non-goals include using README as an internal info, exposing private
 information, and changing implementation, plans, or release evidence.
