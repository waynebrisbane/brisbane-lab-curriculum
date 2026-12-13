# Week 10: ROC curves: sensitivity, specificity, accuracy and comparing AUCs (STUDENT_GUIDE, STUB)

Status: stub. The full lesson folder (student guide, script, examples, and notebook) follows the Week 6 pattern and is built before this week is taught. Teaching data is simulated; no patient data in this folder.

> **Reporting rules this week** (Assel 2019 and Vickers 2020; full wording in _shared/urology-statistical-reporting-checklist.md)
> - **#43** Do not present ROC curves
> - **#44** Avoid sensitivity and specificity for a continuous predictor or a model
> - **#45** Report the clinical consequences at illustrative cut-points
> - **#46** Do not pick cut-points with statistics
> - **#47** Discrimination belongs to the predictors and the dataset
> - **#51** Calibration: plot, on independent data, no Hosmer-Lemeshow
> - **#52** Keep predicted risks inside 0 to 1

**Self-check homework.** Audit your accuracy figure or table and its Results sentence against rules #43, #44, #45, #46, #47, #51, #52 of the checklist. For each rule write PASS, FIXED (what you changed) or N/A (why). Paste the filled list at the end of your notebook; your mentor reviews it at sign-off.

**Lab writing notes**
- Reporting note: Vickers (2020, fig 10) says not to present ROC curves, and Assel (2019, 5.10 and 5.11) says not to report sensitivity and specificity for a continuous predictor or model. This week teaches AUC, the 2x2 clinical consequences at an illustrative cut-point (biopsies done, cancers found and missed), and when an ROC curve is still requested. DeLong comparison is not covered by these papers.

See the week's entry in [docs/curriculum-schedule-2027.md](../../docs/curriculum-schedule-2027.md) (draft) for objectives, run-of-show, homework and resources.
