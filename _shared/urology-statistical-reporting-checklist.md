# Urology statistical reporting checklist (Brisbane lab)

Version 1.0, Dec 12, 2026. Built from the urology journals' reporting guidelines (Assel 2019, Vickers 2020, Vickers 2013). Every table, figure and Results sentence must pass this checklist before mentor sign-off. The guidelines themselves say authors may 'break any of the guidelines if it makes scientific sense to do so', with a clear justification; in this lab, write the justification in the audit.

Rule numbers are stable: append new rules at the end of the data file, never renumber. 'Weeks' are the curriculum weeks where the rule is taught and practiced (W5 = Week 5 and so on). Source keys are defined in the Sources section.


## 1. Table 1 (descriptive table)

**1.** **Describe cohort selection fully.** Define the cohort by dates, inclusion criteria and consecutive vs selected; list each exclusion with its n down to the final cohort size. — *A19 2.2* — Weeks: W4, W5, W14

**2.** **Median and quartiles, not mean and SD.** For descriptive statistics prefer the median and quartiles to the mean and SD (or SE). Avoid the range. — *A19 4.3; V20 tbl 10* — Weeks: W5, W6

**3.** **No redundant rows or columns.** Every number must add information: no whole-cohort column next to the group columns, no rows for both options of a yes/no variable, no second categorization of the same variable. — *A19 4.2; V20 tbl 2, 7* — Weeks: W5

**4.** **Show N and missing data.** Give the number of patients and the missing data (in the column header, a row label, a 'Missing' row or a footnote). — *V20 tbl 8* — Weeks: W3, W5, W6

**5.** **Say which statistics are shown; keep them consistent.** The table title or row labels say 'median (IQR) or n (%)'. Do not switch from Fisher to chi-square or median to mean inside a table; if you must, footnote the rows and say why. — *V20 tbl 9* — Weeks: W5, W6

**6.** **P values in a table only if you thought about the hypothesis.** Often it is known the groups differ (surgery vs surveillance) or must not differ (randomized trial baseline) so a P value adds nothing; with huge samples nearly everything is significant. — *V20 tbl 3; A19 3.10* — Weeks: W5, W6

**7.** **One P value per hypothesis, and say which.** With three or more groups, one overall test per variable is better than pairwise tests per category; never put two P values in a column without saying which hypothesis each tests. — *V20 tbl 4, 6* — Weeks: W6

**8.** **Do not treat ordered categories as numbers.** Report a grade group as categories (for example 40% GG1, 20% GG2 ...), not as a mean grade. — *A19 4.6* — Weeks: W5, W8

**9.** **Do not over-split categories.** Group sparse levels (for example five stage groups instead of nine). — *V20 tbl 12* — Weeks: W5

**10.** **Clear labels, units and layout.** Specify units; left-justify the row labels, center the data, indent sub-categories, bold the column headers. — *V20 tbl 11, 13* — Weeks: W5, W6, W7

**11.** **Keep tables simple and the right size.** Avoid sub-columns and empty cells; write 'Mean (SD)' in the header instead of repeating it; put a repeated 'p<0.0001' in the caption; never use the plus-minus sign; split a very long table. — *V20 tbl 5, 7, 14, 15* — Weeks: W5, W7

**12.** **Appropriate precision.** Percentages to two significant figures (75%, 3.4%, 0.13%); no decimals on 100% or on integer-only data (not '1.0 pregnancy'); no more than three significant figures. — *A19 4.1 (items 2, 4, 5)* — Weeks: W5, W6


## 2. Table 2 and regression

**13.** **Report an estimate for each main question.** Give the difference between groups, or the odds ratio or hazard ratio, not just group-wise data or 'significant'. — *A19 4.4* — Weeks: W7, W8

**14.** **95% CI for the key estimate only.** Report 95% CIs around the estimates that answer the study question; not around each group's own rate, mean age or sex ratio. — *A19 4.5; V20 fig 30* — Weeks: W7, W8

**15.** **One question, one P value.** Do not report a separate P value for each of two groups to ask whether the groups differ. — *A19 3.6* — Weeks: W7, W8

**16.** **Interaction terms, not subgroup P values.** To ask whether an effect differs between subgroups, use an interaction term. Subgroup estimates with CIs are fine; avoid P values. — *A19 3.7* — Weeks: W8

**17.** **Tests for change over time are generally uninteresting.** Report the mean change with a 95% CI instead of a paired test against 'no change'. — *A19 3.8* — Weeks: W7

**18.** **Interpret multiple P values in context.** The more questions you ask, the more likely a spurious answer; a P of 0.04 among 30 tests is not a P of 0.04 from one test. — *A19 3.5* — Weeks: W7, W8

**19.** **Odds and hazard ratios to two decimals.** Normally two decimal places (1.62); for large ones one decimal is fine (18.2). — *A19 4.1 (item 6)* — Weeks: W8

**20.** **Rescale predictors so the estimate is interpretable.** Report the OR per 10 years of age, not per year (1.16 per 10 years, not 1.02 with a CI of 1.01 to 1.02). — *A19 5.4; V20 tbl 10* — Weeks: W8

**21.** **Categorical predictors enter as categories.** Enter Gleason grade group as separate categories, not as one per-grade slope. — *A19 4.6* — Weeks: W8

**22.** **Avoid categorizing a continuous variable without a convincing reason.** Dichotomizing (old vs young) or quartiles assumes all values in a category are equal; keep it continuous, optionally with a nonlinear term. — *A19 4.7* — Weeks: W8

**23.** **Avoid stepwise selection.** Data-dependent variable selection (significant on univariable analysis, or backward elimination) raises the risk of overfit and makes CIs questionable. — *A19 5.2* — Weeks: W8

**24.** **Do not report ORs or HRs for covariates when the question is an intervention.** Reporting a hazard ratio of 4.23 for Gleason score distracts from the key estimate. — *A19 5.3* — Weeks: W8

**25.** **Avoid reporting both univariable and multivariable analyses.** Do so only with a good reason (for example to study mechanisms). — *A19 5.5* — Weeks: W7, W8

**26.** **Do not rank predictors by strength.** Rankings depend on coding and units (ng vs pg) and on prevalence. — *A19 5.6* — Weeks: W8

**27.** **Adjustment is not a magic wand.** Do not claim that multivariable or propensity adjustment 'removes confounding' or 'mimics a randomized trial'. — *A19 5.1* — Weeks: W8, W16

**28.** **OR and HR tables: labels, units, reference group.** Make the reference group clear and spell out abbreviations in a footnote. — *V20 tbl 11* — Weeks: W7, W8

**29.** **Show a continuous predictor graphically.** Plot the predictor against the outcome, ideally with a nonlinear fit and a CI, instead of cut-points. — *A19 4.9; V20 fig 25* — Weeks: W8

**30.** **Prediction models: correct for overfit, show calibration properly.** Cross-validation or bootstrap that repeats all model-building steps; calibration plot only on independent data; do not use the Hosmer-Lemeshow test. — *A19 5.8, 5.9* — Weeks: W8


## 3. Kaplan-Meier and time-to-event

**31.** **Report the number of events, not the proportion.** A raw proportion who died is meaningless when follow-up differs; report the number of events plus a probability (for example risk at 5 years) or median survival. — *A19 4.11* — Weeks: W9

**32.** **Report follow-up the right way.** Median follow-up among patients without the event, or the number followed event-free for at least a stated time. — *A19 4.12* — Weeks: W9

**33.** **Define time zero and censoring.** Say when follow-up starts and when and how patients are censored; define the endpoint (disease-free vs disease-specific vs overall survival). — *A19 4.13; V20 fig 28* — Weeks: W4, W9

**34.** **No mean follow-up or mean survival.** Avoid the mean follow-up, mean survival time, and survival among those who had the event. — *A19 4.14* — Weeks: W9

**35.** **All predictors must be known at time zero.** Otherwise use a landmark analysis or a time-dependent covariate. — *A19 4.15* — Weeks: W9

**36.** **Include a KM figure only if it adds information.** Think through exactly why the curve is in the paper (for example, a low event rate with long follow-up may not need one). — *V20 3.1* — Weeks: W9

**37.** **Number at risk below the figure.** Show the number at risk per arm in a risk table and consider including CIs. — *A19 4.16; V20 fig 6* — Weeks: W9

**38.** **Truncate follow-up when numbers are low.** Rule of thumb: stop the curve where the number at risk in any group falls below 5 (or 10). — *A19 4.16; V20 fig 16* — Weeks: W9

**39.** **Avoid censoring marks; show the CI neatly.** Censoring hash marks and dotted CI lines clutter the curve; use a pale shaded band or gray lines for the CI. — *V20 fig 6; Fig. 7 caption* — Weeks: W9

**40.** **Label the axes properly.** x-axis: units and the definition of time zero ('years from diagnosis', not 'time'; avoid days unless events are brief); y-axis: the exact endpoint. — *V20 fig 27, 28* — Weeks: W9

**41.** **Consider cumulative incidence instead of a truncated survival axis.** If survival at the end is 0.92, show a 0 to 0.1 cumulative-incidence axis instead of 0.9 to 1. — *V20 fig 29* — Weeks: W9

**42.** **Keep adjusted estimates off an unadjusted curve.** A hazard ratio from a multivariable model does not belong inside a figure of unadjusted probabilities; put the estimate in the legend, and keep numbers on figures sparse. — *V20 fig 7; Fig. 11 caption* — Weeks: W9


## 4. Diagnostic accuracy, ROC and prediction models

**43.** **Do not present ROC curves.** They rarely, if ever, tell more than the area under the curve. Report the AUC (and say what it adds) and move to clinical consequences. — *V20 fig 10* — Weeks: W10

**44.** **Avoid sensitivity and specificity for a continuous predictor or a model.** It is unclear how high is high enough, and which of two tests is preferable depends on prevalence and the harm of false positives vs false negatives; do not report specificity at a fixed sensitivity. — *A19 5.10* — Weeks: W10, W11

**45.** **Report the clinical consequences at illustrative cut-points.** For example: if this marker level had decided biopsy, X biopsies would have been done, Y cancers found and Z missed. — *A19 5.11* — Weeks: W10, W11, W13

**46.** **Do not pick cut-points with statistics.** The smallest-P or top-left-of-ROC cut-point ignores clinical consequences (missing disease is usually worse than treating unnecessarily). — *A19 4.8* — Weeks: W10

**47.** **Discrimination belongs to the predictors and the dataset.** Be cautious comparing AUCs of models assessed in different datasets; the spread of a predictor in the sample changes the AUC. — *A19 5.7* — Weeks: W10

**48.** **Interpret decision curves against rational threshold probabilities.** 'Highest net benefit at 35 to 65%' means nothing if no urologist would biopsy at those risks. — *A19 5.12* — Weeks: W13

**49.** **Follow the reporting guideline for the study type.** STARD for accuracy studies, TRIPOD for prediction models, REMARK for markers, STROBE for observational studies. — *A19 2.1; V13* — Weeks: W11, W13

**50.** **Consider ascertainment and verification bias.** If an outcome depends on a test and the chance of being tested depends on the predictor (PSA-driven biopsy), the association is overestimated. — *A19 6.6* — Weeks: W13

**51.** **Calibration: plot, on independent data, no Hosmer-Lemeshow.** A model is not 'well calibrated'; predicted and observed risks are close in a specific dataset. — *A19 5.9* — Weeks: W10, W13

**52.** **Keep predicted risks inside 0 to 1.** Do not plot or report values that are undefined for the outcome; if a CI crosses the bound, use another estimation method. — *V20 fig 11* — Weeks: W10


## 5. Figures

**53.** **Include a figure only if it improves understanding.** Ask whether leaving it out would weaken the paper; a bar chart of stage counts is a table. — *V20 3.1* — Weeks: W2, W20

**54.** **Design the graph; do not accept the software default.** Mock it up on a whiteboard first, then program it. Presets are fine only for standard plots (calibration, decision curve, forest, survival curve). — *V20 3.2* — Weeks: W2

**55.** **Do not use a graph to replace key numbers.** Key estimates (difference with 95% CI) must also be in the text or a table. — *V20 3.3* — Weeks: W2, W14, W15

**56.** **Give an immediate visual impression.** If a one-line sentence or a table communicates it as fast, drop the figure. — *V20 3.4* — Weeks: W2

**57.** **Make it clean.** White or light gray background, no 3D, no hatching or patterned fills, few gridlines, sparing text and numbers, white space. — *V20 3.5; fig 7, 14, 17, 18, 19* — Weeks: W2

**58.** **Do not use pie charts or bar charts.** Use a dot chart (sorted) or a table; for distributions prefer violin, spike-histogram or ridgeline plots to box plots. — *V20 fig 12, 13, 21* — Weeks: W2

**59.** **Label everything; legends self-explanatory.** Axes labeled with readable fonts and units; abbreviations explained; the legend names the groups (drug vs placebo, not A vs B); an informative figure title; refer to every figure in the text. — *V20 3.6; fig 1, 23, 24* — Weeks: W2, W20

**60.** **Format numbers consistently.** Leading zero (0.5 not .5); percentages rather than proportions; consistent fonts, colors and label positions across figures. — *V20 fig 2, 3, 4* — Weeks: W2, W20

**61.** **Show distributions and individual data where useful.** Add distributions to line plots; show individual patients instead of only group means. — *V20 fig 5; Fig. 4* — Weeks: W2

**62.** **Explain error bars.** State whether they are a 95% CI, SD or reference range; do not show separate CIs per group when the question is the difference. — *V20 fig 8, 30* — Weeks: W2, W20

**63.** **Do not cram unrelated graphs into subfigures.** Subfigures are for closely related graphs only. — *V20 fig 9* — Weeks: W20

**64.** **Draw it to scale; mind the tails.** Gaps between time points proportional to elapsed time; truncate axes and trim sparse tails or outliers where honest. — *V20 fig 14, 15, 20* — Weeks: W2, W9

**65.** **Distinguish lines; turn off auto-legends.** Use dashes, clearly different grays or colors; label curves directly or in the caption. — *V20 fig 22, 26* — Weeks: W2, W9


## 6. Results text

**66.** **Do not accept the null hypothesis.** P of 0.05 or more is 'no statistically significant difference' or 'we did not see evidence of an effect', not 'no difference' or 'ineffective'. — *A19 3.1; V13* — Weeks: W14, W15

**67.** **A P just above 0.05 is not a trend.** Do not write 'trend' or 'approaches significance'; use 'did not meet conventional levels of statistical significance'. — *A19 3.2* — Weeks: W14, W15

**68.** **Interpret P and CI correctly.** A P of 0.03 is not a 3% chance the finding is due to chance; a 95% CI is not '95% certain'. Do not use a CI to run a hypothesis test. — *A19 3.3, 3.4* — Weeks: W14, W15

**69.** **State the hypothesis the P value tests.** Especially with three or more groups; avoid P values for baseline differences in randomized trials. — *A19 3.10* — Weeks: W14, W15

**70.** **P value precision.** One significant figure unless the P is near 0.05 (then two); '<0.001' for very small; never P = 0; never write 'NS'; P can be 1. The lab script prints <0.001, 0.004, 0.045, 0.13, 0.3, 1. — *A19 4.1 (items 1, 3, 4)* — Weeks: W6, W14, W15

**71.** **Give the estimate for the main question.** A difference or ratio with a 95% CI, not only 'significant' or two group results. — *A19 4.4, 4.5* — Weeks: W15

**72.** **Text points to the tables and figures; it does not repeat them.** Give a general summary of each table; restate only key numbers (the group difference with its 95% CI and P). — *V20 tbl 1; V13* — Weeks: W14, W15

**73.** **Every word and number accurate and meaningful.** Check each number rather than pasting software output (a mean age of 45.67 years is not meaningful). — *V13* — Weeks: W14, W15

**74.** **Describe missing data and patient selection.** Compare patients with missing data (or not selected) to those analyzed in a simple way. — *A19 6.5* — Weeks: W3, W14

**75.** **Abstract numbers match the body.** Every result in the abstract appears in the Results, in the same order, with identical numbers; each result has a method and each method a result. — *F06b; WT* — Weeks: W19


## 7. Methods and statistics paragraph

**76.** **Follow the reporting guideline for your study type.** CONSORT, REMARK, TRIPOD, STROBE, STARD, AMSTAR; download from the EQUATOR Network. — *A19 2.1; V13* — Weeks: W4, W13

**77.** **Name each study question and the analysis for it.** Not 'Mann-Whitney was used for continuous and Fisher for binary variables'; state the question, the method, and the rationale if there are reasonable alternatives. Explain rarely used methods. — *A19 2.4; V13* — Weeks: W4

**78.** **Detail sufficient for an independent statistician to replicate.** Name the covariates and define the variables exactly (for example 'Gleason grade group in four categories: 1, 2, 3 and 4 or 5'). — *A19 2.5* — Weeks: W4

**79.** **Follow a prespecified plan; do not let a test pick the test.** No Shapiro-Wilk to choose between t-test and Mann-Whitney, no baseline-difference tests to pick covariates; change the plan only if the data unambiguously point to a better alternative. — *A19 3.9* — Weeks: W4, W6

**80.** **Plan for multiple testing.** State how many hypotheses were tested; interpret P values in that context. — *A19 3.5* — Weeks: W4

**81.** **Randomized trials: describe allocation concealment.** Say the practical steps (for example a password-protected database). — *A19 2.3* — Weeks: W4

**82.** **Every analysis in Results has a method in Methods.** Describe analyses only in Methods; do not describe methods in Results or Discussion. — *WT* — Weeks: W4, W15

**83.** **Prespecify and describe how time-to-event data were handled.** Time zero, censoring and endpoint definitions belong in Methods too (see the Kaplan-Meier rules). — *A19 4.13* — Weeks: W4, W9


## 8. Discussion and conclusions (supplement)

**84.** **Draw a conclusion; do not restate results.** Say the implication for practice or research; avoid 'may' or 'might' and avoid a bare 'further research is warranted'. — *A19 6.1, 6.2; V13* — Weeks: W16

**85.** **A significant P is not clinical significance.** Justify clinical recommendations separately. — *A19 6.3; V13* — Weeks: W16

**86.** **Real limitations, not pseudo-limitations.** Not just 'small sample' or 'retrospective'; describe the likelihood and size of possible bias and its direction. — *A19 6.4; V13* — Weeks: W16

**87.** **Be careful with causal language and within-group comparisons.** Association is not causation; a within-group result cannot support a between-group conclusion; poorer outcome does not mean a poor candidate for the treatment. — *A19 6.7, 6.8; V13* — Weeks: W16


## Rules by week (what the 'Reporting rules this week' box shows)

| Week | Rule numbers |
|---|---|
| W2 | #53, #54, #55, #56, #57, #58, #59, #60, #61, #62, #64, #65 |
| W3 | #4, #74 |
| W4 | #1, #33, #76, #77, #78, #79, #80, #81, #82, #83 |
| W5 | #1, #2, #3, #4, #5, #6, #8, #9, #10, #11, #12 |
| W6 | #2, #4, #5, #6, #7, #10, #12, #70, #79 |
| W7 | #10, #11, #13, #14, #15, #17, #18, #25, #28 |
| W8 | #8, #13, #14, #15, #16, #18, #19, #20, #21, #22, #23, #24, #25, #26, #27, #28, #29, #30 |
| W9 | #31, #32, #33, #34, #35, #36, #37, #38, #39, #40, #41, #42, #64, #65, #83 |
| W10 | #43, #44, #45, #46, #47, #51, #52 |
| W11 | #44, #45, #49 |
| W13 | #45, #48, #49, #50, #51, #76 |
| W14 | #1, #55, #66, #67, #68, #69, #70, #72, #73, #74 |
| W15 | #55, #66, #67, #68, #69, #70, #71, #72, #73, #82 |
| W16 | #27, #84, #85, #86, #87 |
| W19 | #75 |
| W20 | #53, #59, #60, #62, #63 |

## Audit template (paste at the end of the notebook)

| Rule # | PASS / FIXED / N/A | What I changed or why N/A |
|---|---|---|
| | | |


## Sources (cite; do not redistribute PDFs in the student library)

- **A19** Assel M, Sjoberg D, Elders A, Wang X, Huo D, Botchway A, et al. Guidelines for Reporting of Statistics for Clinical Research in Urology. Eur Urol 2019;75(3):358-367 (online 2018 Dec 21). doi:10.1016/j.eururo.2018.12.014. Open access author manuscript: https://pmc.ncbi.nlm.nih.gov/articles/PMC6391870/ . Co-published in BJU Int, J Urol and Urology. Rule numbers follow that manuscript.
- **V20** Vickers AJ, Assel MJ, Sjoberg DD, Qin R, Zhao Z, Koyama T, et al. Guidelines for Reporting of Figures and Tables for Clinical Research in Urology. Eur Urol 2020;78:97-109. doi:10.1016/j.eururo.2020.04.048 (co-published: Urology doi:10.1016/j.urology.2020.05.002; J Urol doi:10.1097/JU.0000000000001096; BJU Int doi:10.1111/bju.15102).
- **V13** Vickers AJ. Writing Up Clinical Research: A Statistician's View. J Gen Intern Med 2013;28(9):1127-1129. doi:10.1007/s11606-013-2413-5.
- **F06b** Foote MA. Some Concrete Ideas About Manuscript Abstracts. Chest 2006;129(5):1375-1377.
- **WT** Brisbane lab manuscript template: Methods, Results, and abstract structure used in the writing weeks.

