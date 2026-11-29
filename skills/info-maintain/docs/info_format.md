# Project index formats

The root `INDEX.md` takes its title from the project name in [the local definitions](../../../assets/core/definitions.md) and lists Papers in progress (Paper, Topic, Stage), Knowledge reports (Report, Topic) and Knowledge topics (Topic, Scope), in that order. An empty starter has only headers. Each row links directly to the current manuscript, report or topic INFO. The README and dispatcher own the public action list.

## Topic and publication records

Read the topic display name from its INFO title and the confirmed scope from its Scope section. Older topics without a scope display “Scope not recorded.” Add a scope when the researcher supplies one.

Each topic maintains a single table in `publications/INFO.md`.

| Publication | Kind | Stage | Purpose or corpus | Date |
| --- | --- | --- | --- | --- |

Use a relative file link with the actual title. Use kind `paper` for authored manuscripts, `report` for retained analyses, syntheses and experimental reports, and `other` for supporting briefs or critiques. Keep ingested literature in the topic’s papers or references records. A supplied paper enters the working inventory only when the researcher registers it as a manuscript.

Keep one current row per manuscript in its owning topic. When a draft replaces a blueprint or outline, update the current row and mark any separately retained previous file `superseded`. Active paper stages are proposal, outline, draft, in review, reviewed, revision and submitted. Completed, published, withdrawn, archived and superseded papers stay in the local register. Update the row when the title, path or stage changes. A paper under several interests has one owning topic and cross-links elsewhere. Escape literal table bars as `\|` and encode spaces or parentheses in link targets.

For an older populated index, reconcile its entries against the linked publication control blocks, preserve dates and evidence, and normalize the table before refreshing the root. Ask the researcher about unclear ownership or stage. Empty legacy topics can be indexed immediately.

## Other indexes

The `skills/INDEX.md` catalog contains one alphabetical row per package with Skill, Trigger, Short description and Requirement alignment. Take the trigger from the Catalog action line in Scope, the description from front matter and the assessment from the linked package validation record. Link the requirement IDs from the plan to the project register. Missing evidence is PENDING.

The [knowledge index](../../../knowledge/INFO.md) lists topic directories. Each topic keeps its own INFO document and research indexes.
