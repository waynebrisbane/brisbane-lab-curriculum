# Week 6 answer key (instructor copy)

Simulated cohort: n=240, seed=2027. Regenerate with: python scripts/table1_tests.py --make-examples

## Planted truth
- age: about normal, 1-year real shift -> Welch t-test; PSA: log-normal skew, real shift -> Wilcoxon rank sum;
  PI-RADS: ordinal -> Wilcoxon; Grade Group 2+: common, large difference -> chi-square;
  family history: rare (about 2.5 percent) -> small expected counts -> Fisher exact.

## Expected Table 1 (one test per row)

| Variable                                   | PSMA PET positive (n=118)   | PSMA PET negative (n=122)   | Test               | P      |
|:-------------------------------------------|:----------------------------|:----------------------------|:-------------------|:-------|
| Age, years, median (IQR)                   | 65 (61, 71)                 | 66 (60, 70)                 | Welch t-test       | 0.6    |
| PSA, ng/mL, median (IQR)                   | 7.7 (5.1, 11.8)             | 5.0 (3.9, 7.4)              | Wilcoxon rank sum  | <0.001 |
| Prostate volume, mL, median (IQR), N = 231 | 52 (42, 61)                 | 48 (40, 62)                 | Welch t-test       | 1      |
| PI-RADS category, median (IQR)             | 4 (3, 4)                    | 3 (2, 4)                    | Wilcoxon rank sum  | <0.001 |
| Grade Group 2 or higher, n (%)             | 64 (54%)                    | 28 (23%)                    | Pearson chi-square | <0.001 |
| Prior negative biopsy, n (%)               | 35 (30%)                    | 31 (25%)                    | Pearson chi-square | 0.5    |
| Family history of prostate cancer, n (%)   | 3 (2.5%)                    | 3 (2.5%)                    | Fisher exact       | 1      |

## Teaching comparison (both tests, teaching data only; never report both)
- age: Welch P = 0.6, Wilcoxon P = 0.6
- psa: Welch P = <0.001, Wilcoxon P = <0.001
- gg2plus: chi-square P = <0.001, Fisher P = <0.001 (expected counts all >= 5, so chi-square)
- family_history_pca: chi-square P = 1, Fisher P = 1; smallest expected count = 3.0

## Self-check answers
1. PSA is right-skewed, so it is tested with the Wilcoxon rank sum and, like every continuous variable in this table, summarized as median (IQR). The urology reporting guidelines prefer median and quartiles to mean and SD (Assel 2019, 4.3).
2. Wilcoxon rank sum compares whole distributions (does one group tend to have larger values); it equals a test of medians only when the two distributions have the same shape.
3. Fisher exact is chosen for a 2x2 table when any expected count is below 5 (here, family history).
4. Running both tests and reporting the smaller P is P-value fishing. Decide the test from the variable type and distribution first.
5. A P value is not the size or importance of a difference; report the summary statistics and an effect estimate with a 95% CI.
6. P values print as <0.001, 0.004, 0.045, 0.13, 0.3, 1 (one significant figure, two near 0.05); never 'P = 0.000' or 'NS' (Assel 2019, 4.1).
7. Prostate volume has 9 missing values, so its row shows N = 231; showing N for missing data is Vickers 2020 table guideline 8.
