# Brisbane Lab student writing curriculum

January to June 2027 lessons for students in the Brisbane Lab (UCLA Urology). Each week is a short lesson at the Tuesday 4:30 PM PT lab meeting, plus a Jupyter notebook you can download and run, or open in Google Colab. The writing work sits alongside Stanford's free [Writing in the Sciences](https://www.coursera.org/learn/sciwrite) course.

The week-by-week plan is a **draft**: [docs/curriculum-schedule-2027.md](docs/curriculum-schedule-2027.md). Dates and lessons marked `[PROPOSED]` or `[CHECK]` are not final. Two notebooks run today: the lesson template, and Week 6 (Table 1 tests). The other week folders are student-guide stubs that will be filled in before those weeks are taught.

## Synthetic data only

**All data in this repository are synthetic. Never add patient data, protected health information (PHI), medical record numbers, names, dates of birth, or any other real patient identifiers.**

Practice files use study IDs such as `S001` and are generated from a fixed random seed. Homework that uses your own project data belongs only in a UCLA-approved tool. Do not upload that data here, do not open it in Google Colab, and do not paste it into an AI chat. Leave `USE_OWN_DATA = False` in any notebook you run on Colab or on a shared computer.

A filled-in learner profile has your name. Keep that copy outside this repository (the blank form is `_shared/templates/learner_profile.md`).

## Weekly flow

1. Come to the lab meeting (about 15 minutes): one idea, one worked example on simulated data.
2. Open that week's notebook. Run the cells from top to bottom. Every lesson uses the same six steps: right tool, look first, run it, teach-back, write it (one Methods sentence and one Results sentence), guardrails.
3. Finish the homework in the notebook: the simulated teaching dataset (the answer is known), your own project data in a UCLA-approved tool only, and a short teach-back paragraph. Many weeks also ask you to audit your table, figure, or sentences against the lab reporting checklist.
4. Use the "Ask your AI" block at the end of the notebook as a tutor. Explain the result in your own words before the AI does.
5. Do the Stanford units listed for that week in the draft schedule.

The longer student overview is [STUDENT_GUIDE.md](STUDENT_GUIDE.md).

## Run a notebook on your computer

You need Python 3.11 or newer.

```bash
git clone https://github.com/waynebrisbane/brisbane-lab-curriculum.git
cd brisbane-lab-curriculum
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

On Windows, activate the environment with `.venv\Scripts\activate` instead of `source .venv/bin/activate`.

In JupyterLab, open one of these and use **Run → Run All Cells**:

- [notebook-template.ipynb](notebook-template.ipynb) — the pattern every lesson follows. It builds a small simulated dataset inside the notebook.
- [skills/w06-table1-tests/w06-table1-tests.ipynb](skills/w06-table1-tests/w06-table1-tests.ipynb) — Week 6. It imports `scripts/table1_tests.py` from the same folder. Open the notebook from this clone so that folder is on disk.

The source notebooks are stored without saved outputs. Your own run will fill the outputs on your machine. Do not commit those outputs, and do not commit any data file other than the simulated `skills/*/examples/sim_*.csv` files that are already here.

## Open in Colab

These links open the notebook from the `main` branch. Colab is for the simulated lesson only.

[![Open the lesson template in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/waynebrisbane/brisbane-lab-curriculum/blob/main/notebook-template.ipynb)
[notebook-template.ipynb](https://colab.research.google.com/github/waynebrisbane/brisbane-lab-curriculum/blob/main/notebook-template.ipynb)

[![Open Week 6 in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/waynebrisbane/brisbane-lab-curriculum/blob/main/skills/w06-table1-tests/w06-table1-tests.ipynb)
[Week 6 · Table 1 tests](https://colab.research.google.com/github/waynebrisbane/brisbane-lab-curriculum/blob/main/skills/w06-table1-tests/w06-table1-tests.ipynb)

Colab already provides NumPy, pandas, SciPy, and Matplotlib. The template runs as it is: run all cells.

Week 6 needs the lab script, which Colab does not download with the notebook. The first code cell detects Colab and clones this public repository (simulated files only), then imports the script. Run the cells from the top. If a package import fails, add a cell with `pip install numpy pandas scipy matplotlib` and run it once.

## What is in this repository

| Path | What it is |
|---|---|
| `notebook-template.ipynb` | Blank lesson in the six-step shape |
| `skills/w06-table1-tests/` | Week 6 sample: notebook, student guide, standard script, simulated cohort, answer key |
| `skills/w01-…` and the other week folders | Student-guide stubs until that week is built |
| `_shared/` | Principles, reporting checklist, per-week reporting boxes, blank learner profile |
| `tools/` | Rebuilds the notebooks and the reporting checklist |
| `docs/curriculum-schedule-2027.md` | Draft 26-week schedule |
| `requirements.txt` | Packages for the notebooks |
| `CONTRIBUTING.md` | Notes for lab statisticians adding a lesson |

## For lab statisticians

New lessons follow the Week 6 folder and stay on synthetic data. See [CONTRIBUTING.md](CONTRIBUTING.md).
