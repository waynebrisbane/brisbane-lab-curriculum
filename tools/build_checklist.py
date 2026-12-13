"""Builds the urology statistical reporting checklist and the per-week 'Reporting rules this week' boxes.

Run from the repository root:  python tools/build_checklist.py
Reads tools/reporting_rules.py. Writes _shared/urology-statistical-reporting-checklist.md and _shared/reporting-boxes/wNN.md
"""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reporting_rules import R, GROUPS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
NUM = {i + 1: r for i, r in enumerate(R)}          # rule number -> tuple
GROUP_NAME = dict(GROUPS)

WEEK_ITEM = {
    2: "one of your exploratory figures", 3: "your data-cleaning log and missing-data summary", 4: "your Methods and statistics paragraph",
    5: "your draft Table 1", 6: "your Table 1 with its tests and footnote", 7: "your draft Table 2", 8: "your regression table",
    9: "your Kaplan-Meier figure and its follow-up sentence", 10: "your accuracy figure or table and its Results sentence",
    11: "your 2x2 accuracy table", 13: "your accuracy-study reporting checklist and decision-curve sentence",
    14: "the Results part 1 text and the table it describes", 15: "the Results part 2 text and the main table or figure",
    16: "your Discussion draft", 19: "your abstract", 20: "one figure, its legend and its journal-spec check",
}


def weeks_of(n):
    return NUM[n][4]


def rules_for_week(w):
    return [n for n in NUM if w in NUM[n][4]]


def box_md(w):
    ids = rules_for_week(w)
    if not ids:
        return ""
    lines = ["> **Reporting rules this week** (Assel 2019 and Vickers 2020; full wording in _shared/urology-statistical-reporting-checklist.md)"]
    for n in ids:
        lines.append(f"> - **#{n}** {NUM[n][1]}")
    return "\n".join(lines)


def audit_md(w):
    ids = rules_for_week(w)
    if not ids or w not in WEEK_ITEM:
        return ""
    return (f"**Self-check homework.** Audit {WEEK_ITEM[w]} against rules "
            + ", ".join(f"#{n}" for n in ids)
            + " of the checklist. For each rule write PASS, FIXED (what you changed) or N/A (why). Paste the filled list at the end of your notebook; your mentor reviews it at sign-off.")


def build_checklist():
    out = []
    out.append("# Urology statistical reporting checklist (Brisbane lab)\n")
    out.append("Version 1.0, Dec 12, 2026. Built from the urology journals' reporting guidelines (Assel 2019, Vickers 2020, Vickers 2013). "
               "Every table, figure and Results sentence must pass this checklist before mentor sign-off. "
               "The guidelines themselves say authors may 'break any of the guidelines if it makes scientific sense to do so', "
               "with a clear justification; in this lab, write the justification in the audit.\n")
    out.append("Rule numbers are stable: append new rules at the end of the data file, never renumber. 'Weeks' are the curriculum weeks where the rule is taught and practiced (W5 = Week 5 and so on). "
               "Source keys are defined in the Sources section.\n")
    k = 0
    for gk, gname in GROUPS:
        out.append(f"\n## {gname}\n")
        for n in NUM:
            g, short, full, src, wk = NUM[n]
            if g != gk:
                continue
            out.append(f"**{n}.** **{short}.** {full} — *{src}* — Weeks: {', '.join('W' + str(x) for x in wk)}\n")
    out.append("\n## Rules by week (what the 'Reporting rules this week' box shows)\n")
    out.append("| Week | Rule numbers |\n|---|---|")
    for w in sorted({x for r in R for x in r[4]}):
        out.append(f"| W{w} | {', '.join('#' + str(n) for n in rules_for_week(w))} |")
    out.append("\n## Audit template (paste at the end of the notebook)\n")
    out.append("| Rule # | PASS / FIXED / N/A | What I changed or why N/A |\n|---|---|---|\n| | | |\n")
    out.append("""
## Sources (cite; do not redistribute PDFs in the student library)

- **A19** Assel M, Sjoberg D, Elders A, Wang X, Huo D, Botchway A, et al. Guidelines for Reporting of Statistics for Clinical Research in Urology. Eur Urol 2019;75(3):358-367 (online 2018 Dec 21). doi:10.1016/j.eururo.2018.12.014. Open access author manuscript: https://pmc.ncbi.nlm.nih.gov/articles/PMC6391870/ . Co-published in BJU Int, J Urol and Urology. Rule numbers follow that manuscript.
- **V20** Vickers AJ, Assel MJ, Sjoberg DD, Qin R, Zhao Z, Koyama T, et al. Guidelines for Reporting of Figures and Tables for Clinical Research in Urology. Eur Urol 2020;78:97-109. doi:10.1016/j.eururo.2020.04.048 (co-published: Urology doi:10.1016/j.urology.2020.05.002; J Urol doi:10.1097/JU.0000000000001096; BJU Int doi:10.1111/bju.15102).
- **V13** Vickers AJ. Writing Up Clinical Research: A Statistician's View. J Gen Intern Med 2013;28(9):1127-1129. doi:10.1007/s11606-013-2413-5.
- **F06b** Foote MA. Some Concrete Ideas About Manuscript Abstracts. Chest 2006;129(5):1375-1377.
- **WT** Brisbane lab manuscript template: Methods, Results, and abstract structure used in the writing weeks.
""")
    p = ROOT / "_shared" / "urology-statistical-reporting-checklist.md"
    p.write_text("\n".join(out) + "\n", encoding="utf-8")
    d = ROOT / "_shared" / "reporting-boxes"
    d.mkdir(exist_ok=True)
    for w in sorted({x for r in R for x in r[4]}):
        (d / f"w{w:02d}.md").write_text(box_md(w) + "\n\n" + audit_md(w) + "\n", encoding="utf-8")
    print("rules:", len(R), "| weeks with a box:", sorted({x for r in R for x in r[4]}))


if __name__ == "__main__":
    build_checklist()
