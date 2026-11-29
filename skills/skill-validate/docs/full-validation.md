# Full project validation

Run from the project root with Python 3.9 or later and PyYAML installed.

```sh
python3 -B skills/skill-validate/code/validate_project.py
```

The command checks project layout, project configuration, skill packages and catalog, file integrity, public documentation, research topic inventory, writing, source documentation, catalog freshness and package test suites. It discovers every package test suite and checks that tests live in `code/tests/`. Independent checks continue after a failure. The exit status is nonzero if any gate fails. Use this command for project validation, including after a skill refresh and before release.

## Local checks

The [layout checker](../../document-maintain/code/validate_layout.py) checks controls and dispatcher structure. The [package checker](../../skill-maintain/code/validate_skill_catalog.py) verifies the skill index and package format. The [integrity manifest](../code/standards/portable-files.json) pins the project’s seven portable files. Routine validation runs entirely from this checkout. An optional `--baseline PATH` audit verifies a supplied reference copy.

The identity check covers project-authored documentation throughout the checkout, including requirements, validation records, templates and the starter knowledge guide. Both package record writers take the project name from [project definitions](../../../assets/core/definitions.md). Supplied research sources and license notices retain their attribution. A changed public action also requires a matching dispatcher route, README entry and owning skill.

## Recording results

Record the date, revisions, failed components and any unexercised items in [the project dashboard](../../../assets/core/validation.md). Keep independent human decisions in their own column. Verify the public README and infographic visually after an asset or layout change. Regenerate the expected master index from topic overviews and publication registers and check all three tables, the public dispatcher against the advertised actions, and research record links against the topic folders. Record discrepancies even when the software tests pass. Preserve the research catalog and earlier workflow evidence when updating the dashboard.

## Research workflow exercises

These observations come from earlier exercises in disposable research portfolios. The automated suite reports its own results in the [project validation record](../../../assets/core/validation.md).

| Disposable-workspace exercise | Observed outcome |
| --- | --- |
| Paper critique followed by a one-claim revision | The review flagged a learning claim supported only by satisfaction responses. The revision changed the requested claim and preserved the other two sentences. |
| Experiment design with a deferred choice | The design session compared parallel and crossover designs. Deferral left the alternatives open. A results request with no observations identified the missing evidence and produced no empirical draft. |
| Literature intake and synthesis | Two fictional references produced a bounded comparison and a separate synthesis. One source reported improvement in 4 of 10 students without a comparator. The abstract-only source reported preference. The synthesis left the comparative learning effect unresolved. The source archive stayed empty and all 38 links in the exercise knowledge base resolved. |
