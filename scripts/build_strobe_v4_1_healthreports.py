# -*- coding: utf-8 -*-
"""Build STROBE_checklist_v4.1_HealthReports.md and verify line anchors against
Manuscript_en_v4.1_HealthReports.md (Health Reports, Methodological Insights)."""
import hashlib
import io
import json
import re
import sys

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势"
MANU = BASE + r"\Manuscript_en_v4.1_HealthReports.md"
OUT = BASE + r"\STROBE_checklist_v4.1_HealthReports.md"
RES = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round015_awcbc\retreat_r04\build_strobe_v4_1_healthreports_result.json"

checks = []
fails = []


def check(cond, msg):
    checks.append({"name": msg, "pass": bool(cond)})
    if not cond:
        fails.append(msg)


raw = open(MANU, "rb").read()
text = raw.replace(b"\r\n", b"\n").decode("utf-8")
lines = text.splitlines()
sha = hashlib.sha256(raw).hexdigest()
check(sha == "5171907856628aabe9016fcc93ab0c1daf79550e09a6fe0288aff13d17b44daa",
      "manuscript SHA-256 is the frozen v4.1 value")
check(len(raw) == 37048, f"manuscript bytes {len(raw)} == 37048")
check(len(lines) == 194, f"manuscript line count {len(lines)} == 194")

# Abstract word counts and structural counts
abs_lines = [lines[8], lines[10], lines[12], lines[14]]
check(abs_lines[0].startswith("**Background:**") and abs_lines[1].startswith("**Data and methods:**")
      and abs_lines[2].startswith("**Results:**") and abs_lines[3].startswith("**Interpretation:**"),
      "abstract uses the four Health Reports headings: Background, Data and methods, Results, Interpretation")
abs_with_labels = sum(len(l.split()) for l in abs_lines)
abs_without_labels = sum(len(re.sub(r"\*\*.*?\*\*", "", l).split()) for l in abs_lines)
check(abs_without_labels == 238, f"abstract words without labels {abs_without_labels} == 238")
check(abs_with_labels == 244, f"abstract words with labels {abs_with_labels} == 244")
kw = [k.strip() for k in lines[16].split(":", 1)[1].split(";") if k.strip()]
check(len(kw) == 7, f"keyword count {len(kw)} == 7")
refs = [l for l in lines[153:187] if re.match(r"^\d+\. ", l)]
check(len(refs) == 17, f"reference count {len(refs)} == 17")
for k, r in enumerate(refs, 1):
    check(r.startswith(f"{k}. "), f"reference numbering {k}")
check(refs[13].startswith("14. von Elm E") and "STROBE" in refs[13],
      "reference 14 is the STROBE statement")
hr_refs = [r for r in refs if "Health Rep" in r]
check(len(hr_refs) == 3, f"Health Reports self-citations {len(hr_refs)} == 3")
tables = [i + 1 for i, l in enumerate(lines) if re.match(r"^Table \d+ ", l) and not l.endswith(".")]
figs = [i + 1 for i, l in enumerate(lines) if l.startswith("**Figure ")]
check(tables == [62, 76, 97, 119], f"table caption lines {tables}")
check(figs == [190, 192, 194], f"figure legend lines {figs}")
check(lines[0].startswith("> English manuscript v4.1 (Health Reports, Methodological Insights"),
      "header names the Health Reports v4.1 version")
check(lines[2].startswith("# Measuring work-related injury through workers' compensation counts: a methodological audit"),
      "title identifies a methodological audit")


def count_words(t):
    t = re.sub(r"<sup>[^<]+</sup>", " 1 ", t)
    return len(re.findall(r"[A-Za-z0-9][^\s]*", t))


main = text.split("## Introduction", 1)[1].split("## Data Availability Statement", 1)[0]
kept = []
for l in main.splitlines():
    s = l.strip()
    if not s or s.startswith("#") or s.startswith("|") or s.startswith("Note:"):
        continue
    if re.match(r"^Table \d+ [A-Z]", s):
        continue
    kept.append(s)
main_words = count_words(" ".join(kept))
wta = text.split("## What this paper adds", 1)[1].split("## Introduction", 1)[0]
wta_words = count_words(wta)
check(main_words == 3232, f"main text words {main_words} == 3232")
check(wta_words == 167, f"What this paper adds box words {wta_words} == 167")
check(main_words + wta_words == 3399, f"main text + box {main_words + wta_words} == 3399 (<=3500)")
check(main_words + wta_words <= 3500, "main text + box <= 3500 words")

# Line anchors used by the checklist: line -> required fragment
ANCHORS = {
    3: "a methodological audit",
    9: "**Background:**",
    11: "This descriptive ecological analysis used aggregate counts",
    13: "**Results:**",
    15: "**Interpretation:**",
    17: "**Keywords:**",
    34: "population health surveillance in Canada",
    36: "Tucker and Keefe",
    38: "Three gaps remain",
    42: "Table 1 gives accepted lost-time claims from 1982 to 2025",
    44: "An accepted lost-time claim is a work-related injury or disease accepted by a compensation agency",
    46: "KSM values reproduced in Table 2",
    48: "paired moving-block bootstrap",
    50: "Sensitivity analyses comprised 10 lost-time claim scenarios",
    52: "sigma convergence",
    54: "Labour Force Survey",
    56: "A descriptive ecological analysis was conducted",
    60: "National trends and the fatality-to-lost-time-claim count ratio",
    70: "Newey-West (3-year lag)",
    72: "All 14 sensitivity scenarios are given in Supplementary Table S2",
    74: "Changes across the 12 jurisdictions are shown in Table 2 and Figure 2",
    93: "X marks NWISP suppression of cells with values of 3 or less",
    95: "Table 3 compares the 2024 NWISP and KSM values",
    107: "For fatalities, NWISP 2024 was 1,046",
    109: "Supplementary Table S3 presents convergence and concentration",
    111: "Table 4 and Figure 3 compare the 2025 structures",
    113: "For event, the top fatality category",
    115: "Fatalities in information and finance were suppressed as X",
    117: "For occupation, trades, transport and equipment operators",
    119: "Table 4 Structural mismatch",
    128: "Values in parentheses for the Spearman rank correlation",
    130: "External comparisons are shown in Supplementary Table S4",
    134: "Two official acceptance-count series from 12 Canadian jurisdictions were examined",
    136: "Previous Canadian studies have reported",
    138: "Several competing explanations are compatible with the results",
    140: "This audit has several limitations",
    142: "For researchers and data users",
    146: "the repository link is provided on the separate title page",
    150: "ethics approval was not required",
    154: "1. Association of Workers' Compensation Boards of Canada",
    180: "14. von Elm E",
    186: "17. Antonipillai V",
    190: "**Figure 1**",
    192: "**Figure 2**",
    194: "**Figure 3**",
}
for ln, frag in ANCHORS.items():
    check(frag in lines[ln - 1], f"anchor L{ln} contains {frag!r}")
check("55 cells" in lines[43] and "528 Table 1 values" in lines[43] and "33/33" in lines[43],
      "L44 carries the screening and missing-cell counts")
check("analysis plan was locked before analysis" in lines[51], "L52 carries the locked analysis plan")
check("single-year cross-section" in lines[51], "L52 states the 2025 single-year cross-section")
check("10,000 resamples, seed 20261226" in lines[47], "L48 carries the bootstrap seed")
check("Poisson log-normal approximation" in lines[47], "L48 carries the ratio CI method")
# v4 revisions carried into v4.1, verified against the frozen manuscript
check("non-epidemiological administrative ratio, not a fatality probability" in lines[47],
      "L48 labels the ratio a non-epidemiological administrative ratio")
check("NWISP provides no full-time-equivalent employment denominator, so FTE-based rates are not computed" in lines[55],
      "L56 removes the FTE-rate contradiction")
check("reported only as an external benchmark" in lines[55],
      "L56 limits counts per 100,000 employed persons to an external benchmark")
check("1.47 and 1.86 times LFS employment" in lines[129],
      "L130 reports the 1.47 and 1.86 multiples")
check("the implied FTE intervals are 11.48 to 12.48 million and 0.44 to 0.47 million" in lines[129],
      "L130 reports the implied FTE rounding intervals")
check("assuming that the KSM rate and the NWISP count share the same FTE base" in lines[129],
      "L130 states the shared FTE base assumption")
check("would not appear in 2025" in lines[137],
      "L138 states the 2025 testable implication wording")
check("a targeted public-source search, not a systematic review" in lines[51],
      "L52 labels the public-source search as targeted and not a systematic review")
# v4.1 revisions: safe compression and Gate B v4 P2 fixes
check("multiples calculated from unrounded values" in lines[129],
      "L130 qualifies the 1.47 and 1.86 multiples as calculated from unrounded values")
check("in all 11 jurisdictions with data" in lines[129] and "in every jurisdiction with data in 2024" in lines[133],
      "L130 limits the KSM rate decline to the 11 jurisdictions with data and L134 repeats the with-data wording")
check("using Pearson and Spearman correlations" in lines[53],
      "L54 names both Pearson and Spearman correlations in Methods")
check("days lost per worker for illness or disability" in lines[53] and "inactivity rate" not in lines[53],
      "L54 drops the inactivity-rate hanging variable")
check("an implied residual of +8" in lines[73],
      "L74 reports the +8 as an implied residual")
check("Between 1982 and 2025" in lines[108] and "95% CI, \u22120.00435 to +0.00605" in lines[108],
      "L109 gives concentration endpoint years and the fatality sigma 95% CI")
check("R\u00b2 = 0.8097" in lines[71] and "\u22120.35% from 274,022 in 2023" in lines[71],
      "L72 keeps the through-2023 sensitivity and the 2025 provisional comparison")
check("The pre-specified bootstrap interval for fatalities includes zero" in lines[59],
      "L60 frames the fatality bootstrap interval as pre-specified")
check("Its 95% CIs used a Poisson log-normal approximation" in lines[47],
      "L48 uses the passive Poisson log-normal CI sentence")
# v4.1 old wording cleared
for old in ["inactivity rate", "were treated as provisional", "cross-ranks",
            "This audit examined two official acceptance-count series",
            "These findings are consistent with previous work",
            "This study is a descriptive ecological analysis",
            "the author", "sole author"]:
    check(old not in text, f"v4.1 old wording or identity token cleared: {old!r}")

ROWS = [
    ("1a",
     "Indicate the study design with a commonly used term in the title or the abstract",
     "Title L3; Abstract L11; Methods L56",
     "Reported",
     "Title L3 calls the study \"a methodological audit\"; Abstract Data and methods L11 opens \"This descriptive ecological analysis used aggregate counts\"; Methods L56 states that a descriptive ecological analysis was conducted using publicly available aggregate administrative statistics. The structured abstract is 238 words (244 with labels), within the 250-word limit."),
    ("1b",
     "Provide in the abstract an informative and balanced summary of what was done and what was found",
     "Abstract L9-L17",
     "Reported",
     "Structured abstract under Background (L9), Data and methods (L11), Results (L13) and Interpretation (L15), with 7 keywords (L17). It states the data sources, the descriptive ecological design, the trend and uncertainty methods, the main counts and shares, the provisional 2025 values and the through-2023 sensitivity, and a bounded interpretation."),
    ("2",
     "Explain the scientific background and rationale for the investigation being reported",
     "Introduction L34-L38",
     "Reported",
     "Three paragraphs: the AWCBC NWISP series and their uses (L34); the Tucker and Keefe 2026 comparison, underreporting and the role of reporting definitions (L36); three gaps in trend alignment, convergence and the 2024 cross-source difference (L38)."),
    ("3",
     "State specific objectives, including any prespecified hypotheses",
     "L38; L52; L56",
     "Reported",
     "L38 states the audit questions: national trends and jurisdictional divergence, the 2024 cross-source difference and anomalous values, the 2025 four-dimension structure, and whether independent benchmarks corroborate the counts. No directional hypotheses are stated because the design is descriptive. The analysis plan was locked before analysis (L52), and L56 disclaims causal interpretation."),
    ("4",
     "Present key elements of study design early in the paper",
     "Title L3; Abstract L11; Methods L42-L56",
     "Reported",
     "Descriptive ecological analysis of two accepted-count series, a 2024 dual-source reconciliation and a 2025 four-dimension structure, with external LFS benchmarks. Design elements are stated in Data and methods L42-L56."),
    ("5",
     "Describe the setting, locations, and relevant dates, including periods of recruitment, exposure, follow-up, and data collection",
     "L42; L54",
     "Reported",
     "Canada, 12 provincial and territorial workers' compensation jurisdictions; lost-time claims 1982-2025; accepted fatalities 1993-2025; 2025 four workbooks; KSM values for 2024 (L46); LFS work absence 2011-2025 (10 provinces) and national employment 1982-2025 (L54)."),
    ("6a",
     "Give the eligibility criteria, and the sources and methods of selection of participants",
     "L42-L46",
     "Reported",
     "All published aggregate values in NWISP report Table 1 (lost-time claims) and Table 22 (accepted fatalities) for 12 jurisdictions, the four 2025 workbooks, and KSM 2024 values from Tucker and Keefe (L46). X cells were treated as missing; no interpolation. A census of all published aggregate cells."),
    ("6b",
     "Give matching criteria and the number of controls per case",
     "-",
     "Not applicable",
     "Non-matched design. The 2024 NWISP and KSM comparison is an aggregate jurisdiction-level reconciliation (L95-L107), not individual matching."),
    ("7",
     "Clearly define all outcomes, exposures, predictors, potential confounders, and effect modifiers. Give diagnostic criteria, if applicable",
     "L44; L48; L52; L54",
     "Reported",
     "An accepted lost-time claim and an accepted fatality are defined in L44, including acceptance-year allocation and the X suppression rule. The fatality-to-lost-time-claim count ratio is defined in L48 as a non-epidemiological administrative ratio and explicitly distinguished from a fatality probability, a case-fatality rate or deaths per 100,000 workers. Sigma and beta convergence, HHI, within-category structural fatality shares, count ratios per 10,000 and Spearman correlations are defined in L52; LFS measures and implied FTE values are defined in L54. No individual confounders or diagnostic criteria apply."),
    ("8",
     "For each variable of interest, give sources of data and details of methods of assessment (measurement)",
     "L42-L54; table notes L70, L93, L107, L128",
     "Reported",
     "Sources and years are given for NWISP Tables 1 and 22, the four 2025 workbooks, KSM 2024 (L46) and the two Statistics Canada LFS tables (L54). Units, the X rule, the 2024 dual-source comparison, the ratio definition and the interval methods are stated."),
    ("9",
     "Describe any efforts to address potential sources of bias",
     "L44; L46; L50; L52; L54; L56; L60; L140",
     "Reported",
     "Coverage and definitional differences, historical restatement and X suppression (L44); dual-source reconciliation (L46); 14 sensitivity scenarios and provisional 2025 values (L50); anomalous-year screening and public-source search (L52); external denominators (L54); no FTE denominator and LFS-based counts per 100,000 as an external benchmark only (L56); fatality bootstrap CI includes zero and is framed as a point-estimate pattern (L60); limitations (L140)."),
    ("10",
     "Explain how the study size was arrived at",
     "L42-L44; L52",
     "Reported",
     "Census of all available published aggregate cells: 528 Table 1 values (44 years x 12 jurisdictions), 55 X cells and 33-year Total constraints in Table 22, and four 2025 workbooks summing to 273,076 lost-time claims and 970 fatalities (L44). No a priori sampling or power calculation; the analysis plan was locked (L52)."),
    ("11",
     "Explain how quantitative variables were handled in the analyses. If applicable, describe which groupings were chosen and why",
     "L48; L52; L54; L130",
     "Reported",
     "Counts were analysed on the log scale; log-linear regression, the ratio per 10,000, ln sigma, log growth, shares, HHI and percentage changes are defined (L48, L52, L54, L130). Age, event, industry and occupation categories are taken as published in the 2025 workbooks; no ad hoc binning."),
    ("12a",
     "Describe all statistical methods, including those used to control for confounding",
     "L48-L56",
     "Reported",
     "Log-linear regression, paired moving-block bootstrap (block length 4 years, 10,000 resamples, seed 20261226), Newey-West (3-year lag), Poisson log-normal approximation for the ratio CI, 10,000 jurisdiction resamples, Pearson and Spearman correlations, sigma and beta convergence and HHI, all in Python 3.14 standard library (L48-L54). The design is descriptive with no confounder adjustment and no causal claim (L56)."),
    ("12b",
     "Describe methods used to examine subgroups and interactions",
     "-",
     "Not applicable",
     "No formal subgroup or interaction analysis. Jurisdiction-level comparisons and the four 2025 dimensions are descriptive audit objects, reported in L74 and L111-L117, not subgroup or effect-modification analyses."),
    ("12c",
     "Explain how missing data were addressed",
     "L44; L74; L115",
     "Reported",
     "The 55 X cells (PE 21, YT 25, NT/NU 9) were treated as missing, not interpolated or counted as zero; Table 1 row sums match the Total column 44/44 and Table 22 visible-cell sums satisfy Total constraints 33/33 (L44). The suppressed 1993 PE and YT fatality endpoints were excluded from the change comparison (L74). The 2025 information and finance fatality cells were suppressed as X and management was not listed on the fatality tab (L115)."),
    ("12d",
     "Describe analytical methods taking account of sampling strategy",
     "-",
     "Not applicable",
     "Full public aggregate administrative counts. There was no individual sampling design, weighting or complex variance estimation."),
    ("12e",
     "Describe any sensitivity analyses",
     "L50; L72; L54; L109; L140",
     "Reported",
     "Fourteen scenarios (10 lost-time claim and 4 fatality) in Supplementary Table S2 (L50, L72), covering published windows, KSM correction for 2024, adjacent-year replacement for QC 2022 and ON 2024, and the through-2023 subseries. The through-2023 subseries is the main sensitivity to the provisional 2025 values (L72); LFS windows ending in 2023 and 2025 (L54) and sigma including and excluding YT (L109) are also assessed."),
    ("13a",
     "Report the numbers of individuals at each stage of the study",
     "L42-L44; L52; L111-L117; L130",
     "Reported",
     "The unit of analysis is the aggregate cell or category, not an individual. Reported counts: 528 Table 1 values, 55 X cells in 396 fatality cells, 33/33 Total constraints, four 2025 workbooks summing to 273,076 and 970, 12 jurisdictions, and 10 provinces in the external comparison."),
    ("13b",
     "Give reasons for non-participation at each stage",
     "L44; L74; L115",
     "Reported",
     "X suppression by jurisdiction (PE 21, YT 25, NT/NU 9); YT lost-time claims were 0 in 1982-1990 so the 1982-2025 change is undefined (L44); the 1993 PE and YT fatality endpoints were suppressed as X (L74); 2025 information and finance fatality cells were suppressed and management was not listed (L115)."),
    ("13c",
     "Consider use of a flow diagram",
     "L44; Supplementary Table S1",
     "Reported",
     "The data screening and reconciliation flow is presented in Supplementary Table S1 (L44). It is an aggregate-unit screening flow; no individual participant flow applies."),
    ("14a",
     "Give characteristics of study participants and information on exposures and potential confounders",
     "L60-L130; Tables 1-4; Figures 1-3",
     "Reported",
     "Aggregate units have no individual demographic variables. Each series, count, share, change, count ratio, convergence statistic and four-dimension structure is reported in Results and Tables 1-4 (L60-L130)."),
    ("14b",
     "Indicate the number of participants with missing data for each variable",
     "L44; L74; L115",
     "Reported",
     "Missingness is reported by jurisdiction and category: 55 X cells (PE 21, YT 25, NT/NU 9), suppressed 1993 PE and YT fatality endpoints, and 2025 suppressed and unlisted categories."),
    ("14c",
     "Summarise follow-up time",
     "-",
     "Not applicable",
     "Repeated annual cross-sections of aggregate administrative counts. There is no individual follow-up."),
    ("15",
     "Report numbers of outcome events or summary measures over time",
     "L60-L130; Tables 1-4; Figures 1-3; L44",
     "Reported",
     "Counts, percentages, ratios, log-linear slopes, sigma, beta and rank correlations are reported by year, jurisdiction and category. Totals in 2025 were 273,076 lost-time claims and 970 accepted fatalities (L44)."),
    ("16a",
     "Give unadjusted estimates and, if applicable, confounder-adjusted estimates and their precision. If applicable, say which confounders were adjusted for and why",
     "L48-L56; Table 1 note L70; L60; L109; L130",
     "Reported",
     "Unadjusted point estimates with 95% bootstrap, Newey-West, Poisson log-normal and jurisdiction-bootstrap intervals are reported (L48-L54, L60, L109, L130). There is no covariate adjustment. For the fatality trend, the moving-block bootstrap CI (-0.12% to +1.34%) and the Newey-West 95% CI (+0.39% to +1.23%) are reported side by side (L60, Table 1 note L70), and the rise is framed as a point-estimate pattern rather than a confirmed trend. Implied FTE rounding intervals (11.48 to 12.48 million and 0.44 to 0.47 million), the shared-FTE-base assumption and the note that the 1.47 and 1.86 multiples are calculated from unrounded values are reported in L130. Low power of the convergence tests is noted (L109, L140)."),
    ("16b",
     "Report category boundaries when continuous variables were categorized",
     "L42; L44; L48; L52; L54",
     "Reported",
     "Age, event, industry and occupation categories are taken as published in the 2025 workbooks; log transformation, per 10,000 scaling and per 100,000 employed persons are stated. There were no author-defined continuous-variable cutpoints."),
    ("16c",
     "If relative risk was estimated, report absolute risk for a meaningful time period",
     "-",
     "Not applicable",
     "No relative risks were estimated. Outcomes are counts, shares, a fatality-to-lost-time-claim count ratio and regression slopes."),
    ("17",
     "Report other analyses done, such as subgroup analyses, interaction analyses, sensitivity analyses",
     "L50; L72; L74; L109; L130",
     "Reported",
     "Fourteen sensitivity scenarios (L50, L72), the 2024 dual-source reconciliation (L95-L107), endpoint and convergence analyses (L74, L109), concentration, the external LFS benchmark (L130) and competing explanations (L138) are reported."),
    ("18",
     "Summarise key results with reference to study objectives",
     "L134; L142; L13",
     "Reported",
     "L134 summarises the key findings across the audit questions: opposite point-estimate directions, jurisdictional heterogeneity, no evidence of convergence, the exact 2024 cross-source closure, and the 2025 structural mismatch. L142 states the implications and L13 the abstract Results."),
    ("19",
     "Discuss limitations, including sources of potential bias and imprecision",
     "L140; L44; L46; L56",
     "Reported",
     "L140 covers acceptance counts as distinct from incidence, underreporting (about 40%), the absence of an FTE denominator, the LFS proxy counting employed persons rather than full-time equivalents, unavailability of KSM rates except 2024, unexplained 2022-2024 breakpoints, 55 X cells, coverage and definitional differences, the single-year 2025 structure, low power and ecological limits."),
    ("20",
     "Give a cautious overall interpretation of results considering objectives, limitations, multiplicity, similar studies, and other evidence",
     "L56; L134-L142; L138",
     "Reported",
     "No causal inference is drawn (L56). L138 presents four competing explanations compatible with the results, L136 relates them to previous work, and L142 bounds the implications to monitoring and data use. No policy recommendations are made."),
    ("21",
     "Discuss the generalisability (external validity) of the study results",
     "L56; L140; L142",
     "Reported",
     "Findings are limited to accepted counts from the 12 Canadian compensation jurisdictions and are not individual risk or true incidence (L56, L140). The transferable element is the audit approach for administrative injury statistics (L142)."),
    ("22",
     "Give the source of funding and the role of funders for the present study",
     "L144-L150; title page at submission",
     "Partial",
     "The manuscript Data Availability Statement (L144-L146) and Ethics Statement (L148-L150) are present. The funding statement (no funding received; funder had no role) is not yet in the manuscript and will be supplied on the separate title page at submission. This item is updated to Reported once the title page is built and checked."),
]

statuses = [r[3] for r in ROWS]
for r in ROWS:
    check(len(r) == 5, f"row {r[0]} has 5 cells")
cnt_rep = statuses.count("Reported")
cnt_part = statuses.count("Partial")
cnt_pend = statuses.count("Pending")
cnt_na = statuses.count("Not applicable")
check(len(ROWS) == 34, f"row count {len(ROWS)} == 34")
check([r[0] for r in ROWS] == ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11",
                                "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b",
                                "14c", "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"],
      "STROBE subitem identifiers complete and in order")
check((cnt_rep, cnt_part, cnt_pend, cnt_na) == (28, 1, 0, 5),
      f"status counts {(cnt_rep, cnt_part, cnt_pend, cnt_na)} == (28, 1, 0, 5)")
applicable = 34 - cnt_na
check(applicable == 29, f"applicable subitems {applicable} == 29")
pct_app = round(100 * cnt_rep / applicable, 1)
pct_all = round(100 * cnt_rep / 34, 1)
check(pct_app == 96.6, f"reported coverage of applicable subitems {pct_app} == 96.6")
check(pct_app >= 95.0, "reported coverage >= 95%")
check(pct_all == 82.4, f"reported share of all 34 subitems {pct_all} == 82.4")
check("|" not in "".join(c for r in ROWS for c in r), "no pipe characters inside row cells")

doc = []
doc.append("# STROBE checklist · Manuscript_en_v4.1_HealthReports.md (Health Reports, Methodological Insights)")
doc.append("")
doc.append("> Date: 2026-12-30 ｜ Target journal: Health Reports (Statistics Canada), Methodological Insights ｜ Manuscript: `Manuscript_en_v4.1_HealthReports.md` (194 lines, 37,048 bytes, SHA-256 5171907856628aabe9016fcc93ab0c1daf79550e09a6fe0288aff13d17b44daa; structured abstract 238 words, 244 with labels, in four labelled parts; 7 keywords; main text 3,232 words, 3,399 with the What this paper adds box; 4 tables; 3 figure legends; 17 Vancouver references, including the STROBE statement as reference 14).")
doc.append("> Basis: STROBE Statement (von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. J Clin Epidemiol 2008;61(4):344-349; manuscript reference 14), 22 items expanded to 34 sub-items. Study design: descriptive ecological measurement audit of published AWCBC NWISP aggregate statistics at national-year and jurisdiction-year level (12 Canadian jurisdictions; accepted lost-time claims 1982-2025; accepted fatalities 1993-2025; 2025 four-dimension structure; external LFS benchmarks 2011-2024).")
doc.append("> Status: Reported = documented in the manuscript; Partial = partly documented; Pending = missing; N/A = not applicable to this design. This checklist checks reporting completeness only; numerical reconciliation and gate checks are reported separately. Locations use Markdown line numbers of `Manuscript_en_v4.1_HealthReports.md` (L1-L194), checked by `build_strobe_v4_1_healthreports.py`.")
doc.append("")
doc.append("## 1. Coverage summary")
doc.append("")
doc.append("| Category | Subitems | Share of applicable subitems |")
doc.append("|---|---:|---:|")
doc.append(f"| Reported | {cnt_rep} | {pct_app}% |")
doc.append(f"| Partial | {cnt_part} | {round(100 * cnt_part / applicable, 1)}% |")
doc.append(f"| Pending | {cnt_pend} | 0.0% |")
doc.append(f"| Applicable subitems total | {applicable} | 100% |")
doc.append(f"| Not applicable (with reason) | {cnt_na} | - |")
doc.append("| All subitems | 34 | - |")
doc.append("")
doc.append(f"- Reported coverage of applicable subitems is {cnt_rep}/{applicable} = {pct_app}%, which meets the minimum threshold of 95%. Measured against all 34 subitems, {cnt_rep} are Reported ({pct_all}%), {cnt_part} is Partial and {cnt_na} are Not applicable.")
doc.append("- Five subitems (6b, 12b, 12d, 14c and 16c) are Not applicable and are not counted as satisfied.")
doc.append("- One subitem (22) is Partial: the Data Availability and Ethics sections are reported in the manuscript (L144-L150), while the funding statement will be supplied on the separate title page at submission. No subitem is Pending.")
doc.append("")
doc.append("## 2. STROBE 34-subitem mapping")
doc.append("")
doc.append("Line numbers refer to `Manuscript_en_v4.1_HealthReports.md`. L means line.")
doc.append("")
doc.append("| Item | STROBE requirement (abbreviated) | Manuscript location | Status | Evidence and notes |")
doc.append("|---|---|---|---|---|")
for r in ROWS:
    doc.append("| " + " | ".join(r) + " |")
doc.append("")
doc.append("## 3. Audit notes")
doc.append("")
doc.append("- Structural counts were recomputed by `build_strobe_v4_1_healthreports.py`: 194 lines, abstract 238 words (244 with labels) in four Health Reports headings, 7 keywords, 17 references numbered 1 to 17, 4 tables (L62, L76, L97, L119), 3 figure legends (L190, L192, L194), main text 3,232 words plus the 167-word What this paper adds box (3,399 total, within the 3,500-word limit), and 3 Health Reports self-citations (references 12, 13 and 17).")
doc.append("- Every line anchor in the mapping above is asserted against the manuscript text by `build_strobe_v4_1_healthreports.py`; any mismatch fails the build. The 45 line anchors include the updated v4.1 wording at L56, L134 and L136, and 9 v4.1-specific revision checks plus old-wording clearing checks were added.")
doc.append("- The checklist changes no manuscript value or conclusion. The frozen manuscript SHA-256 is 5171907856628aabe9016fcc93ab0c1daf79550e09a6fe0288aff13d17b44daa.")
doc.append("- Anonymization: this checklist contains no author identifiers or repository URL. The manuscript is the anonymized version and author details are supplied on the separate title page.")
doc.append("")
doc.append("- Revision: v4.1 supersedes STROBE v4. The v4.1 checklist reflects the v4.1 safe compression (main text 3,232 words, 3,399 with the What this paper adds box) and the Gate B v4 P2 fixes (multiples calculated from unrounded values, KSM rates in jurisdictions with data in 2024, Pearson and Spearman correlations named in Methods, implied residual for PE and YT, concentration endpoint years, fatality sigma 95% CI, inactivity-rate variable dropped, and four active sentences converted to passive); status counts are unchanged at Reported 28, Partial 1, N/A 5.")
doc.append("")

out_text = "\n".join(doc) + "\n"

for bad in ["Chengxuan", "cumt", "ORCID", "Xuzhou", "China University", "wangchengxuanjunhui",
            "16263597", "AJIM", "American Journal of Industrial Medicine", "Manuscript_en_v3",
            "Manuscript_en_v4_HealthReports", "build_strobe_v4_healthreports.py"]:
    check(bad not in out_text, f"no residue {bad!r} in checklist")

io.open(OUT, "w", encoding="utf-8", newline="\n").write(out_text)

result = {
    "output": OUT,
    "output_bytes": len(out_text.encode("utf-8")),
    "output_lines": len(out_text.splitlines()),
    "manuscript_sha256": sha,
    "manuscript_lines": len(lines),
    "abstract_words_without_labels": abs_without_labels,
    "abstract_words_with_labels": abs_with_labels,
    "keyword_count": len(kw),
    "reference_count": len(refs),
    "health_reports_self_citations": len(hr_refs),
    "tables": len(tables),
    "figures": len(figs),
    "main_text_words": main_words,
    "what_this_paper_adds_words": wta_words,
    "rows": len(ROWS),
    "status_counts": {"Reported": cnt_rep, "Partial": cnt_part, "Pending": cnt_pend, "Not applicable": cnt_na},
    "applicable_reported_pct": pct_app,
    "all_items_reported_pct": pct_all,
    "assertions": {"total": len(checks), "failed": len(fails), "fails": fails, "checks": checks},
}
io.open(RES, "w", encoding="utf-8", newline="\n").write(json.dumps(result, ensure_ascii=False, indent=2))
print("STROBE v4 written", OUT, "checks", len(checks), "fails", len(fails))
print("status", result["status_counts"], "coverage", pct_app, pct_all)
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
