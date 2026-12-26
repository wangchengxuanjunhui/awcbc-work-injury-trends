# -*- coding: utf-8 -*-
"""Build Manuscript_en_v3_AJIM.md from v2, fixing gate-B v1 findings.

Edits (all inside existing lines; line count stays 272 so STROBE line anchors hold):
- P0-1: remove the public repository URL (contains the author's user name) from the
  blinded main document Data Availability Statement and point to the separate Title Page.
- P1-1 (partial): explain in Methods why the NWISP published values remain the main series
  and report the sensitivity slopes.
- P1-2: report both the moving-block bootstrap and Newey-West intervals for fatalities in
  Results and Discussion and frame the long-term rise as a point-estimate pattern.
- P1-3: define structural mismatch at first Results use and qualify accepted counts in
  Abstract and Discussion.
- P1-4 (partial): strengthen the count-ratio caveat at the start of Results.
- P1-5: Abstract Results states that accepted fatalities rose in point estimates.
- P1-6: replace "looks more like ... than" with "is consistent with ... rather than".
- P1-7: state low power of convergence tests and note NL/ON definition differences.
- P2: mark beta convergence as exploratory and add a public changelog suggestion.
"""
import hashlib
import io
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

D3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势")
HERE = Path(__file__).resolve().parent
V2 = D3 / "Manuscript_en_v2_AJIM.md"
V3 = D3 / "Manuscript_en_v3_AJIM.md"
META = HERE / "build_manuscript_en_v3_ajim_meta.json"

V2_SHA = "cd481fc8a02ae4f4f0fc91adfc5ea9d4b8f8bac80dc7d154ec81fedd97689f89"

v2_bytes = V2.read_bytes()
v2_sha = hashlib.sha256(v2_bytes).hexdigest()
assert v2_sha == V2_SHA, ("v2 changed", v2_sha)
s = v2_bytes.decode("utf-8")

EDITS = [
    ("L11_methods_trim",
     "This descriptive ecological analysis used publicly available aggregate counts from",
     "This descriptive ecological analysis used public aggregate counts from"),
    ("L11_workbooks_trim",
     "and four 2025 structure workbooks, with log-linear trends",
     "and four 2025 workbooks, with log-linear trends"),
    ("L13_results_point_estimates",
     "whereas accepted fatalities rose from 758 in 1993 to 970 in 2025",
     "whereas accepted fatalities rose in point estimates from 758 in 1993 to 970 in 2025"),
    ("L13_trim_age",
     "In 2025, workers aged 65 years or older accounted",
     "In 2025, those aged 65 years or older accounted"),
    ("L13_trim_years",
     "whereas lost-time claims concentrated at ages 25–29 years (11.91%)",
     "whereas lost-time claims concentrated at ages 25–29 (11.91%)"),
    ("L13_convergence_grammar",
     "No sigma or beta convergence was found.",
     "No sigma or beta convergence was found."),
    ("L13_national_increase_trim",
     "Quebec and Alberta contributed 89.62% of the national increase.",
     "Quebec and Alberta contributed 89.62% of the increase."),
    ("L15_conclusions_accepted_counts",
     "alongside jurisdictional heterogeneity and structural mismatch. Accepted counts are not incidence rates.",
     "alongside jurisdictional heterogeneity and structural mismatch in accepted counts. Accepted counts are not incidence rates."),
    ("L43_main_series_rationale",
     "The 2025 published value was treated as provisional, and the through-2023 subseries served as the main sensitivity to the 2024 breakpoint.",
     "The 2025 published value was treated as provisional, and the through-2023 subseries served as the main sensitivity to the 2024 breakpoint. The main series retains the NWISP published values to preserve a single source definition across the full 44-year window; the KSM-corrected 2024 series and the through-2023 subseries are reported as sensitivity analyses, and the full-period annual change in lost-time claims was −2.05%, −2.12%, and −2.24% for the published, KSM-corrected, and through-2023 series, respectively."),
    ("L59_ratio_caveat",
     "Table 1 and Figure 1 present the national trends and the fatality-to-lost-time-claim count ratio. Accepted lost-time claims fell",
     "Table 1 and Figure 1 present the national trends and the fatality-to-lost-time-claim count ratio; the ratio is reported only as the relative magnitude of two acceptance counts, not as a risk measure. Accepted lost-time claims fell"),
    ("L59_two_intervals",
     "The bootstrap interval for fatalities includes zero, so the statistical robustness of the long-term increase is weaker than that of the decline in lost-time claims.",
     "The pre-specified main interval for fatalities (moving-block bootstrap 95% CI, −0.12% to +1.34%) includes zero, whereas the Newey-West (3-year lag) 95% CI, +0.39% to +1.23% (Table 1), excludes zero; because the moving-block bootstrap was the pre-specified main interval, we treat the long-term rise in accepted fatalities as a point-estimate pattern rather than a confirmed trend."),
    ("L137_beta_exploratory",
     "For beta convergence, the lost-time claim slope was 0.0025",
     "For beta convergence (exploratory, given the small number of jurisdictions), the lost-time claim slope was 0.0025"),
    ("L137_low_power_definition_diff",
     "All three slope intervals include zero, so we found no evidence of absolute convergence.",
     "All three slope intervals include zero, so we found no evidence of absolute convergence; however, the beta samples include only 10 to 11 jurisdictions and the fatality sigma series 9 to 12 per year, so the power to detect convergence is low and the absence of detected convergence cannot rule out true convergence, and definitional differences such as NL and ON not counting permanent disability claims without time loss may affect the dispersion of the sigma series."),
    ("L155_beta_exploratory_note",
     "Beta convergence is a linear regression of log growth on the initial log level;",
     "Beta convergence (exploratory given the small number of jurisdictions) is a linear regression of log growth on the initial log level;"),
    ("L159_mismatch_definition",
     "Table 6 and Figure 3 present the 2025 structural comparison across the four dimensions. The number of fatalities per 10,000 lost-time claims in the text is the count ratio of accepted fatalities to accepted lost-time claims in the same year; the numerator and denominator are again not the same claims.",
     "Table 6 and Figure 3 present the 2025 structural comparison across the four dimensions. Here, structural mismatch refers only to the rank-order inconsistency of the two acceptance count distributions (low overlap of top-five categories and a low or negative Spearman rank correlation) and not to a difference in risk. The number of fatalities per 10,000 lost-time claims in the text is the count ratio of accepted fatalities to accepted lost-time claims in the same year; the numerator and denominator are again not the same claims."),
    ("L182_discussion_intervals",
     "The decline in lost-time claims had an interval that excluded zero, whereas the point-estimate increase in accepted fatalities had an interval that included zero; the statistical robustness of a long-term rise in fatalities is weaker than that of the decline in lost-time claims.",
     "The main moving-block bootstrap interval for the decline in lost-time claims excluded zero, whereas that for the point-estimate increase in accepted fatalities included zero (Newey-West 95% CI, +0.39% to +1.23%); the long-term rise in accepted fatalities is therefore treated as a point-estimate pattern rather than a confirmed trend."),
    ("L182_accepted_count_mismatch",
     "Fourth, fatalities and lost-time claims in 2025 showed structural mismatch across age, event, industry, and occupation;",
     "Fourth, the 2025 accepted-count distributions of fatalities and lost-time claims showed structural mismatch across age, event, industry, and occupation;"),
    ("L200_consistent_with",
     "The exact 2.000-fold relationship for ON and NL in 2024 looks more like a data version, double counting, or definitional adjustment than a change in true risk.",
     "The exact 2.000-fold relationship for ON and NL in 2024 is consistent with a data version, double counting, or definitional adjustment rather than a change in true risk."),
    ("L204_definition_diff_power",
     "so we report only the absence of detected convergence evidence and cannot conclude that convergence does not exist.",
     "so we report only the absence of detected convergence evidence and cannot conclude that convergence does not exist; definitional differences such as NL and ON not counting permanent disability claims without time loss may also affect the dispersion of the sigma series and the interpretation of convergence tests."),
    ("L206_changelog",
     "Data producers should label data versions, revision dates, and jurisdiction-specific counting definitions together;",
     "Data producers should label data versions, revision dates, and jurisdiction-specific counting definitions together and maintain a public changelog of definition changes;"),
    ("L220_blinding_url",
     "The derived panels, analysis plan, analysis scripts, random seeds, result files, figures, and numeric reconciliation files used in this study are publicly available at https://github.com/wangchengxuanjunhui/awcbc-work-injury-trends.",
     "The derived panels, analysis plan, analysis scripts, random seeds, result files, figures, and numeric reconciliation files used in this study are publicly available in a public repository; the repository link is provided on the separate title page to preserve blinding."),
]

new = s
for tag, old, rep in EDITS:
    assert new.count(old) == 1, (tag, "old count", new.count(old))
    new = new.replace(old, rep, 1)


def abstract_counts(text):
    ab = text.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
    lab = len(re.findall(r"[A-Za-z0-9][^\s]*", ab))
    cl = ab
    for x in ["**Background:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
        cl = cl.replace(x, "")
    nol = len(re.findall(r"[A-Za-z0-9][^\s]*", cl))
    return lab, nol


v2_lab, v2_nol = abstract_counts(s)
v3_lab, v3_nol = abstract_counts(new)
assert v3_lab <= 250 and v3_nol <= 250, (v3_lab, v3_nol)

old_lines = s.splitlines()
new_lines = new.splitlines()
assert len(old_lines) == len(new_lines) == 272, (len(old_lines), len(new_lines))
changed = [i + 1 for i, (a, b) in enumerate(zip(old_lines, new_lines)) if a != b]

# blinding guards: no repository URL, user name, author identity or contact in main text
body = new.split("## References", 1)[0]
forbidden = ["github", "wangchengxuanjunhui", "Chengxuan", "Weihua", "Xuzhou", "cumt.edu.cn",
             "China University of Mining", "ORCID", "0009-0002-9609-2968", "School of Safety Engineering"]
leaks = [w for w in forbidden if w.lower() in body.lower()]
assert not leaks, ("blinding leak", leaks)
assert "separate title page" in new_lines[219]
assert "public repository" in new_lines[219]

V3.write_text(new, encoding="utf-8", newline="\n")
b = V3.read_bytes()
meta = {
    "source": str(V2),
    "source_sha256": v2_sha,
    "output": str(V3),
    "output_bytes": len(b),
    "output_sha256": hashlib.sha256(b).hexdigest(),
    "lines": len(new_lines),
    "changed_lines": changed,
    "abstract_words_without_labels_v2": v2_nol,
    "abstract_words_with_labels_v2": v2_lab,
    "abstract_words_without_labels_v3": v3_nol,
    "abstract_words_with_labels_v3": v3_lab,
    "blinding_leaks": leaks,
    "edits_applied": [e[0] for e in EDITS],
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
