# Domain Docs

How the engineering skills should consume this repo's domain documentation when exploring the codebase.

## Before exploring, read these

- **`GLOSSARY.md`** at the repo root.
- **`docs/adr/`**: read ADRs that touch the area you're about to work in. `DECISIONS.md` is their index.
- **`Abgabe N/exNN.pdf`**: the exercise sheet, before working on that sheet.

If `GLOSSARY.md` doesn't exist yet, **proceed silently**. Don't flag its absence; don't suggest creating it upfront. The `/domain-modeling` skill creates it lazily when terms actually get resolved.

## File structure

Single-context repo:

```
/
├── GLOSSARY.md
├── DECISIONS.md        ← index of the ADRs, one line each
├── docs/adr/
│   ├── 0001-<slug>.md
│   └── ...
└── src/
```

## Recording a decision

- One ADR per decision in `docs/adr/NNNN-slug.md`, numbered after the highest existing one, in the format of the `/domain-modeling` skill: a title and one short paragraph (context, decision, reason). Optional `Status:` line when a decision is revisited (`superseded by ADR-NNNN`).
- ADRs are never deleted: an overturned one gets a `Status:` line.
- Add one line to the index in `DECISIONS.md`: number, date, title, link.
- Say in the ADR whether numbers in it are measured, derived or a guess.

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in `GLOSSARY.md`. Don't drift to synonyms the glossary explicitly avoids.

If the concept you need isn't in the glossary yet, that's a signal: either you're inventing language the project doesn't use (reconsider) or there's a real gap (note it for `/domain-modeling`).

## Flag ADR conflicts

If your output contradicts an existing ADR, surface it explicitly rather than silently overriding:

> _Contradicts ADR-0002 (<title>), but worth reopening because…_
