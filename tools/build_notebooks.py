"""Builds the lab's standard notebook template and the Week 6 sample lesson notebook.

Run from the repository root:  python tools/build_notebooks.py
The notebooks are written UNEXECUTED (clean, for students). Execute copies with:
  jupyter nbconvert --to notebook --execute <file> --output-dir executed
"""
from pathlib import Path
import sys
import nbformat as nbf
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_checklist import box_md, audit_md, rules_for_week  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def md(text):
    return nbf.v4.new_markdown_cell(text.strip("\n"))


def code(text):
    return nbf.v4.new_code_cell(text.strip("\n"))


def save(cells, path):
    nb = nbf.v4.new_notebook()
    nb.cells = cells
    nb.metadata = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python"},
    }
    nbf.validate(nb)
    path.parent.mkdir(parents=True, exist_ok=True)
    nbf.write(nb, str(path))
    print("wrote", path)


DATA_BANNER = """> **DATA RULE.** This notebook runs on **simulated data** (no patient information). Part 2 of the homework
> (your own project data) may only be run inside a **UCLA-approved tool**. Colab, Binder and public AI chat tools are for
> simulated data only. Never paste patient data into an AI chat.
"""

SIX_STEPS = """**The six steps (every lesson):** 1 Right tool? · 2 Look first · 3 Run it · 4 Teach-back · 5 Write it · 6 Guardrails and close the loop
"""

ASK_AI = """## Ask your AI (copy, fill the brackets, paste into your approved AI tool)

Paste **simulated or de-identified summaries only**, never patient data.

```text
I am a student in the Brisbane lab doing Week [N]: [lesson title].
My learner profile (paste yours): [visual / worked example / formal math / video / code-first, plus my background].
Follow the lab skill for this week (SKILL.md) in this order:
1. Ask me my question, outcome and variable types, and tell me whether this method is the right tool. Redirect me if not.
2. Tell me what to plot or check before any test.
3. Let me run the standard lab script myself and show me the output; do not run it for me and hide the code.
4. Do NOT explain the result until I explain it to you first. Then correct any misreading.
5. Ask me to write one Methods sentence and one Results sentence, and edit them with me.
6. Remind me of the data rules, that a mentor must sign off before any abstract, and ask what worked for me today.
Explain in my learner-profile style. Keep each answer short.
```
"""

# ----------------------------------------------------------------------------------
# TEMPLATE
# ----------------------------------------------------------------------------------
template = [
    md(
        """
# <<Week N · Lesson title>>

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/waynebrisbane/brisbane-lab-curriculum/blob/main/notebook-template.ipynb)

| | |
|---|---|
| Block | <<Block name>> |
| One idea | <<One sentence the student must leave with>> |
| Lab skill folder | `skills/<<wNN-slug>>/` (SKILL.md for your AI, STUDENT_GUIDE.md for you) |
| Time | 15-minute lesson (5 concept, 7 worked example, 3 assignment); homework 30 to 45 minutes |
| Stanford course pairing | <<units>> |

"""
        + DATA_BANNER
        + "\n"
        + SIX_STEPS
        + "\n**First time?** Fill out the learner profile once (`templates/learner_profile.md`). Your AI adapts the lesson to it."
    ),
    code(
        '''
# Setup: runs on any lab laptop. Simulated data only in this notebook.
import sys, pathlib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Add this week's standard lab script to the path (it lives in scripts/ next to this notebook)
for cand in (pathlib.Path("scripts"), pathlib.Path("../scripts")):
    if cand.exists():
        sys.path.insert(0, str(cand.resolve()))
SEED = 2027
rng = np.random.default_rng(SEED)
print("Python", sys.version.split()[0], "| numpy", np.__version__, "| pandas", pd.__version__)
'''
    ),
    md(
        """
## Step 1 · Is this the right tool?

**Concept (5 minutes).** <<Three to five sentences. One idea. Plain words first, then the proper term.>>

**Decision table**

| If your question and variable are... | Use | Report | Watch out for |
|---|---|---|---|
| <<case A>> | <<method A>> | <<summary and effect>> | <<pitfall>> |
| <<case B>> | <<method B>> | <<summary and effect>> | <<pitfall>> |

**Your turn (write before you run anything):**

- My question: <<...>>
- Outcome and its type (continuous, ordinal, binary, time-to-event): <<...>>
- Groups or exposure: <<...>>
- Why this method fits (one sentence): <<...>>
"""
    ),
    md("## Step 2 · Look first\n\nPlots and checks before any test."),
    code(
        '''
# Simulated teaching data (known answer). Replace this block with the week's simulate_*() from scripts/.
n = 200
group = rng.choice(["A", "B"], size=n)
value = rng.normal(np.where(group == "A", 10.0, 11.0), 2.0)
df = pd.DataFrame({"study_id": [f"S{i:03d}" for i in range(n)], "group": group, "value": value})
print(df.groupby("group")["value"].describe().round(2))
fig, ax = plt.subplots(figsize=(5, 3))
for g, sub in df.groupby("group"):
    ax.hist(sub["value"], alpha=0.6, label=g, bins=15)
ax.set_xlabel("value"); ax.set_ylabel("count"); ax.legend(); ax.set_title("Look first")
plt.show()
'''
    ),
    md("**What do you see?** (shape, outliers, missing values, group sizes). Write two sentences: <<...>>"),
    md("## Step 3 · Run it\n\nUse the lab's **standard script**, not a private version, so everyone's output looks the same."),
    md("<<PASTE the 'Reporting rules this week' box for this week here (python tools/build_checklist.py writes _shared/reporting-boxes/wNN.md). Every table, figure and Results sentence must pass the lab's urology statistical reporting checklist before mentor sign-off.>>"),
    code(
        '''
# Replace with: from <week_script> import ...; result = run(...)
from scipy import stats
a, b = df.loc[df.group == "A", "value"], df.loc[df.group == "B", "value"]
res = stats.ttest_ind(a, b, equal_var=False)
print(f"mean A = {a.mean():.2f}, mean B = {b.mean():.2f}, Welch P = {res.pvalue:.3f}")
'''
    ),
    code(
        '''
# Known answer for the teaching dataset (self-check). Replace with this week's planted truth.
assert abs(b.mean() - a.mean()) > 0, "template check"
print("Check passed: your output matches the planted truth for this teaching dataset.")
'''
    ),
    md(
        """
## Step 4 · Teach-back

Explain the result to a co-author in **four sentences** without looking at the output: what question, which method and why, what the result says, and one thing it does **not** say. Your AI will not explain the result until you have.

**Common misreadings to avoid:** <<list 2 to 3>>

**Your teach-back:** <<type here>>
"""
    ),
    md(
        """
## Step 5 · Write it

**Methods sentence (template):** <<"We compared X between Y using Z because ...; analyses were performed in Python (version, packages).">>

**Results sentence (template):** <<"X was A in group 1 vs B in group 2 (test, P value or estimate with 95% CI).">>

Write your own below. Do not paste the AI's version.

- My Methods sentence: <<...>>
- My Results sentence: <<...>>
"""
    ),
    md(
        """
### Self-check (answer in your head, then check the answer key in `examples/answer_key.md`)

1. <<question about the right tool>>
2. <<question about reading the output>>
3. <<question about reporting>>
4. <<what would make you change method?>>
"""
    ),
    md(
        """
## Step 6 · Guardrails and close the loop

- [ ] No patient data in this notebook, in screenshots, or in any AI chat.
- [ ] Own-project data was used only in a UCLA-approved tool.
- [ ] I chose the method **before** I saw the P value. I did not run several tests and report the best one.
- [ ] My mentor signs off before any of this goes into an abstract.
- [ ] I added a line to my learner profile: what worked today, what did not.
"""
    ),
    md(
        """
## Homework (three parts, all in this notebook)

**Part 1. Teaching dataset (known answer).** Re-run with a new seed. Predict first, then check.
"""
    ),
    code(
        '''
# Part 1: predict, then check. Edit the prediction line, then run.
prediction = None  # e.g. "A is higher than B"
rng2 = np.random.default_rng(2028)
g2 = rng2.choice(["A", "B"], size=200)
v2 = rng2.normal(np.where(g2 == "A", 10.0, 11.0), 2.0)
print("Prediction not filled in yet. Write it first." if prediction is None else f"Your prediction: {prediction}")
print(f"Result: mean A = {v2[g2=='A'].mean():.2f}, mean B = {v2[g2=='B'].mean():.2f}")
'''
    ),
    md(
        """
**Part 2. Your own project data.** Only in a UCLA-approved tool. Set the environment name below to confirm. Leave `USE_OWN_DATA = False` on any shared or public machine, in Colab, or in Binder.
"""
    ),
    code(
        '''
USE_OWN_DATA = False            # set True ONLY inside a UCLA-approved tool
APPROVED_ENVIRONMENT = ""       # e.g. "UCLA <name of approved tool>"; required when USE_OWN_DATA is True
OWN_DATA_PATH = ""              # path inside the approved tool; never commit this file

if USE_OWN_DATA:
    if not APPROVED_ENVIRONMENT:
        raise RuntimeError("Name your UCLA-approved environment before loading project data.")
    own = pd.read_csv(OWN_DATA_PATH)
    print(own.shape)
else:
    print("Part 2 skipped (USE_OWN_DATA is False). Run it in your approved environment.")
'''
    ),
    md("**Part 3. Teach-back paragraph.** Explain the method and your own-project result as you would to a co-author (5 to 8 sentences): <<type here>>"),
    md("**Part 4. Audit against the checklist.** <<PASTE the week's self-check homework line from _shared/reporting-boxes/wNN.md>> Fill the table: one row per rule, PASS, FIXED (what you changed) or N/A (why).\n\n| Rule # | PASS / FIXED / N/A | What I changed or why N/A |\n|---|---|---|\n| | | |"),
    md(ASK_AI),
    md("---\n*Template version 1.1, December 2026.*"),
]
save(template, ROOT / "notebook-template.ipynb")

# ----------------------------------------------------------------------------------
# WEEK 6 SAMPLE LESSON
# ----------------------------------------------------------------------------------
W6 = ROOT / "skills" / "w06-table1-tests"
week6 = [
    md(
        """
# Week 6 · Table 1 tests: match the test to the variable

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/waynebrisbane/brisbane-lab-curriculum/blob/main/skills/w06-table1-tests/w06-table1-tests.ipynb)

| | |
|---|---|
| Block | 2 · Table 1 and 2 |
| One idea | The summary statistic and the test must match the variable type and its shape, and you decide before you look at the P value. |
| Lab skill folder | `skills/w06-table1-tests/` (SKILL.md for your AI, STUDENT_GUIDE.md for you) |
| Time | 15-minute lesson (5 concept, 7 worked example, 3 assignment); homework 45 to 60 minutes |
| Stanford course pairing | Module 3: 3.5 to 3.7 (paragraph editing) |

"""
        + DATA_BANNER
        + "\n"
        + SIX_STEPS
        + "\n**First time?** Fill out the learner profile once (`templates/learner_profile.md`). Your AI adapts the lesson to it."
        + "\n\n**Running in Colab?** The first code cell clones this public repository (simulated files only) so `scripts/` can be imported. Do not upload your own project data. On Binder, clone the repository first so `scripts/` is present."
    ),
    code(
        '''
import os, subprocess, sys, pathlib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

def _ensure_lesson_scripts():
    """On a laptop, scripts/ sits next to this notebook.
    Colab opens the notebook alone, so clone the public repo (simulated files only).
    """
    if (pathlib.Path("scripts") / "table1_tests.py").exists():
        return
    try:
        import google.colab  # noqa: F401
    except ImportError:
        return
    root = pathlib.Path("/content/brisbane-lab-curriculum")
    lesson = root / "skills" / "w06-table1-tests"
    if not (lesson / "scripts" / "table1_tests.py").exists():
        subprocess.check_call([
            "git", "clone", "--depth", "1",
            "https://github.com/waynebrisbane/brisbane-lab-curriculum.git",
            str(root),
        ])
    os.chdir(lesson)

_ensure_lesson_scripts()

for cand in (pathlib.Path("scripts"), pathlib.Path("../scripts")):
    if cand.exists():
        sys.path.insert(0, str(cand.resolve()))
from table1_tests import (
    simulate_cohort, table1, compare_continuous, compare_categorical,
    expected_counts, DEFAULT_SPECS, GROUP_COL, format_p, footnote, audit_table1,
)
print("Python", sys.version.split()[0], "| numpy", np.__version__, "| pandas", pd.__version__, "| scipy", __import__("scipy").__version__)
'''
    ),
    md(
        """
## Step 1 · Is this the right tool?

**Concept (5 minutes).** Table 1 describes who is in the study and whether the groups look alike. For each row you need (1) a summary that fits the variable and (2) a test that matches that summary. The match follows the variable, not the P value you hope for.

**Continuous or ordinal variable, two independent groups**

| Variable looks like... | Test | Summarize in Table 1 | Watch out for |
|---|---|---|---|
| Roughly symmetric, adequate n (age, volume) | Welch t-test (compares means) | median (IQR), as for every continuous variable | extreme outliers pull the mean; put the mean difference with its 95% CI in the text, not in Table 1 |
| Skewed (PSA), ordinal (PI-RADS), or small n | Wilcoxon rank sum (= Mann-Whitney U) | median (IQR) | it asks whether one group tends to have larger values; it equals a test of medians only if both shapes are alike |

*Why median (IQR) even for symmetric variables?* The urology journals' statistical guidelines prefer the median and quartiles to the mean and SD for descriptive statistics (Assel 2019, 4.3; Vickers 2020, table 10). The test choice does not depend on how you summarize. **Never use a normality test (Shapiro-Wilk) to pick the test**: decide from the variable type and your Step 2 plots, before any P value (Assel 2019, 3.9).

**Categorical variable (yes/no), two independent groups**

| Expected cell counts | Test | Report |
|---|---|---|
| All 2x2 cells expected 5 or more | Pearson chi-square | n (%), P |
| Any expected count below 5 | Fisher exact | n (%), P |

*Expected count = (row total x column total) / grand total. It is computed from the table, not read off the data cells.*

**Not the right tool?** Paired data (same patient twice) need paired tests. Three or more groups need ANOVA or Kruskal-Wallis. A single cohort with no comparison needs no P values at all.

**Your turn, before you run anything:** write the question ("Do PSMA PET positive and negative men differ at baseline?"), the two groups, and the type of each variable: age, PSA, prostate volume, PI-RADS, Grade Group 2 or higher, prior negative biopsy, family history.
"""
    ),
    code(
        '''
# Declare each variable's type BEFORE you look at any P value. This list drives the table.
specs = DEFAULT_SPECS
for var, kind, label in specs:
    print(f"{label:<40} {kind}")
'''
    ),
    md("## Step 2 · Look first\n\nPlots and a table of counts before any test."),
    code(
        '''
df = simulate_cohort()                 # simulated, seeded, no patient data
print(df.shape); display(df.head(3))
print(df[GROUP_COL].value_counts())

fig, axes = plt.subplots(1, 2, figsize=(9, 3))
for ax, var in zip(axes, ["age", "psa"]):
    for g, sub in df.groupby(GROUP_COL):
        ax.hist(sub[var], alpha=0.6, bins=20, label=g)
    ax.set_xlabel(var); ax.set_ylabel("count")
axes[0].legend(fontsize=7)
plt.tight_layout(); plt.show()
'''
    ),
    code(
        '''
# Look at a yes/no variable the same way: counts first, then EXPECTED counts.
tab = pd.crosstab(df[GROUP_COL], df["family_history_pca"])
print("Observed counts"); display(tab)
print("Expected counts if there were no difference"); display(expected_counts(tab).round(1))
'''
    ),
    md("**What do you see?** Is PSA symmetric? Is age? What is the smallest expected count in the family-history table, and is it below 5? Write two sentences."),
    md("## Step 3 · Run it\n\nOne pre-specified test per row, chosen by the lab's standard rules (ordinal, small n or clearly skewed means Wilcoxon; otherwise Welch t-test; 2x2 with an expected count below 5 means Fisher)."),
    code(
        '''
t1 = table1(df, GROUP_COL, specs)
display(t1)
print()
print("Table footnote:", footnote(t1))
'''
    ),
    md(box_md(6) + "\n\n" + "**What the box means in this table.** The footnote says which statistic and which test each row used (#5); rows with missing data show N (#4); percentages have two significant figures and P values print as <0.001, 0.004, 0.045, 0.13, 0.3, 1 (#12, #70); the table has no total column or duplicate rows (#3). Whether a Table 1 should have a P column at all is a decision, not a default (#6): a randomized trial's baseline table needs none, and a table that compares groups known to differ (surgery vs surveillance) adds nothing. This lesson shows the tests because you will meet them in every observational comparison."),
    code(
        """
# Audit what a script can check automatically. The rest of the checklist you read yourself.
display(audit_table1(t1))
"""
    ),
    code(
        '''
# TEACHING PANEL (simulated data only). Compare what the other test would have said.
# In real work you NEVER run both and report the smaller P: that is P-value fishing.
for var in ["age", "psa"]:
    r = compare_continuous(df, var, teaching_both=True)
    print(f"{var:<5} chosen: {r['test']:<18} ({r['why']}) | Welch P={format_p(r['p_welch'])}  Wilcoxon P={format_p(r['p_wilcoxon'])}")
for var in ["gg2plus", "family_history_pca"]:
    r = compare_categorical(df, var, teaching_both=True)
    print(f"{var:<20} chosen: {r['test']:<18} ({r['why']}) | chi-square P={format_p(r['p_chisq'])}  Fisher P={format_p(r['p_fisher'])}")
'''
    ),
    code(
        '''
# Self-check against the known answer for this teaching dataset (seed 2027).
tests = dict(zip([s[0] for s in specs], t1["Test"]))
expected = {"age": "Welch t-test", "psa": "Wilcoxon rank sum", "prostate_volume_ml": "Welch t-test",
            "pirads": "Wilcoxon rank sum", "gg2plus": "Pearson chi-square",
            "prior_negative_biopsy": "Pearson chi-square", "family_history_pca": "Fisher exact"}
for var, want in expected.items():
    print(("OK   " if tests[var] == want else "DIFF ") + f"{var:<24} {tests[var]}")
assert tests == expected, "Your table does not match the known answer. Re-check the variable types."
print("All rows match the known answer.")
'''
    ),
    md(
        """
## Step 4 · Teach-back

Without looking at the output, explain to a co-author in **four sentences**: (1) why PSA gets a median and the Wilcoxon rank sum, (2) why family history gets Fisher exact, (3) what the P value in the PSA row says, and (4) one thing it does **not** say. Your AI will not explain it until you have.

**Common misreadings to avoid**
- "The Wilcoxon test compares medians." (Only if the two distributions have the same shape.)
- "P = 0.6 for age means the groups are the same." (It means no evidence of a difference here; do not write 'no difference'. Look at the medians and an effect estimate with its CI.)
- "I ran both tests and reported the one that was significant." (P-value fishing.)
- "Fisher exact is only for tiny studies." (It is valid at any size; it is *needed* when expected counts are small.)

**Your teach-back:** write it here.
"""
    ),
    md(
        """
## Step 5 · Write it

One Methods sentence and one Results sentence. The lines below are an **example drafted from the output**; write your own in your words.
"""
    ),
    code(
        '''
def p_phrase(p_text):
    return "P" + p_text if p_text.startswith("<") else "P = " + p_text

psa = compare_continuous(df, "psa")
print("EXAMPLE Methods:")
print("  Continuous and ordinal variables were compared between PSMA PET groups with the Welch t-test when approximately "
      "symmetric and otherwise the Wilcoxon rank sum test; binary variables were compared with the chi-square test, or "
      "Fisher exact test when any expected count was below 5. Tests were specified before analysis, were two-sided and were not "
      "adjusted for multiple testing. Continuous variables are summarized as median (interquartile range). Analyses used Python "
      f"(scipy {__import__('scipy').__version__}).")
print("EXAMPLE Results:")
def med_iqr(txt):
    m, q = txt.split(" (", 1)
    return f"{m} ng/mL (IQR {q.rstrip(')')})"
print(f"  Median PSA was {med_iqr(psa['summary'][0])} in PSMA PET positive men and "
      f"{med_iqr(psa['summary'][1])} in PSMA PET negative men (Wilcoxon rank sum, {p_phrase(psa['p_text'])}).")
'''
    ),
    md(
        """
### Self-check (answers in `examples/answer_key.md`)

1. Why is PSA tested with the Wilcoxon rank sum, and why does the table show a median (IQR) for age as well?
2. A 2x2 table has an expected count of 3. Which test, and why?
3. Does Wilcoxon rank sum always test the median? When is that true?
4. Why is "run both tests and report the smaller P" wrong?
5. The age row has P = 0.6. What can you say, and what can you not say? How would you write P = 0.0449 or P = 0.0004?
"""
    ),
    md(
        """
## Step 6 · Guardrails and close the loop

- [ ] No patient data in this notebook, in screenshots, or in any AI chat.
- [ ] Own-project data was used only in a UCLA-approved tool (Part 2).
- [ ] I chose each test **before** I saw the P value. I did not run several tests and report the best one.
- [ ] My table passes the urology statistical reporting checklist (Part 4 below); my mentor sees the filled audit.
- [ ] My mentor signs off before any of this goes into an abstract.
- [ ] I added one line to my learner profile: what worked today, what did not.

---
## Homework (three parts plus a checklist audit, all in this notebook)

**Part 1. Teaching dataset (known answer).** A new simulated cohort (seed 2028) is below. Predict which test each row will use, **then** run it.
"""
    ),
    code(
        '''
# Part 1: fill in your predictions (test names exactly as in the table), then run this cell.
predictions = {          # leave None until you have decided
    "age": None, "psa": None, "prostate_volume_ml": None, "pirads": None,
    "gg2plus": None, "prior_negative_biopsy": None, "family_history_pca": None,
}
df2 = simulate_cohort(seed=2028)
t2 = table1(df2, GROUP_COL, specs)
display(t2)
if any(v is None for v in predictions.values()):
    print("Fill in every prediction first, then re-run to compare.")
else:
    actual = dict(zip([s[0] for s in specs], t2["Test"]))
    for var, guess in predictions.items():
        print(("OK   " if guess == actual[var] else "DIFF ") + f"{var:<24} you said {guess!r}; the rule chose {actual[var]!r}")
'''
    ),
    md("**Part 2. Your own project data.** Only inside a UCLA-approved tool. Leave `USE_OWN_DATA = False` on any shared or public machine, in Colab, or in Binder."),
    code(
        '''
USE_OWN_DATA = False            # set True ONLY inside a UCLA-approved tool
APPROVED_ENVIRONMENT = ""       # name your approved environment; required when USE_OWN_DATA is True
OWN_DATA_PATH = ""              # path inside the approved tool; never commit this file
OWN_GROUP_COLUMN = ""           # your two-group column
OWN_SPECS = []                  # e.g. [("age", "continuous", "Age, years"), ("psa", "continuous", "PSA, ng/mL")]

if USE_OWN_DATA:
    if not APPROVED_ENVIRONMENT:
        raise RuntimeError("Name your UCLA-approved environment before loading project data.")
    own = pd.read_csv(OWN_DATA_PATH)
    display(table1(own, OWN_GROUP_COLUMN, OWN_SPECS))
else:
    print("Part 2 skipped (USE_OWN_DATA is False). Run it in your approved environment.")
'''
    ),
    md("**Part 3. Teach-back paragraph.** In 5 to 8 sentences, explain to a co-author how you chose each test for your own Table 1 and what the main comparison shows: write it here."),
    md(audit_md(6)),
    code(
        "# Part 4: write PASS, FIXED or N/A for every rule number, with a few words of reason.\n"
        "# Rule text: _shared/urology-statistical-reporting-checklist.md\n"
        "audit = {" + ", ".join(f"{n}: None" for n in rules_for_week(6)) + "}\n"
        "missing = [k for k, v in audit.items() if v is None]\n"
        "print('Still to audit:', missing if missing else 'none, all rules audited')"
    ),
    md(ASK_AI),
    md("---\n*Week 6 lesson notebook, version 1.1, December 2026.*"),
]
save(week6, W6 / "w06-table1-tests.ipynb")
