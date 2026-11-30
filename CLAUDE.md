# Rules for Claude in this project

Homework for the lecture *Generative neural networks for the sciences*
(WS 2026/27), one `Abgabe N/` notebook per sheet, built on PyTorch,
scikit-learn, NumPy, SciPy and Matplotlib.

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
Before working on a sheet, read its `Abgabe N/exNN.pdf`.

## Hard constraints

- `Abgabe 1/`, `Abgabe 2/` and every `exNN.pdf` are read-only. Zip files are
  mine; ignore them.
- One Python environment for the whole project: `.venv` at the repo root,
  pinned in `requirements.txt`. Never create another venv.
- Allowed packages: torch, numpy, scipy, scikit-learn, matplotlib, IPython
  (versions in `requirements.txt`). Plain `import x` / `from x import y`.
  Ask before adding any other package.
- Seeds and hyperparameters live in named constants and config dicts at the
  top of each task's section in the notebook, never inline in training calls.
- Temporary files, test logs and handoffs go into `Abgabe N/scratch/` of the
  current sheet, not into a `scratch/` at the repo root.
- I edit the notebooks in Jupyter myself. While an agent edits a notebook, I
  keep it closed in Jupyter; if the file changed in cells the agent did not
  touch, stop and ask.

## Editing notebooks

A notebook too large for Read (and so for NotebookEdit) is edited like this:
- Before editing: `jupyter nbconvert --clear-output --inplace <notebook>`.
- Each cell's source is written with Write into `Abgabe N/scratch/cells/`,
  then spliced in with
  `.venv/bin/python tools/notebook_cell.py <notebook> <replace|insert-after> <cell-id> <source-file>`
  (`.md` sources become markdown cells).
- At the end of each ticket: `jupyter nbconvert --to notebook --execute --inplace <notebook>`,
  so the committed notebook carries its outputs.

## Runs

- Checkpoints: `Abgabe N/checkpoints/<dataset>_<config-hash>.pt`; figures:
  `Abgabe N/figures/`. Both are committed.
- Training goes through the hash-keyed checkpoint cache: an unchanged config
  loads, a changed config retrains.

## Code style

- PEP 8, no type hints.
- A short docstring only where the name does not say enough.
- Helper functions are defined once per notebook and reused across its tasks.

## Checking changes

- Tests: execute the whole notebook; it passes when every cell runs and all
  its asserts hold. Training is cached, so re-runs are cheap.
  From `Abgabe N/`:
  `../.venv/bin/jupyter nbconvert --to notebook --execute <notebook>.ipynb --ExecutePreprocessor.timeout=-1 --output-dir scratch/dev-tests/<ticket>/<date>_tests 2>&1 | tee scratch/dev-tests/<ticket>/<date>_tests/log.txt`
- Small end-to-end case: the same full execution; the notebook's debug cells
  are its end-to-end case and cannot be run alone from the command line.

## Agent skills

This file, `~/.claude/CLAUDE.md` and `docs/agents/` take precedence over the
skills' own instructions.

- Issue tracker: GitHub Issues in ericgoldclub/GNN via `gh`, with the spec and
  ticket workflow (`docs/agents/issue-tracker.md`).
- Triage labels: the five defaults (`docs/agents/triage-labels.md`).
- Domain docs: single context, `GLOSSARY.md` and `docs/adr/`
  (`docs/agents/domain.md`).
