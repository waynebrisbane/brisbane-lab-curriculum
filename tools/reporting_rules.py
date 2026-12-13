"""Reporting rules data for the lab's urology statistical reporting checklist.

Sources (cite by key):
  A19  Assel M, Sjoberg D, Elders A, et al. Guidelines for Reporting of Statistics for Clinical Research in Urology.
       Eur Urol 2019;75(3):358-367 (online 2018 Dec 21). doi:10.1016/j.eururo.2018.12.014. Co-published in BJU Int, J Urol, Urology.
       Guideline numbers below follow the open-access author manuscript (PMC6391870); the published versions may number a few items differently.
  V20  Vickers AJ, Assel MJ, Sjoberg DD, et al. Guidelines for Reporting of Figures and Tables for Clinical Research in Urology.
       Eur Urol 2020;78:97-109. doi:10.1016/j.eururo.2020.04.048. Co-published in Urology, J Urol, BJU Int. "fig n" and "tbl n" are its numbered dos and don'ts.
  V13  Vickers AJ. Writing up clinical research: a statistician's view. J Gen Intern Med 2013;28(9):1127-1129. doi:10.1007/s11606-013-2413-5.
  WT   Brisbane lab manuscript template (Methods, Results, and abstract structure used in the writing weeks).
  F06b Foote M. Some concrete ideas about manuscript abstracts. Chest 2006;129(5):1375-1377.
"""

GROUPS = [
    ("T1", "1. Table 1 (descriptive table)"),
    ("T2", "2. Table 2 and regression"),
    ("KM", "3. Kaplan-Meier and time-to-event"),
    ("DX", "4. Diagnostic accuracy, ROC and prediction models"),
    ("FG", "5. Figures"),
    ("RS", "6. Results text"),
    ("MS", "7. Methods and statistics paragraph"),
    ("DS", "8. Discussion and conclusions (supplement)"),
]

# (group, short label, rule, source, weeks)
R = [
 # ---- Table 1
 ("T1","Describe cohort selection fully","Define the cohort by dates, inclusion criteria and consecutive vs selected; list each exclusion with its n down to the final cohort size.","A19 2.2",[4,5,14]),
 ("T1","Median and quartiles, not mean and SD","For descriptive statistics prefer the median and quartiles to the mean and SD (or SE). Avoid the range.","A19 4.3; V20 tbl 10",[5,6]),
 ("T1","No redundant rows or columns","Every number must add information: no whole-cohort column next to the group columns, no rows for both options of a yes/no variable, no second categorization of the same variable.","A19 4.2; V20 tbl 2, 7",[5]),
 ("T1","Show N and missing data","Give the number of patients and the missing data (in the column header, a row label, a 'Missing' row or a footnote).","V20 tbl 8",[3,5,6]),
 ("T1","Say which statistics are shown; keep them consistent","The table title or row labels say 'median (IQR) or n (%)'. Do not switch from Fisher to chi-square or median to mean inside a table; if you must, footnote the rows and say why.","V20 tbl 9",[5,6]),
 ("T1","P values in a table only if you thought about the hypothesis","Often it is known the groups differ (surgery vs surveillance) or must not differ (randomized trial baseline) so a P value adds nothing; with huge samples nearly everything is significant.","V20 tbl 3; A19 3.10",[5,6]),
 ("T1","One P value per hypothesis, and say which","With three or more groups, one overall test per variable is better than pairwise tests per category; never put two P values in a column without saying which hypothesis each tests.","V20 tbl 4, 6",[6]),
 ("T1","Do not treat ordered categories as numbers","Report a grade group as categories (for example 40% GG1, 20% GG2 ...), not as a mean grade.","A19 4.6",[5,8]),
 ("T1","Do not over-split categories","Group sparse levels (for example five stage groups instead of nine).","V20 tbl 12",[5]),
 ("T1","Clear labels, units and layout","Specify units; left-justify the row labels, center the data, indent sub-categories, bold the column headers.","V20 tbl 11, 13",[5,6,7]),
 ("T1","Keep tables simple and the right size","Avoid sub-columns and empty cells; write 'Mean (SD)' in the header instead of repeating it; put a repeated 'p<0.0001' in the caption; never use the plus-minus sign; split a very long table.","V20 tbl 5, 7, 14, 15",[5,7]),
 ("T1","Appropriate precision","Percentages to two significant figures (75%, 3.4%, 0.13%); no decimals on 100% or on integer-only data (not '1.0 pregnancy'); no more than three significant figures.","A19 4.1 (items 2, 4, 5)",[5,6]),
 # ---- Table 2 / regression
 ("T2","Report an estimate for each main question","Give the difference between groups, or the odds ratio or hazard ratio, not just group-wise data or 'significant'.","A19 4.4",[7,8]),
 ("T2","95% CI for the key estimate only","Report 95% CIs around the estimates that answer the study question; not around each group's own rate, mean age or sex ratio.","A19 4.5; V20 fig 30",[7,8]),
 ("T2","One question, one P value","Do not report a separate P value for each of two groups to ask whether the groups differ.","A19 3.6",[7,8]),
 ("T2","Interaction terms, not subgroup P values","To ask whether an effect differs between subgroups, use an interaction term. Subgroup estimates with CIs are fine; avoid P values.","A19 3.7",[8]),
 ("T2","Tests for change over time are generally uninteresting","Report the mean change with a 95% CI instead of a paired test against 'no change'.","A19 3.8",[7]),
 ("T2","Interpret multiple P values in context","The more questions you ask, the more likely a spurious answer; a P of 0.04 among 30 tests is not a P of 0.04 from one test.","A19 3.5",[7,8]),
 ("T2","Odds and hazard ratios to two decimals","Normally two decimal places (1.62); for large ones one decimal is fine (18.2).","A19 4.1 (item 6)",[8]),
 ("T2","Rescale predictors so the estimate is interpretable","Report the OR per 10 years of age, not per year (1.16 per 10 years, not 1.02 with a CI of 1.01 to 1.02).","A19 5.4; V20 tbl 10",[8]),
 ("T2","Categorical predictors enter as categories","Enter Gleason grade group as separate categories, not as one per-grade slope.","A19 4.6",[8]),
 ("T2","Avoid categorizing a continuous variable without a convincing reason","Dichotomizing (old vs young) or quartiles assumes all values in a category are equal; keep it continuous, optionally with a nonlinear term.","A19 4.7",[8]),
 ("T2","Avoid stepwise selection","Data-dependent variable selection (significant on univariable analysis, or backward elimination) raises the risk of overfit and makes CIs questionable.","A19 5.2",[8]),
 ("T2","Do not report ORs or HRs for covariates when the question is an intervention","Reporting a hazard ratio of 4.23 for Gleason score distracts from the key estimate.","A19 5.3",[8]),
 ("T2","Avoid reporting both univariable and multivariable analyses","Do so only with a good reason (for example to study mechanisms).","A19 5.5",[7,8]),
 ("T2","Do not rank predictors by strength","Rankings depend on coding and units (ng vs pg) and on prevalence.","A19 5.6",[8]),
 ("T2","Adjustment is not a magic wand","Do not claim that multivariable or propensity adjustment 'removes confounding' or 'mimics a randomized trial'.","A19 5.1",[8,16]),
 ("T2","OR and HR tables: labels, units, reference group","Make the reference group clear and spell out abbreviations in a footnote.","V20 tbl 11",[7,8]),
 ("T2","Show a continuous predictor graphically","Plot the predictor against the outcome, ideally with a nonlinear fit and a CI, instead of cut-points.","A19 4.9; V20 fig 25",[8]),
 ("T2","Prediction models: correct for overfit, show calibration properly","Cross-validation or bootstrap that repeats all model-building steps; calibration plot only on independent data; do not use the Hosmer-Lemeshow test.","A19 5.8, 5.9",[8]),
 # ---- KM
 ("KM","Report the number of events, not the proportion","A raw proportion who died is meaningless when follow-up differs; report the number of events plus a probability (for example risk at 5 years) or median survival.","A19 4.11",[9]),
 ("KM","Report follow-up the right way","Median follow-up among patients without the event, or the number followed event-free for at least a stated time.","A19 4.12",[9]),
 ("KM","Define time zero and censoring","Say when follow-up starts and when and how patients are censored; define the endpoint (disease-free vs disease-specific vs overall survival).","A19 4.13; V20 fig 28",[4,9]),
 ("KM","No mean follow-up or mean survival","Avoid the mean follow-up, mean survival time, and survival among those who had the event.","A19 4.14",[9]),
 ("KM","All predictors must be known at time zero","Otherwise use a landmark analysis or a time-dependent covariate.","A19 4.15",[9]),
 ("KM","Include a KM figure only if it adds information","Think through exactly why the curve is in the paper (for example, a low event rate with long follow-up may not need one).","V20 3.1",[9]),
 ("KM","Number at risk below the figure","Show the number at risk per arm in a risk table and consider including CIs.","A19 4.16; V20 fig 6",[9]),
 ("KM","Truncate follow-up when numbers are low","Rule of thumb: stop the curve where the number at risk in any group falls below 5 (or 10).","A19 4.16; V20 fig 16",[9]),
 ("KM","Avoid censoring marks; show the CI neatly","Censoring hash marks and dotted CI lines clutter the curve; use a pale shaded band or gray lines for the CI.","V20 fig 6; Fig. 7 caption",[9]),
 ("KM","Label the axes properly","x-axis: units and the definition of time zero ('years from diagnosis', not 'time'; avoid days unless events are brief); y-axis: the exact endpoint.","V20 fig 27, 28",[9]),
 ("KM","Consider cumulative incidence instead of a truncated survival axis","If survival at the end is 0.92, show a 0 to 0.1 cumulative-incidence axis instead of 0.9 to 1.","V20 fig 29",[9]),
 ("KM","Keep adjusted estimates off an unadjusted curve","A hazard ratio from a multivariable model does not belong inside a figure of unadjusted probabilities; put the estimate in the legend, and keep numbers on figures sparse.","V20 fig 7; Fig. 11 caption",[9]),
 # ---- DX
 ("DX","Do not present ROC curves","They rarely, if ever, tell more than the area under the curve. Report the AUC (and say what it adds) and move to clinical consequences.","V20 fig 10",[10]),
 ("DX","Avoid sensitivity and specificity for a continuous predictor or a model","It is unclear how high is high enough, and which of two tests is preferable depends on prevalence and the harm of false positives vs false negatives; do not report specificity at a fixed sensitivity.","A19 5.10",[10,11]),
 ("DX","Report the clinical consequences at illustrative cut-points","For example: if this marker level had decided biopsy, X biopsies would have been done, Y cancers found and Z missed.","A19 5.11",[10,11,13]),
 ("DX","Do not pick cut-points with statistics","The smallest-P or top-left-of-ROC cut-point ignores clinical consequences (missing disease is usually worse than treating unnecessarily).","A19 4.8",[10]),
 ("DX","Discrimination belongs to the predictors and the dataset","Be cautious comparing AUCs of models assessed in different datasets; the spread of a predictor in the sample changes the AUC.","A19 5.7",[10]),
 ("DX","Interpret decision curves against rational threshold probabilities","'Highest net benefit at 35 to 65%' means nothing if no urologist would biopsy at those risks.","A19 5.12",[13]),
 ("DX","Follow the reporting guideline for the study type","STARD for accuracy studies, TRIPOD for prediction models, REMARK for markers, STROBE for observational studies.","A19 2.1; V13",[11,13]),
 ("DX","Consider ascertainment and verification bias","If an outcome depends on a test and the chance of being tested depends on the predictor (PSA-driven biopsy), the association is overestimated.","A19 6.6",[13]),
 ("DX","Calibration: plot, on independent data, no Hosmer-Lemeshow","A model is not 'well calibrated'; predicted and observed risks are close in a specific dataset.","A19 5.9",[10,13]),
 ("DX","Keep predicted risks inside 0 to 1","Do not plot or report values that are undefined for the outcome; if a CI crosses the bound, use another estimation method.","V20 fig 11",[10]),
 # ---- Figures
 ("FG","Include a figure only if it improves understanding","Ask whether leaving it out would weaken the paper; a bar chart of stage counts is a table.","V20 3.1",[2,20]),
 ("FG","Design the graph; do not accept the software default","Mock it up on a whiteboard first, then program it. Presets are fine only for standard plots (calibration, decision curve, forest, survival curve).","V20 3.2",[2]),
 ("FG","Do not use a graph to replace key numbers","Key estimates (difference with 95% CI) must also be in the text or a table.","V20 3.3",[2,14,15]),
 ("FG","Give an immediate visual impression","If a one-line sentence or a table communicates it as fast, drop the figure.","V20 3.4",[2]),
 ("FG","Make it clean","White or light gray background, no 3D, no hatching or patterned fills, few gridlines, sparing text and numbers, white space.","V20 3.5; fig 7, 14, 17, 18, 19",[2]),
 ("FG","Do not use pie charts or bar charts","Use a dot chart (sorted) or a table; for distributions prefer violin, spike-histogram or ridgeline plots to box plots.","V20 fig 12, 13, 21",[2]),
 ("FG","Label everything; legends self-explanatory","Axes labeled with readable fonts and units; abbreviations explained; the legend names the groups (drug vs placebo, not A vs B); an informative figure title; refer to every figure in the text.","V20 3.6; fig 1, 23, 24",[2,20]),
 ("FG","Format numbers consistently","Leading zero (0.5 not .5); percentages rather than proportions; consistent fonts, colors and label positions across figures.","V20 fig 2, 3, 4",[2,20]),
 ("FG","Show distributions and individual data where useful","Add distributions to line plots; show individual patients instead of only group means.","V20 fig 5; Fig. 4",[2]),
 ("FG","Explain error bars","State whether they are a 95% CI, SD or reference range; do not show separate CIs per group when the question is the difference.","V20 fig 8, 30",[2,20]),
 ("FG","Do not cram unrelated graphs into subfigures","Subfigures are for closely related graphs only.","V20 fig 9",[20]),
 ("FG","Draw it to scale; mind the tails","Gaps between time points proportional to elapsed time; truncate axes and trim sparse tails or outliers where honest.","V20 fig 14, 15, 20",[2,9]),
 ("FG","Distinguish lines; turn off auto-legends","Use dashes, clearly different grays or colors; label curves directly or in the caption.","V20 fig 22, 26",[2,9]),
 # ---- Results text
 ("RS","Do not accept the null hypothesis","P of 0.05 or more is 'no statistically significant difference' or 'we did not see evidence of an effect', not 'no difference' or 'ineffective'.","A19 3.1; V13",[14,15]),
 ("RS","A P just above 0.05 is not a trend","Do not write 'trend' or 'approaches significance'; use 'did not meet conventional levels of statistical significance'.","A19 3.2",[14,15]),
 ("RS","Interpret P and CI correctly","A P of 0.03 is not a 3% chance the finding is due to chance; a 95% CI is not '95% certain'. Do not use a CI to run a hypothesis test.","A19 3.3, 3.4",[14,15]),
 ("RS","State the hypothesis the P value tests","Especially with three or more groups; avoid P values for baseline differences in randomized trials.","A19 3.10",[14,15]),
 ("RS","P value precision","One significant figure unless the P is near 0.05 (then two); '<0.001' for very small; never P = 0; never write 'NS'; P can be 1. The lab script prints <0.001, 0.004, 0.045, 0.13, 0.3, 1.","A19 4.1 (items 1, 3, 4)",[6,14,15]),
 ("RS","Give the estimate for the main question","A difference or ratio with a 95% CI, not only 'significant' or two group results.","A19 4.4, 4.5",[15]),
 ("RS","Text points to the tables and figures; it does not repeat them","Give a general summary of each table; restate only key numbers (the group difference with its 95% CI and P).","V20 tbl 1; V13",[14,15]),
 ("RS","Every word and number accurate and meaningful","Check each number rather than pasting software output (a mean age of 45.67 years is not meaningful).","V13",[14,15]),
 ("RS","Describe missing data and patient selection","Compare patients with missing data (or not selected) to those analyzed in a simple way.","A19 6.5",[3,14]),
 ("RS","Abstract numbers match the body","Every result in the abstract appears in the Results, in the same order, with identical numbers; each result has a method and each method a result.","F06b; WT",[19]),
 # ---- Methods
 ("MS","Follow the reporting guideline for your study type","CONSORT, REMARK, TRIPOD, STROBE, STARD, AMSTAR; download from the EQUATOR Network.","A19 2.1; V13",[4,13]),
 ("MS","Name each study question and the analysis for it","Not 'Mann-Whitney was used for continuous and Fisher for binary variables'; state the question, the method, and the rationale if there are reasonable alternatives. Explain rarely used methods.","A19 2.4; V13",[4]),
 ("MS","Detail sufficient for an independent statistician to replicate","Name the covariates and define the variables exactly (for example 'Gleason grade group in four categories: 1, 2, 3 and 4 or 5').","A19 2.5",[4]),
 ("MS","Follow a prespecified plan; do not let a test pick the test","No Shapiro-Wilk to choose between t-test and Mann-Whitney, no baseline-difference tests to pick covariates; change the plan only if the data unambiguously point to a better alternative.","A19 3.9",[4,6]),
 ("MS","Plan for multiple testing","State how many hypotheses were tested; interpret P values in that context.","A19 3.5",[4]),
 ("MS","Randomized trials: describe allocation concealment","Say the practical steps (for example a password-protected database).","A19 2.3",[4]),
 ("MS","Every analysis in Results has a method in Methods","Describe analyses only in Methods; do not describe methods in Results or Discussion.","WT",[4,15]),
 ("MS","Prespecify and describe how time-to-event data were handled","Time zero, censoring and endpoint definitions belong in Methods too (see the Kaplan-Meier rules).","A19 4.13",[4,9]),
 # ---- Discussion
 ("DS","Draw a conclusion; do not restate results","Say the implication for practice or research; avoid 'may' or 'might' and avoid a bare 'further research is warranted'.","A19 6.1, 6.2; V13",[16]),
 ("DS","A significant P is not clinical significance","Justify clinical recommendations separately.","A19 6.3; V13",[16]),
 ("DS","Real limitations, not pseudo-limitations","Not just 'small sample' or 'retrospective'; describe the likelihood and size of possible bias and its direction.","A19 6.4; V13",[16]),
 ("DS","Be careful with causal language and within-group comparisons","Association is not causation; a within-group result cannot support a between-group conclusion; poorer outcome does not mean a poor candidate for the treatment.","A19 6.7, 6.8; V13",[16]),
]
