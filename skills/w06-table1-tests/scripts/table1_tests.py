"""Brisbane lab standard script: Table 1 tests (Week 6).

One standard implementation for the whole lab. Everything here runs on SIMULATED data.
Never put patient data in this folder. Run it on your own project data only inside a
UCLA-approved tool (see STUDENT_GUIDE.md, "Guardrails").

Usage:
    from table1_tests import simulate_cohort, table1, compare_continuous, compare_categorical
    python table1_tests.py --make-examples      # rewrites ../examples/ (seeded, reproducible)
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

SEED = 2027
GROUP_COL = "psma_group"
GROUPS = ("PSMA PET positive", "PSMA PET negative")


# ----------------------------------------------------------------------------------
# Simulated teaching data (known answer). Not derived from any real patient.
# ----------------------------------------------------------------------------------
def simulate_cohort(n: int = 240, seed: int = SEED) -> pd.DataFrame:
    """Simulated prostate cohort for teaching. Planted truth (seed-independent in design):

    - age: roughly normal, tiny real shift (about 1 year) -> Welch t-test is appropriate
    - psa: right-skewed (log-normal), real shift in the PSMA-positive group -> Wilcoxon
    - prostate_volume_ml: roughly normal, no real difference -> t-test; 9 values deliberately missing
    - pirads: ordinal 2-5, higher in the PSMA-positive group -> Wilcoxon (ordinal)
    - gg2plus: binary, much more common in the PSMA-positive group -> chi-square
    - prior_negative_biopsy: binary, similar in both groups -> chi-square
    - family_history_pca: binary and RARE (about 2.5 percent) -> small expected counts -> Fisher
    """
    rng = np.random.default_rng(seed)
    pos = rng.random(n) < 0.5
    group = np.where(pos, GROUPS[0], GROUPS[1])
    age = rng.normal(np.where(pos, 66.0, 65.0), 7.0).round(0)
    psa = np.exp(rng.normal(np.where(pos, np.log(7.5), np.log(5.2)), 0.55)).round(1)
    vol = rng.normal(52.0, 15.0, n).clip(15, 150).round(0)
    pirads = np.where(
        pos,
        rng.choice([2, 3, 4, 5], size=n, p=[0.10, 0.25, 0.40, 0.25]),
        rng.choice([2, 3, 4, 5], size=n, p=[0.35, 0.35, 0.22, 0.08]),
    )
    gg2 = (rng.random(n) < np.where(pos, 0.55, 0.20)).astype(int)
    prior = (rng.random(n) < 0.30).astype(int)
    fam = (rng.random(n) < 0.025).astype(int)
    vol = vol.astype(float)
    vol[rng.choice(n, size=9, replace=False)] = np.nan   # a few missing values, to practice reporting N (Vickers 2020, table guideline 8)
    return pd.DataFrame(
        {
            "study_id": [f"S{i:03d}" for i in range(1, n + 1)],
            GROUP_COL: group,
            "age": age,
            "psa": psa,
            "prostate_volume_ml": vol,
            "pirads": pirads,
            "gg2plus": gg2,
            "prior_negative_biopsy": prior,
            "family_history_pca": fam,
        }
    )


# ----------------------------------------------------------------------------------
# Formatting helpers
# ----------------------------------------------------------------------------------
def format_p(p: float) -> str:
    """P value to the precision the urology reporting guidelines ask for (Assel et al., Eur Urol 2019, guideline 4.1).

    One significant figure unless the P value is close to 0.05, where two are used. Very small values are '<0.001'.
    Never 'P = 0', never 'NS'. A P value can be 1. The paper's own examples: <0.001, 0.004, 0.045, 0.13, 0.3, 1.
    Lab reading of 'close to 0.05' (Wayne to confirm): 0.04 up to 0.2 gets two significant figures.
    """
    if p is None or np.isnan(p):
        return "NA"
    if p < 0.001:
        return "<0.001"
    if p >= 0.995:
        return "1"
    if 0.04 <= p < 0.2:
        return f"{p:.2g}"
    return f"{p:.1g}"


def format_pct(x: float) -> str:
    """Percentage to two significant figures, no decimals at 100% (Assel et al. 2019, guideline 4.1): 75%, 3.4%, 0.13%."""
    if x >= 99.5:
        return "100%"
    if x >= 10:
        return f"{x:.0f}%"
    if x >= 1:
        return f"{x:.1f}%"
    if x > 0:
        return f"{x:.2g}%"
    return "0%"


def _decimals(x: pd.Series) -> int:
    """Whole numbers stay whole (age 65, not 65.4); otherwise one decimal. No more than three significant figures."""
    return 0 if np.allclose(x, np.round(x)) else 1


def _groups(df: pd.DataFrame, group: str):
    """Two group labels in a fixed order: the lab's GROUPS order if present, else alphabetical."""
    g = list(pd.unique(df[group].dropna()))
    if len(g) != 2:
        raise ValueError(f"Expected exactly 2 groups in {group!r}, found {g}")
    return list(GROUPS) if set(g) == set(GROUPS) else sorted(g)


def _split(df: pd.DataFrame, var: str, group: str):
    g = _groups(df, group)
    a = df.loc[df[group] == g[0], var].dropna().astype(float)
    b = df.loc[df[group] == g[1], var].dropna().astype(float)
    return g, a, b


# ----------------------------------------------------------------------------------
# Continuous and ordinal variables: Welch t-test or Wilcoxon rank sum
# ----------------------------------------------------------------------------------
def choose_continuous_test(a: pd.Series, b: pd.Series, ordinal: bool = False, skew_limit: float = 1.0, min_n: int = 30):
    """Decide BEFORE looking at P. Rule of thumb used by the lab (a guide, not a law):

    Wilcoxon rank sum if the variable is ordinal, a group has fewer than min_n values,
    or either group is clearly skewed (|skewness| > skew_limit). Otherwise Welch t-test.

    Skewness here is a DESCRIPTION of the histogram you looked at in Step 2, not a hypothesis test. Do not run a
    Shapiro-Wilk or similar test to choose the analysis (Assel et al. 2019, guideline 3.9): follow a prespecified plan.
    """
    if ordinal:
        return "Wilcoxon rank sum", "ordinal variable"
    if min(len(a), len(b)) < min_n:
        return "Wilcoxon rank sum", f"small group (n < {min_n})"
    sk = max(abs(stats.skew(a)), abs(stats.skew(b)))
    if sk > skew_limit:
        return "Wilcoxon rank sum", f"skewed (|skewness| = {sk:.2f})"
    return "Welch t-test", f"roughly symmetric (|skewness| = {sk:.2f}), adequate n"


def _mean_sd(x):
    d = _decimals(x)
    return f"{x.mean():.{d}f} ({x.std(ddof=1):.{d}f})"


def _median_iqr(x):
    """median (Q1, Q3) with the data's own precision. Two numbers for the IQR, not a range, per Vickers et al. 2020 (table 3)."""
    d = _decimals(x)
    q1, q3 = np.percentile(x, [25, 75])
    return f"{np.median(x):.{d}f} ({q1:.{d}f}, {q3:.{d}f})"


def compare_continuous(df, var, group=GROUP_COL, ordinal=False, teaching_both=False, describe="median"):
    """Compare a continuous or ordinal variable between two groups with ONE pre-chosen test.

    describe="median" (default, urology guideline 4.3) shows median (Q1, Q3) in the table whichever test is used;
    describe="mean" shows mean (SD) for teaching and for journals that ask for it. The test choice does not depend on it.
    """
    g, a, b = _split(df, var, group)
    test, why = choose_continuous_test(a, b, ordinal=ordinal)
    if test == "Welch t-test":
        res = stats.ttest_ind(a, b, equal_var=False)
        ci = res.confidence_interval()
        p = float(res.pvalue)
        summary = (_mean_sd(a), _mean_sd(b)) if describe == "mean" else (_median_iqr(a), _median_iqr(b))
        stat_label = "mean (SD)" if describe == "mean" else "median (IQR)"
        effect = f"mean difference {a.mean() - b.mean():.1f} (95% CI {ci.low:.1f} to {ci.high:.1f})"
    else:
        res = stats.mannwhitneyu(a, b, alternative="two-sided", method="auto")
        p = float(res.pvalue)
        summary = (_median_iqr(a), _median_iqr(b))
        stat_label = "median (IQR)"
        # probability that a random value from group 1 exceeds one from group 2 (ties count half)
        prob_sup = float(res.statistic) / (len(a) * len(b))
        effect = f"P(a value in the first group is larger) = {prob_sup:.2f}"
    out = {
        "variable": var,
        "groups": g,
        "n": (len(a), len(b)),
        "summary_statistic": stat_label,
        "summary": summary,
        "test": test,
        "why": why,
        "p": p,
        "p_text": format_p(p),
        "effect": effect,
    }
    if teaching_both:  # TEACHING DATA ONLY. Never run both and report the smaller P.
        out["p_welch"] = float(stats.ttest_ind(a, b, equal_var=False).pvalue)
        out["p_wilcoxon"] = float(stats.mannwhitneyu(a, b, alternative="two-sided", method="auto").pvalue)
    return out


# ----------------------------------------------------------------------------------
# Categorical variables: Pearson chi-square or Fisher exact
# ----------------------------------------------------------------------------------
def expected_counts(table: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame(stats.contingency.expected_freq(table.values), index=table.index, columns=table.columns)


def choose_categorical_test(table: pd.DataFrame):
    """Fisher exact for a 2x2 table with any expected count below 5; otherwise Pearson chi-square
    (no continuity correction). For larger tables with many small expected counts, collapse
    categories or use an exact test in R; scipy has no r x c exact test."""
    exp = expected_counts(table)
    small = float(exp.values.min())
    is_2x2 = table.shape == (2, 2)
    if is_2x2 and small < 5:
        return "Fisher exact", f"smallest expected count = {small:.1f} (< 5)"
    if (not is_2x2) and ((exp.values < 5).mean() > 0.20 or small < 1):
        return "Pearson chi-square (WARNING: sparse table)", "more than 20 percent of cells expected < 5: collapse categories or use an exact test"
    return "Pearson chi-square", f"smallest expected count = {small:.1f} (>= 5)"


def compare_categorical(df, var, group=GROUP_COL, teaching_both=False):
    """Compare a 0/1 variable between two groups with ONE pre-chosen test."""
    g = _groups(df, group)
    table = pd.crosstab(df[group], df[var]).reindex(index=g, columns=[0, 1], fill_value=0)
    test, why = choose_categorical_test(table)
    if test.startswith("Fisher"):
        odds, p = stats.fisher_exact(table.values)
    else:
        chi2, p, _, _ = stats.chi2_contingency(table.values, correction=False)
        a, b = table.loc[g[0]], table.loc[g[1]]
        odds = (a[1] * b[0]) / (a[0] * b[1]) if a[0] * b[1] > 0 else np.nan
    n = table.sum(axis=1)
    summary = tuple(f"{int(table.loc[k, 1])} ({format_pct(100 * table.loc[k, 1] / n[k])})" for k in g)
    out = {
        "variable": var,
        "groups": g,
        "n": tuple(int(n[k]) for k in g),
        "summary_statistic": "n (%)",
        "summary": summary,
        "test": test,
        "why": why,
        "p": float(p),
        "p_text": format_p(float(p)),
        "effect": f"unadjusted odds ratio {odds:.2f}",
        "table": table,
        "expected": expected_counts(table).round(1),
    }
    if teaching_both:  # TEACHING DATA ONLY
        out["p_chisq"] = float(stats.chi2_contingency(table.values, correction=False)[1])
        out["p_fisher"] = float(stats.fisher_exact(table.values)[1])
    return out


# ----------------------------------------------------------------------------------
# Table 1
# ----------------------------------------------------------------------------------
def table1(df: pd.DataFrame, group: str, specs: list[tuple[str, str, str]]) -> pd.DataFrame:
    """Build a Table 1 with ONE pre-specified test per row.

    specs: list of (variable, kind, label) with kind in {"continuous", "ordinal", "binary"}.
    Decide the kinds BEFORE looking at P values. The test is chosen by the rules above.
    """
    g = _groups(df, group)
    n = {k: int((df[group] == k).sum()) for k in g}
    rows = []
    for var, kind, label in specs:
        if kind in ("continuous", "ordinal"):
            r = compare_continuous(df, var, group, ordinal=(kind == "ordinal"))
        elif kind == "binary":
            r = compare_categorical(df, var, group)
        else:
            raise ValueError(f"Unknown kind {kind!r}")
        n_obs = int(df[var].notna().sum())
        n_label = f", N = {n_obs}" if n_obs < len(df) else ""     # show N when data are missing (Vickers 2020, table guideline 8)
        rows.append(
            {
                "Variable": f"{label}, {r['summary_statistic']}{n_label}",
                f"{g[0]} (n={n[g[0]]})": r["summary"][0],
                f"{g[1]} (n={n[g[1]]})": r["summary"][1],
                "Test": r["test"],
                "P": r["p_text"],
            }
        )
    return pd.DataFrame(rows)


def footnote(t1: pd.DataFrame) -> str:
    """Table footnote that names the tests used (Vickers et al. 2020, table guideline 9: say so when the statistic or
    test changes within a table) and warns that several P values were computed (Assel et al. 2019, guideline 3.5)."""
    tests = list(dict.fromkeys(t1["Test"]))
    return (
        "Values are median (IQR, the 25th and 75th percentiles) or n (%); N is shown where data are missing. "
        "P values are from " + ", ".join(tests)
        + ", each chosen by variable type and distribution before analysis, so the test varies by row. "
        "P values are not adjusted for multiple testing."
    )


def audit_table1(t1: pd.DataFrame) -> pd.DataFrame:
    """Quick automatic lint of a Table 1 against the formatting rules a script can see. It does NOT replace the
    reading of the full checklist (_shared/urology-statistical-reporting-checklist.md); it catches the usual slips."""
    import re
    checks = []
    p_ok = t1["P"].map(lambda v: bool(re.fullmatch(r"<0\.001|1|0\.\d{1,3}", str(v))) and str(v) not in {"0", "0.0", "0.00", "0.000", "NS"})
    checks.append(("P column has no 'NS', no 0, '<0.001' for very small", bool(p_ok.all())))
    def _sig(v):
        v = str(v)
        return 0 if v.startswith("<") or v == "1" else len(v.split(".")[-1].lstrip("0"))
    checks.append(("P values have at most 2 significant figures (A19 4.1)", bool(t1["P"].map(_sig).le(2).all())))
    checks.append(("a row label names its statistic: 'median (IQR)' or 'n (%)'", bool(t1["Variable"].str.contains(r"median \(IQR\)|n \(%\)").all())))
    checks.append(("no mean (SD) mixed with medians in one table (or it is footnoted)", not t1["Variable"].str.contains(r"mean \(SD\)").any()))
    checks.append(("group sizes are in the column headers", all("n=" in c for c in t1.columns if "(" in c)))
    checks.append(("no plus-minus sign", not t1.astype(str).apply(lambda col: col.str.contains("±")).any().any()))
    out = pd.DataFrame(checks, columns=["Check", "Pass"])
    out["Pass"] = out["Pass"].map({True: "PASS", False: "FIX"})
    return out


DEFAULT_SPECS = [
    ("age", "continuous", "Age, years"),
    ("psa", "continuous", "PSA, ng/mL"),
    ("prostate_volume_ml", "continuous", "Prostate volume, mL"),
    ("pirads", "ordinal", "PI-RADS category"),
    ("gg2plus", "binary", "Grade Group 2 or higher"),
    ("prior_negative_biopsy", "binary", "Prior negative biopsy"),
    ("family_history_pca", "binary", "Family history of prostate cancer"),
]


# ----------------------------------------------------------------------------------
# Examples folder generator
# ----------------------------------------------------------------------------------
def make_examples(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    df = simulate_cohort()
    df.to_csv(folder / "sim_cohort.csv", index=False)
    t1 = table1(df, GROUP_COL, DEFAULT_SPECS)
    age = compare_continuous(df, "age", teaching_both=True)
    psa = compare_continuous(df, "psa", teaching_both=True)
    fam = compare_categorical(df, "family_history_pca", teaching_both=True)
    gg = compare_categorical(df, "gg2plus", teaching_both=True)
    # Guard: the planted truth must hold, otherwise the answer key below would be wrong.
    assert age["test"] == "Welch t-test" and psa["test"] == "Wilcoxon rank sum"
    assert gg["test"] == "Pearson chi-square" and fam["test"] == "Fisher exact", "planted truth failed; change the seed or prevalence"
    lines = [
        "# Week 6 answer key (instructor copy)",
        "",
        f"Simulated cohort: n={len(df)}, seed={SEED}. Regenerate with: python scripts/table1_tests.py --make-examples",
        "",
        "## Planted truth",
        "- age: about normal, 1-year real shift -> Welch t-test; PSA: log-normal skew, real shift -> Wilcoxon rank sum;",
        "  PI-RADS: ordinal -> Wilcoxon; Grade Group 2+: common, large difference -> chi-square;",
        "  family history: rare (about 2.5 percent) -> small expected counts -> Fisher exact.",
        "",
        "## Expected Table 1 (one test per row)",
        "",
        t1.to_markdown(index=False) if hasattr(t1, "to_markdown") else t1.to_string(index=False),
        "",
        "## Teaching comparison (both tests, teaching data only; never report both)",
        f"- age: Welch P = {format_p(age['p_welch'])}, Wilcoxon P = {format_p(age['p_wilcoxon'])}",
        f"- psa: Welch P = {format_p(psa['p_welch'])}, Wilcoxon P = {format_p(psa['p_wilcoxon'])}",
        f"- gg2plus: chi-square P = {format_p(gg['p_chisq'])}, Fisher P = {format_p(gg['p_fisher'])} (expected counts all >= 5, so chi-square)",
        f"- family_history_pca: chi-square P = {format_p(fam['p_chisq'])}, Fisher P = {format_p(fam['p_fisher'])}; smallest expected count = {fam['expected'].values.min():.1f}",
        "",
        "## Self-check answers",
        "1. PSA is right-skewed, so it is tested with the Wilcoxon rank sum and, like every continuous variable in this table, summarized as median (IQR). The urology reporting guidelines prefer median and quartiles to mean and SD (Assel 2019, 4.3).",
        "2. Wilcoxon rank sum compares whole distributions (does one group tend to have larger values); it equals a test of medians only when the two distributions have the same shape.",
        "3. Fisher exact is chosen for a 2x2 table when any expected count is below 5 (here, family history).",
        "4. Running both tests and reporting the smaller P is P-value fishing. Decide the test from the variable type and distribution first.",
        "5. A P value is not the size or importance of a difference; report the summary statistics and an effect estimate with a 95% CI.",
        "6. P values print as <0.001, 0.004, 0.045, 0.13, 0.3, 1 (one significant figure, two near 0.05); never 'P = 0.000' or 'NS' (Assel 2019, 4.1).",
        "7. Prostate volume has 9 missing values, so its row shows N = 231; showing N for missing data is Vickers 2020 table guideline 8.",
    ]
    (folder / "answer_key.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if "--make-examples" in sys.argv:
        make_examples(Path(__file__).resolve().parent.parent / "examples")
        print("examples written")
    else:
        print(__doc__)
