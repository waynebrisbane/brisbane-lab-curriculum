# Week 6 student guide: Table 1 tests

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/waynebrisbane/brisbane-lab-curriculum/blob/main/skills/w06-table1-tests/w06-table1-tests.ipynb)

**One idea:** pick the summary and the test that match the variable, and decide before you look at the P value.

**Time:** 15 minutes in the lab meeting (5 concept, 7 worked example, 3 assignment), then 30 to 45 minutes of homework in the notebook (`w06-table1-tests.ipynb`).

## Start here
1. Fill out your learner profile once (`templates/learner_profile.md`). Your AI adapts to it.
2. Open the notebook, run the cells top to bottom, and do the homework (3 parts).
3. Use your AI to teach, not to do it for you: use the "Ask your AI" block at the end of the notebook.

## Intuition
- A **t-test** asks whether the group *averages* differ. Averages mislead when a few huge values drag them (PSA).
- A **Wilcoxon rank sum** test ranks everyone together and asks whether one group's values tend to rank higher. Outliers cannot drag it. That is why it suits skewed or ordinal data (PSA, PI-RADS).
- A **chi-square** test compares the counts you saw with the counts you would expect if the groups were the same. It works when expected counts are not tiny.
- **Fisher exact** computes the probability exactly. You need it when any expected count is below 5.

## Decision table
| Variable | Summarize in Table 1 | Test |
|---|---|---|
| Roughly symmetric (age, volume) | median (IQR) | Welch t-test |
| Skewed, ordinal or small n (PSA, PI-RADS) | median (IQR) | Wilcoxon rank sum |
| Yes/no, expected counts all 5 or more | n (%) | Pearson chi-square |
| Yes/no, any expected count below 5 | n (%) | Fisher exact |

Not these? Paired data, 3 or more groups, or time-to-event need different tests (see your mentor or ask your AI which skill covers it).

## Formal math, if you want it
- Expected count in a cell = (row total x column total) / grand total. Chi-square = sum over cells of (observed - expected)^2 / expected.
- Wilcoxon rank sum: rank all values together; the statistic is based on the sum of ranks in one group. The probability of superiority is U / (n1 x n2).
- Welch t-test: t = (mean1 - mean2) / sqrt(s1^2/n1 + s2^2/n2), with Welch-Satterthwaite degrees of freedom.

## Write-up templates
- **Methods:** "Continuous and ordinal variables were compared between [groups] with the Welch t-test when approximately symmetric and otherwise the Wilcoxon rank sum test; binary variables were compared with the chi-square test, or Fisher exact test when any expected count was below 5. Each test was specified before analysis. Analyses used Python [version] (scipy [version])."
- **Results:** "Median [variable] was [A] in [group 1] and [B] in [group 2] (Wilcoxon rank sum, P = [..])." or "Mean age was [..] vs [..] years (Welch t-test, P = [..])."
- Table footnote: "Values are median (IQR) or n (%); N is shown where data are missing. P values are from the Welch t-test, Wilcoxon rank sum, chi-square or Fisher exact test as indicated, each chosen before analysis; P values are not adjusted for multiple testing."

## Self-check questions
1. Why is PSA tested with the Wilcoxon rank sum, and why does Table 1 show a median (IQR) for age too?
2. A 2x2 table has an expected count of 3. Which test, and why?
3. Does Wilcoxon rank sum always test the median? When is that true?
4. Why is "run both tests and report the smaller P" wrong?
5. The age row has P = 0.58. What can you say, and what can you not say?
(Answers are in examples/answer_key.md.)

## Guardrails
- Practice data are simulated. Your own project data go only into a UCLA-approved tool.
- Do not paste patient data into any AI chat or into Colab or Binder.
- Choose each test before you see its P value. No fishing.
- Your mentor signs off before any abstract.

## Free resources (all load without a login)
- Nonparametric statistical methods in medical research: https://pmc.ncbi.nlm.nih.gov/articles/PMC7643794/
- Chi-squared test and Fisher exact test (Kim 2017): https://pmc.ncbi.nlm.nih.gov/articles/PMC5426219/
- Who is in this study, anyway? A useful Table 1 (Hayes-Larson 2019): https://pmc.ncbi.nlm.nih.gov/articles/PMC6773463/


> **Reporting rules this week** (Assel 2019 and Vickers 2020; full wording in _shared/urology-statistical-reporting-checklist.md)
> - **#2** Median and quartiles, not mean and SD
> - **#4** Show N and missing data
> - **#5** Say which statistics are shown; keep them consistent
> - **#6** P values in a table only if you thought about the hypothesis
> - **#7** One P value per hypothesis, and say which
> - **#10** Clear labels, units and layout
> - **#12** Appropriate precision
> - **#70** P value precision
> - **#79** Follow a prespecified plan; do not let a test pick the test

**Self-check homework.** Audit your Table 1 with its tests and footnote against rules #2, #4, #5, #6, #7, #10, #12, #70, #79 of the checklist. For each rule write PASS, FIXED (what you changed) or N/A (why). Paste the filled list at the end of your notebook; your mentor reviews it at sign-off.



Lab default (changed Dec 12, 2026): continuous variables are summarized as median (IQR) in Table 1 whichever test is used; mean (SD) only if a journal asks. P values print as <0.001, 0.004, 0.045, 0.13, 0.3, 1.
