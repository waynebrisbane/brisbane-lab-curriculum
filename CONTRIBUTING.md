# Contributing lessons

This note is for lab statisticians and instructors adding or revising a week. Students only need [README.md](README.md).

Wayne Brisbane owns the curriculum. Lessons and dates that are not already his decision stay marked `[PROPOSED]` or `[CHECK]` in [docs/curriculum-schedule-2027.md](docs/curriculum-schedule-2027.md) until he accepts them. That schedule file is still Draft 3.

## Data rule

Teaching data are simulated, generated in code, and seeded so the answer key can be checked. The only data files that belong in git are `skills/<week>/examples/sim_*.csv`.

Never add patient data, PHI, medical record numbers, names tied to a real clinical record, dates of birth, images from a real study, or a filled-in learner profile. `.gitignore` blocks common data files and ignores every CSV except `skills/*/examples/sim_*.csv`. If a file might contain a real patient, leave it out and tell Dr. Brisbane. Do not "de-identify and commit."

Own-project homework stays in a UCLA-approved tool. Notebooks must keep `USE_OWN_DATA = False` in the copy that is committed.

## Add a week

Use `skills/w06-table1-tests/` as the model:

- `SKILL.md` for the tutoring AI (how to choose, check, run, and teach)
- `STUDENT_GUIDE.md` for the student (intuition, decision table, write-up templates, resources)
- `scripts/` with one standard Python implementation
- `examples/` with simulated data and an answer key
- `templates/learner_profile.md` copied from `_shared/templates/learner_profile.md` (still blank)
- `<week>.ipynb` built from `notebook-template.ipynb`

`python tools/build_notebooks.py` rewrites the template and the Week 6 notebook. `python tools/build_checklist.py` rewrites the reporting checklist and the per-week rule boxes from `tools/reporting_rules.py`. Run both from the repository root. New rules are appended at the end of `reporting_rules.py` so existing rule numbers stay put.

Put an Open in Colab badge on any new runnable notebook, using this repository on `main`:

`https://colab.research.google.com/github/waynebrisbane/brisbane-lab-curriculum/blob/main/<path-to-notebook>`

If the notebook imports a script, follow the Week 6 first cell: on Colab, clone this repository, then import. The clone is the public simulated library only.

## Notebooks stay clean

Commit the source notebook with outputs stripped (`outputs` empty and `execution_count` null). `executed/` is gitignored on purpose, including `*.executed.ipynb`. Students and reviewers should see the code, not a saved run.

Before you open a pull request, run the notebook from a clean environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute path/to/lesson.ipynb --output-dir /tmp/curriculum-executed --output lesson.executed.ipynb
```

The command must finish with no cell errors. For Week 6, the teaching check prints `All rows match the known answer.` Write the executed file outside the repository, or let git ignore it. Do not commit it.

## What is already built

December 12, 2026 draft: notebook template, Week 6 sample (median and IQR, N for missing values, guideline P values, footnote, table audit), the 87-rule urology reporting checklist, per-week reporting boxes, and student-guide stubs for the other scheduled weeks. Package versions from that test run are commented in `requirements.txt`.
