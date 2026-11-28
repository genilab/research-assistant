# topic-create Definitions

## Purpose

Create one main research-interest topic and portfolio entry while preserving existing research records.

## Operation

One complete empty node and an entry in the Research portfolio table; does not learn sources. This package owns the shared topic schema used by topic creation, learning and display. Resolve roots through the owning project configuration.
The package is instruction-only; no Python runtime is required.

## Requirements

- **Format:** Use name/description frontmatter, one H1 and a bounded workflow; keep definitions to Purpose, Operation and Requirements.
- **Guidelines:** Resolve configured roots, preserve source/host content and require a decision for ambiguous changes.
- **Structure:** Keep SKILL.md, docs/definitions.md and docs/validation.md; maintain one selection entry.
- **Operation:** Reject collisions, path escapes and missing scope before writes.
- **Operation:** Create the topic `info.md` and empty `source/` subfolder, add the topic to the Research portfolio table and check consistency while preserving other research tables and content.
