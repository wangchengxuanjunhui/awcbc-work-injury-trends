# -*- coding: utf-8 -*-
"""Build Manuscript_en_v4.1_HealthReports.md from v4 (R-04 U4 v4.1, Health Reports Methodological Insights).

v4.1 implements the Gate B v4 re-review accepted items:
  - safe compression of ~100 words (main text + What this paper adds box <= ~3,400 words;
    main text in the 3,200-3,340 range)
  - P2 fixes: EV2 multiples from unrounded values; KSM rates wording "with data in 2024";
    EV1 Pearson+Spearman in Methods and KSM-corrected 2024 in Results; implied residual
    phrasing for PE and YT; concentration endpoint years (1982, 2025); fatality sigma
    95% CI; drop hanging inactivity-rate variable from Methods; passive voice for the
    four active sentences.
  - sync Supplementary Tables S2-S5 companion pointers to v4.1 filename and SHA-256.
Writes Manuscript_en_v4.1_HealthReports.md, updates S2-S5 headers, writes meta JSON.
"""
import hashlib
import io
import json
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = BASE / "阶段3-AWCBC索赔死亡趋势"
SRC = BASE / "_src" / "round015_awcbc" / "retreat_r04"

V4 = D3 / "Manuscript_en_v4_HealthReports.md"
OUT = D3 / "Manuscript_en_v4.1_HealthReports.md"
S2 = D3 / "Supplementary_Table_S2_HealthReports.md"
S3 = D3 / "Supplementary_Table_S3_HealthReports.md"
S4 = D3 / "Supplementary_Table_S4_HealthReports.md"
S5 = D3 / "Supplementary_Table_S5_HealthReports.md"
META = SRC / "build_en_v4_1_healthreports_meta.json"

V4_SHA = "a60fe674c7bf60feab070f6ac8df97db5b6b896603ddebcecbedadb5619927db"

text = V4.read_text(encoding="utf-8").replace("\r\n", "\n")
assert hashlib.sha256(V4.read_bytes()).hexdigest() == V4_SHA, "v4 SHA mismatch"

# (old, new, expected hits)
REPS = [
    # header
    ("> English manuscript v4 (Health Reports, Methodological Insights; U4 gate revisions after v3)",
     "> English manuscript v4.1 (Health Reports, Methodological Insights; U4 gate revisions, v4.1 compression and P2 fixes after Gate B v4 re-review)", 1),
    # Intro P1 compression
    ("These four-decade, jurisdiction-wide series are a rare administrative record, but what they can measure depends on reporting definitions, acceptance practices, data versions and suppression rules that are seldom audited together.",
     "What these four-decade series can measure depends on reporting definitions, acceptance practices, data versions and suppression rules that are seldom audited together.", 1),
    # Intro P2 compression
    ("low compensation rates and productivity losses for occupational cancer,<sup>8,9</sup>",
     "occupational cancer compensation and productivity losses,<sup>8,9</sup>", 1),
    ("Canadian studies have documented occupational and sex differences in active commuting<sup>12</sup> and suicide mortality by occupation and industry.<sup>13</sup>",
     "Occupational and sex differences in active commuting<sup>12</sup> and suicide mortality by occupation and industry<sup>13</sup> have been documented.", 1),
    # Intro P3 compression + passive
    ("This audit addresses national trends and jurisdictional divergence, the 2024 cross-source difference and anomalous values, the 2025 four-dimension structure, and independent benchmark corroboration. It is reported according to the Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement.<sup>14</sup>",
     "National trends and jurisdictional divergence, the 2024 cross-source difference and anomalous values, the 2025 four-dimension structure, and independent benchmark corroboration are addressed. Reporting follows the Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement.<sup>14</sup>", 1),
    # D&M definitions: remove NL/ON clause (retained in Limitations)
    ("Jurisdictions differ in coverage, legislation and exempt industries, NL and ON exclude permanent disability claims without time loss, and historical data may be restated.",
     "Jurisdictions differ in coverage, legislation and exempt industries, and historical data may be restated.", 1),
    # D&M structure methods: drop cross-ranks; compress single-year justification
    ("count ratios per 10,000, Spearman correlations (all and excluding unclassified), top-five overlaps and cross-ranks were reported.",
     "count ratios per 10,000, Spearman correlations (all and excluding unclassified), and top-five overlaps were reported.", 1),
    ("Because 2025 is the only year with the workbooks, the structure analysis is a single-year cross-section.",
     "With 2025 the only workbook year, the structure analysis is a single-year cross-section.", 1),
    # D&M external comparisons: drop inactivity rate; Pearson and Spearman
    ("(days lost per worker and inactivity rate for illness or disability; 10 provinces, territories not covered)",
     "(days lost per worker for illness or disability; 10 provinces, territories not covered)", 1),
    ("were compared with LFS absence changes (windows ending in 2023, 2024 using published values, and 2025 as sensitivity analyses) by Spearman correlation",
     "were compared with LFS absence changes (windows ending in 2023, 2024 using published values, and 2025 as sensitivity analyses) using Pearson and Spearman correlations", 1),
    # D&M boundary: passive voice + minor compression
    ("This study is a descriptive ecological analysis of publicly available aggregate administrative statistics, reported according to the STROBE statement.<sup>14</sup>",
     "A descriptive ecological analysis was conducted using publicly available aggregate administrative statistics, reported according to the STROBE statement.<sup>14</sup>", 1),
    ("Data versions, X suppression, the 2024 cross-source difference and breakpoints are disclosed in Results and Discussion.",
     "Data versions, X suppression, the 2024 difference and breakpoints are disclosed in Results and Discussion.", 1),
    # Results national trends: remove duplicated ratio label sentence
    ("National trends and the fatality-to-lost-time-claim count ratio are shown in Table 1 and Figure 1. The ratio is an administrative ratio, not a risk measure. Accepted lost-time claims fell",
     "National trends and the fatality-to-lost-time-claim count ratio are shown in Table 1 and Figure 1. Accepted lost-time claims fell", 1),
    # Results sensitivity: minor compression
    ("The 2025 values were treated as provisional, with the through-2023 subseries the main sensitivity (lost-time claim annual change −2.24%; fatality +0.86%, same direction).",
     "The 2025 values were provisional, with the through-2023 subseries the main sensitivity (lost-time claim annual change −2.24%; fatality +0.86%).", 1),
    # Results jurisdictions: implied residual for PE and YT
    ("the other eight comparable jurisdictions +14, and the non-comparable PE and YT +8.",
     "the other eight comparable jurisdictions +14, and an implied residual of +8 for the non-comparable PE and YT.", 1),
    # Results convergence: fatality sigma CI; concentration endpoint years
    ("Fatality sigma rose from 1.231 in 1993–1995 to 1.422 in 2023–2025 (slope +0.00313).",
     "Fatality sigma rose from 1.231 in 1993–1995 to 1.422 in 2023–2025 (slope +0.00313; 95% CI, −0.00435 to +0.00605).", 1),
    ("The top-three share changed from 76.8% to 76.1% and the HHI from 0.2300 to 0.2119.",
     "Between 1982 and 2025, the top-three share changed from 76.8% to 76.1% and the HHI from 0.2300 to 0.2119.", 1),
    # Results external: KSM-corrected 2024 claims for EV1; EV2 multiples from unrounded values
    ("whereas accepted lost-time claims fell in 5 of 10 (median −1.11%), with no positive provincial correlation",
     "whereas accepted lost-time claims (KSM-corrected 2024) fell in 5 of 10 (median −1.11%), with no positive provincial correlation", 1),
    ("1.47 and 1.86 times LFS employment (8.15 million and 0.25 million); the KSM-corrected counts imply 5.98 million and 0.23 million.",
     "1.47 and 1.86 times LFS employment (8.15 million and 0.25 million; multiples calculated from unrounded values); the KSM-corrected counts imply 5.98 million and 0.23 million.", 1),
    # Discussion opening: passive voice; KSM rates with data in 2024; compressed 2024 sentence
    ("This audit examined two official acceptance-count series from 12 Canadian jurisdictions.",
     "Two official acceptance-count series from 12 Canadian jurisdictions were examined.", 1),
    ("In 2024, NWISP lost-time claims exceeded KSM by exact two-fold values for two jurisdictions plus one jurisdiction's count, and the jumps did not continue in 2025.",
     "The 2024 cross-source difference closed exactly by jurisdiction, and the jumps did not continue in 2025.", 1),
    ("KSM rates declined in every jurisdiction in 2024 while two published NWISP counts rose sharply.",
     "KSM rates declined in every jurisdiction with data in 2024 while two published NWISP counts rose sharply.", 1),
    # Discussion previous work: merge, compress refs 12/13, passive "is added"
    ("These findings are consistent with previous work. Canadian studies have reported an ageing profile",
     "Previous Canadian studies have reported an ageing profile", 1),
    ("Occupational and sex differences in health behaviours<sup>12</sup> and suicide mortality by occupation and industry<sup>13</sup> show that worker health differs across occupational groups, and work precarity is associated with health among long-term care workers.<sup>17</sup> This audit adds an aligned, jurisdiction-by-jurisdiction account of what the two series can and cannot support.",
     "Worker health also differs across occupational groups,<sup>12,13</sup> and work precarity is associated with health among long-term care workers.<sup>17</sup> An aligned, jurisdiction-by-jurisdiction account of what the two series can and cannot support is added.", 1),
    # Discussion competing explanations: merge second/heterogeneity
    ("Second, changes in coverage, exempt industries, acceptance thresholds or claiming behaviour may explain part of the divergence. The wide heterogeneity is compatible with institutional and definitional explanations.",
     "Second, changes in coverage, exempt industries, acceptance thresholds or claiming behaviour, consistent with institutional and definitional explanations, may explain part of the wide heterogeneity.", 1),
    # Discussion implications: delete filler sentence
    ("breakpoints and data versions. The two series count different things. The approach used here",
     "breakpoints and data versions. The approach used here", 1),
]

# second-round trims to bring main + box <=3,400 words
REPS_EXTRA = [
    ("Reporting definitions can dominate apparent trends,<sup>3</sup> so the boundaries of a claims definition need to be explicit.",
     "Reporting definitions can dominate apparent trends,<sup>3</sup> so claim definitions need explicit boundaries.", 1),
    ("KSM values reproduced in Table 2 (page 16) of the 2026 report by Tucker and Keefe were used for the 2024 cross-source check and sensitivity analyses, not as the baseline series: 267,199 national lost-time claims and 1,042 accepted fatalities (381 injury deaths and 661 occupational disease deaths), with Yukon 2024 data unavailable.<sup>2</sup>",
     "KSM values reproduced in Table 2 (page 16) of the report by Tucker and Keefe<sup>2</sup> were used for the 2024 cross-source check and sensitivity analyses, not as the baseline series: 267,199 national lost-time claims and 1,042 accepted fatalities (381 injury deaths and 661 occupational disease deaths), with Yukon 2024 unavailable.", 1),
    ("Taken together, the two series record different aspects of the compensation acceptance process and are not interchangeable indicators of injury risk.",
     "The two series record different aspects of compensation acceptance and are not interchangeable indicators of injury risk.", 1),
    ("The fatality-to-lost-time-claim ratio was defined as accepted fatalities divided by accepted lost-time claims in the same year, multiplied by 10,000.",
     "The fatality-to-lost-time-claim ratio was accepted fatalities divided by accepted lost-time claims in the same year, multiplied by 10,000.", 1),
    ("It does not estimate individual risk, identify causal effects, or interpret changes in accepted counts as changes in true risk.",
     "It does not estimate individual risk, identify causal effects, or interpret accepted-count changes as true risk changes.", 1),
    ("although the two components cannot be separated in NWISP. Reporting definitions have been shown to affect apparent trends.<sup>3</sup> Worker health",
     "although the two components cannot be separated in NWISP. Worker health", 1),
]

for old, new, exp in REPS + REPS_EXTRA:
    c = text.count(old)
    assert c == exp, f"hit count {c} != {exp} for: {old[:80]!r}"
    text = text.replace(old, new, 1)

OUT.write_text(text, encoding="utf-8", newline="\n")
sha_new = hashlib.sha256(OUT.read_bytes()).hexdigest()

# ---- sync S2-S5 companion pointers ----
old_ptr = "**Companion manuscript:** `Manuscript_en_v4_HealthReports.md` (Health Reports, Methodological Insights; R-04 U4 v4; SHA-256 `" + V4_SHA + "`)."
new_ptr = "**Companion manuscript:** `Manuscript_en_v4.1_HealthReports.md` (Health Reports, Methodological Insights; R-04 U4 v4.1; SHA-256 `" + sha_new + "`)."
ptr_re = re.compile(r"\*\*Companion manuscript:\*\* `Manuscript_en_v4(?:\.1)?_HealthReports\.md` \(Health Reports, Methodological Insights; R-04 U4 v4(?:\.1)?; SHA-256 `[0-9a-f]{64}`\)\.")
sup_meta = {}
for p in (S2, S3, S4, S5):
    s = p.read_text(encoding="utf-8")
    assert len(ptr_re.findall(s)) == 1, f"companion pointer not found once in {p.name}"
    s2 = ptr_re.sub(new_ptr, s, count=1)
    assert old_ptr not in s2
    p.write_text(s2, encoding="utf-8")
    sup_meta[p.name] = {"bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}

# ---- word counts ----
def cw(t):
    t = re.sub(r"<sup>[^<]+</sup>", " 1 ", t)
    return len(re.findall(r"[A-Za-z0-9][^\s]*", t))


ab = text.split("## Abstract\n\n", 1)[1].split("\n\n**Keywords:**", 1)[0]
labs = ["**Background:**", "**Data and methods:**", "**Results:**", "**Interpretation:**"]
ab_clean = ab
for l in labs:
    ab_clean = ab_clean.replace(l, "")
wta = text.split("## What this paper adds", 1)[1].split("## Introduction", 1)[0]
main = text.split("## Introduction", 1)[1].split("## Data Availability Statement", 1)[0]
kept = []
for l in main.splitlines():
    s = l.strip()
    if not s or s.startswith("#") or s.startswith("|") or s.startswith("Note:"):
        continue
    if re.match(r"^Table \d+ [A-Z]", s):
        continue
    kept.append(s)
main_words = cw(" ".join(kept))
wta_words = cw(wta)
meta = {
    "output": str(OUT),
    "output_bytes": OUT.stat().st_size,
    "output_sha256": sha_new,
    "source_v4_sha256": V4_SHA,
    "lines": len(text.splitlines()),
    "chars_lf": len(text),
    "abstract_words_without_labels": cw(ab_clean),
    "abstract_words_with_labels": cw(ab),
    "main_text_words": main_words,
    "what_this_paper_adds_words": wta_words,
    "main_plus_box_words": main_words + wta_words,
    "main_tables": len(re.findall(r"^Table \d+ [A-Z]", text, flags=re.M)),
    "figures": len(re.findall(r"^\*\*Figure \d\*\*", text, flags=re.M)),
    "references": len([l for l in text.split("## References", 1)[1].split("## Figure Legends", 1)[0].splitlines() if re.match(r"^\d+\.\s", l.strip())]),
    "supplementary_pointers": sup_meta,
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
