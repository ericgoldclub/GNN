# Rules for Claude in this project

<One sentence: what this project does and what it is built on.>

The general working rules live in `~/.claude/CLAUDE.md`. This file adds the
rules of this project and takes precedence where it is more specific.

## Start of a session

@GLOSSARY.md

While `<...>` placeholders remain in this file, `GLOSSARY.md` or
`docs/agents/`, or `ROADMAP.md` is missing: before anything else, list them
and fill them with me, one grilling round at a time.

Read `ROADMAP.md` (long-term features, not tasks) and the issue I name.
Before working in an area, read the ADRs that touch it (`DECISIONS.md` is the
index).
<Further must-reads, e.g. "before touching code taken from X, read docs/research/X-map.md".>

## Hard constraints

<Project guardrails, e.g.:>
- <Read-only folders.>
- <Allowed packages and versions; how to import them.>
- <Where constants live (e.g. parameter files), never in code.>
- `docs/learning/` is my own material: do not read, edit or delete it.
  <Adjust or delete.>

## Runs

<If the project produces runs: run folder layout, provenance, thin scripts.>

## Code style

<Language-specific rules, e.g. naming, imports, docstring format.>

## Checking changes

- Tests: `<test command>`.
- Small end-to-end case:
  `<smoke command> scratch/dev-tests/<ticket>/<date>_smoke`.
- <How outputs are compared to references, if they are.>

## Agent skills

This file, `~/.claude/CLAUDE.md` and `docs/agents/` take precedence over the
skills' own instructions.

- Issue tracker: GitHub Issues in ericgoldclub/GNN via `gh`, with the spec and
  ticket workflow (`docs/agents/issue-tracker.md`).
- Triage labels: the five defaults (`docs/agents/triage-labels.md`).
- Domain docs: single context, `GLOSSARY.md` and `docs/adr/`
  (`docs/agents/domain.md`).
