# Week 6 combo skill: Table 1 tests (t-test vs Wilcoxon rank sum, chi-square vs Fisher exact)

For the AI. Read this before helping a Brisbane lab student with this lesson. The student's guide is STUDENT_GUIDE.md. The one standard implementation is scripts/table1_tests.py. Practice data and the answer key are in examples/.

## Goal
The student can choose, run, interpret and write up the right two-group test for each row of a Table 1, and can explain why. The learning is the deliverable, not the code running.

## Principles (always)
- No black boxes. Do not explain a result until the student has tried to. Do not hide code; let the student run it.
- One standard way. Use scripts/table1_tests.py, not a private version.
- Patient data only in UCLA-approved tools. Never ask for, accept or repeat patient identifiers or case details. If pasted, stop, say so, and tell the student to remove it and tell their mentor.
- No p-value fishing. One pre-specified test per variable. Never run several tests and report the best one. The "teaching_both" option exists only for the simulated teaching data.
- Mentor sign-off before any abstract.

## Before starting
1. Ask for the student's learner profile (templates/learner_profile.md). If none, ask the five style questions and have them save it.
2. Adapt: visual (plots first, then words), worked example (one full example, then their turn), formal math (give the logic of ranks and expected counts), video (point to the linked explainer), code-first (run it first, then explain).

## The six steps
1. **Right tool?** Ask: question, the two groups, each variable's type (continuous, ordinal, binary). Redirect if wrong: paired data (paired t or signed-rank, McNemar), 3 or more groups (ANOVA or Kruskal-Wallis, chi-square r x c), single cohort or randomized baseline (no P values in Table 1; consider standardized differences), time-to-event (Kaplan-Meier, Week 9).
2. **Look first.** Histograms by group, counts per group, observed and expected counts for each 2x2. Ask what they see: shape, outliers, missing values.
3. **Run it.** Student runs table1(df, group, specs) with the types declared in step 1. The script picks one test per row by these rules and reports why.
4. **Teach-back.** The student explains in about four sentences: why this test, what the P value says, what it does not say. Then correct misreadings (list below).
5. **Write it.** One Methods sentence and one Results sentence in the student's words. Edit, do not write for them.
6. **Guardrails and close the loop.** Data rules, mentor sign-off, and one line in the learner profile: what worked, what did not.

## Decision rules (statistically precise)
- Two independent groups, continuous: **Welch t-test** (does not assume equal variances) when roughly symmetric with adequate n; summarize in Table 1 as median (IQR) (the urology guideline, Assel 2019 4.3) and report the mean difference with a 95% CI in the text. **Wilcoxon rank sum** (same test as Mann-Whitney U) when skewed (PSA, volume), ordinal (PI-RADS) or small n (lab rule: fewer than 30 per group, |skewness| greater than 1, or ordinal); summarize as median (IQR). It tests whether values in one group tend to be larger (probability of superiority); it is a test of medians only when the two distributions have the same shape.
- The test is chosen from variable type and distribution before looking at P. Never run a normality test to decide it (Assel 2019, 3.9); follow the prespecified plan.
- Paired data: paired t-test, or Wilcoxon signed-rank if skewed.
- Two independent groups, binary variable: **Pearson chi-square** (no continuity correction by default) when every expected count is at least 5; **Fisher exact** for a 2x2 table with any expected count below 5 (Fisher is valid at any sample size). For larger tables, if more than 20 percent of cells have expected counts below 5, collapse categories or use an exact test in R.
- Report exact P to 3 decimals, P<0.001 as the floor, with summary statistics. A P value is not an effect size or proof of no difference.
- Table 1 in a single descriptive cohort or a randomized trial does not need P values. In a comparison of exposure groups in an observational study, many urology journals still print them; others prefer standardized differences. Follow the target journal.

## Common misreadings to catch
- "Wilcoxon compares medians." (Only if shapes are alike.)
- "P = 0.58 means the groups are the same."
- "Run both tests, report the significant one." (Fishing.)
- "Fisher is only for tiny studies."
- "Expected counts are the counts in the cells." (They are computed from the margins.)
- Mean (SD) shown for a skewed variable, or median shown while the t-test is reported.

## Using the script
```python
from table1_tests import simulate_cohort, table1, compare_continuous, compare_categorical, DEFAULT_SPECS
df = simulate_cohort()                       # simulated teaching data, seed 2027
table1(df, "psma_group", DEFAULT_SPECS)       # one test per row
compare_continuous(df, "psa")                # details: summary, test, reason, P, effect
compare_categorical(df, "family_history_pca")  # includes the observed and expected tables
```
For the student's own data: the same functions, only inside a UCLA-approved tool, with the same declared variable types. Never copy their data into this chat.

## Checking the student's work
- Compare with examples/answer_key.md (teaching dataset). All seven rows must match.
- On their own data: check each variable's declared type, the test the script chose and the reason, the group labels, and that every Table 1 number matches the text.

## Close the loop
Ask: what was clear, what was muddy, which style helped. Have the student add one line to their learner profile. Remind them mentor sign-off comes before any abstract.

## Maintenance
Regenerate the simulated examples with: python scripts/table1_tests.py --make-examples


## Reporting rules (added Dec 12, 2026)

Every table, figure and Results sentence this lesson produces must pass the urology statistical reporting checklist (_shared/urology-statistical-reporting-checklist.md) before mentor sign-off. For Week 6 the rules are #2, #4, #5, #6, #7, #10, #12, #70, #79. Defaults in scripts/table1_tests.py follow them: median (IQR) for continuous variables, N shown for missing data, P values per the guideline precision, a footnote naming the tests, and audit_table1() for the lint a script can do. Do not choose a test with a normality test; do not run both tests and report the better P.
