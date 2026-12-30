# -*- coding: utf-8 -*-
"""Build Gate B v4 re-review prompts for the rejection-handling lane R-04
(AWCBC NWISP measurement audit, Health Reports English manuscript v4,
Manuscript_en_v4_HealthReports.md).

Gate B re-review after the v4 revision: at least 2 different vendors, at least 1
new vendor not in the v3 first round (deepseek / kimi / glmsf / qwen / ling).
Here 4 vendors: deepseek, glmsf, qwen (v3 participants) + seed (ByteDance,
new vendor for this manuscript). The manuscript file on disk is not modified.
A scan asserts that no author identity token appears in the manuscript.
"""
import hashlib
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势"
SRC = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round015_awcbc\retreat_r04"
MS = os.path.join(STAGE3, "Manuscript_en_v4_HealthReports.md")
OUT_DIR = STAGE3

JOURNAL_CONTEXT = """JOURNAL CONTEXT (Health Reports, Statistics Canada, target for this resubmission):
- Journal: Health Reports (Statistique Canada). Indexing: SCIE + SSCI. 2025 JIF 3.4; JCR Q1, Public, Environmental & Occupational Health 101/443; five-year IF 3.9; Chinese Academy of Sciences 2025 Medicine Tier 3; Emerging 2026 Medicine Tier 2; not Top; 0 APC. Source: LetPub / ai4paper / xueshu / x-mol and Statistics Canada official page, retrieved 2026-12-30 (Clarivate official table pending).
- Aims & Scope quotes from the official author guide (retrieved 2026-12-30):
  (1) "Health Reports publishes original research on diverse topics related to understanding and improving the health of populations and the delivery of health care."
  (2) "We publish studies based on analyses of Canadian national/provincial representative surveys or Canadian national/provincial administrative databases, as well as results of international comparative health research."
  (3) "Health Reports encourages the sharing of methodological information among those engaged in the analysis of health surveys or administrative databases."
  (4) Methodological Insights: "Methodological Insights explore issues such as data quality, response bias, and sampling error. They are intended for the benefit of other researchers and data users. Like Research Articles, Methodological Insights undergo double-blind external peer review and institutional review."
- Hard requirements from the official guide: Research Articles and Methodological Insights <= 3,500 words in English (excluding abstract, keywords, tables/figures and references); structured abstract <= 250 words with the four fixed headings Background, Data and methods, Results, Interpretation; 3 to 10 keywords; tables and figures together <= 7 items; references <= 50 in Vancouver superscript style; only level-one headings Introduction, Data and methods, Results, Discussion (no subheadings); passive voice; a "What this paper adds" box with two parts (What is already known on this subject; What does this study add); Discussion should have minimal numbers and should NOT express opinions on current or future policies; should use STROBE/ICMJE reporting; single MS Word file with title page, abstract, word count, table/figure counts and text; tables and figures as separate MS Excel files (source data in the same workbook) e-mailed to statcan.healthreports-rapportssante.statcan.gc.ca; double-blind external review plus institutional review.
- Article type chosen: Methodological Insights (data quality, definitional breakpoints, cross-source difference, suppression cells, structural mismatch)."""

STUDY_SUMMARY = """STUDY SUMMARY: This is a measurement audit of two official administrative count series from Canada's 12 workers' compensation jurisdictions (10 provinces and 2 territories: NL, PE, NS, NB, QC, ON, MB, SK, AB, BC, NT/NU combined, YT), published by the Association of Workers' Compensation Boards of Canada (AWCBC) in its National Work Injury, Disease and Fatality Statistics (NWISP) 2023-2025 report:
- Table 1: accepted lost-time claims 1982-2025 x 12 jurisdictions = 528 integer values; annual row sums match the Total column exactly (44/44).
- Table 22: accepted fatalities 1993-2025 x 12 jurisdictions = 396 values, of which 55 cells are suppressed as X (values <= 3: PE 21, YT 25, NT/NU 9, none in the other nine jurisdictions); visible-cell sums satisfy the Total constraints in all 33 years (33/33). X treated as missing, not interpolated or zero.
- Four 2025 dimensional workbooks: accepted lost-time claims and fatalities by age, event, industry, occupation (each sums to 273,076 lost-time claims and 970 fatalities).
- Key Statistical Measures (KSM) values reproduced in Table 2 (page 16) of Tucker and Keefe 2026: 2024 national 267,199 lost-time claims and 1,042 accepted fatalities (381 injury deaths + 661 occupational disease deaths), Yukon 2024 unavailable. KSM 2024 lost-time injury rates per 100 FTE employees and their change from the 2021-2023 average (Tucker & Keefe 2026 Table 10, page 24).
- Independent external data from Statistics Canada Labour Force Survey (LFS): Table 14-10-0463-01 provincial work absence of full-time employees for illness or disability, 2011-2025 (10 provinces; days lost per worker and inactivity rate); Table 14-10-0327-01 annual national employment 1982-2025.
- Known data-quality events: QC 2022 jump, ON/NL/YT 2024 jumps with no official public explanation; 2025 published value is provisional (treated as provisional, with through-2023 subseries as main sensitivity); 2024 NWISP lost-time claims exceed KSM by 75,515 exactly closing jurisdiction by jurisdiction (ON 143,562 vs 71,781 = 2.000x; NL 5,920 vs 2,960 = 2.000x; YT 774 vs no data; other 9 identical), and 2024 fatalities differ by 4 = exactly Yukon's 2024 count.
- Anomalous values returned to baseline in 2025 (ON 76,912 vs 72,027 in 2023; NL 2,910 vs 3,176; YT 373 vs 367); 2025 national lost-time claims 273,076 vs 274,022 in 2023 (-0.35%).
- Design: descriptive ecological analysis of publicly available aggregate statistics; no individual data; no causal estimation; no incidence rates (NWISP has no FTE denominator). Reportable via STROBE."""

REJECTION_CONTEXT = """SUBMISSION HISTORY AND UPGRADE: The previous version (v4 AJIM) was submitted to the American Journal of Industrial Medicine (AJIM-26-00619) on 2026-12-27 and rejected on 2026-12-29 at editor screening without external review ("After careful assessment, we have made the decision not to consider your manuscript for publication in American Journal of Industrial Medicine."). There were no reviewer comments. For the Health Reports resubmission the manuscript was re-targeted and substantively upgraded (not reformatted) through v1 -> v2 -> v3 -> v4:
- U1 positioning: rewritten as a Methodological Insights measurement audit; title changed; structured abstract with Health Reports headings; 7 keywords; What this paper adds box; four level-one sections; passive voice; main text compressed; Discussion qualitative synthesis; limitations consolidated.
- U2 display items and references: 9 display items reduced to 7 (4 tables + 3 figures); sensitivity table -> S2, convergence/concentration -> S3, external comparisons -> S4; 19 references reduced to 17 and 3 Health Reports self-citations added (ref 12 Christopher 2024; ref 13 Liu 2026; ref 17 Antonipillai 2024), Vancouver superscript style, numbered 1-17 in first-appearance order.
- U3 substantive enhancement and external validation (new, not in AJIM v4): (EV1) LFS provincial illness/disability work absence 2011-2024 vs KSM-corrected accepted lost-time claims: LFS days lost per worker rose in 9/10 provinces (median +13.40%) while claims fell in 5/10 (median -1.11%), Spearman -0.176, Pearson -0.316; window sensitivity 2011-2023, 2011-2024 published values, 2011-2025; national NWISP +7.09% vs LFS absence +15.38%. (EV2) KSM lost-time injury rates fell in all 11 jurisdictions with data in 2024 vs their 2021-2023 average (-24% to -1%, ON -12%, NL -14%) whereas published NWISP counts for ON and NL rose 99.32% and 86.40% from 2023; implied FTE from published counts: ON 11.96 million (rounding interval 11.48-12.48) vs LFS employment 8.15 million (1.47x); NL 0.46 million (0.44-0.47) vs 0.25 million (1.86x); KSM-corrected counts imply 5.98 and 0.23 million (0.73x and 0.93x); the other 8 provinces' implied FTE never exceed LFS employment. (EV3) LFS annual employment as external denominator: claims per 100,000 employed persons fell from 4,382.0 in 1982 to 1,298.6 in 2025 (-70.37%; log-linear annual change -3.43%), while LFS employment rose from 10.94 to 21.03 million.
- v4 revision (after Gate B v3 first round, 4 vendors all "No P0 remains"): see the dedicated v3->v4 change list below. v4 added Supplementary Table S5 (jurisdiction-level 2024 NWISP vs KSM crosswalk for lost-time claims and fatalities)."""

V3_TO_V4_CHANGES = """V3 -> V4 REVISION LIST (what changed; verify each item in the v4 text):
Must-fix items adopted from the v3 first round (9):
1. Data and methods unit contradiction: line 56 now states NWISP provides no FTE employment denominator, so FTE-based rates are not computed; counts per 100,000 employed persons using LFS employment are reported only as an external benchmark (old contradictory sentence "rates per 100,000 workers are not computed" removed).
2. Discussion EV1 summary now matches Results: line 134 says LFS work absence rose in most provinces while accepted claims fell in half of provinces; adds "LFS absence covers all illness or disability, not work injuries, and serves as context only." Old "flat or falling" wording removed.
3. Implied FTE rounding interval and shared-base assumption now in Results: line 130 adds intervals 11.48 to 12.48 million and 0.44 to 0.47 million based on one-decimal KSM rates, assuming the KSM rate and the NWISP count share the same FTE base (cites Supplementary Table S4).
4. Word-limit safety: main text reduced from 3,485 to 3,325 words; What this paper adds box 167 words; main text + box = 3,492 <= 3,500 words. Abstract 238 words without labels / 244 with labels (<= 245, revised down from 250).
5. Abstract rewritten: adds "the 2025 values were provisional and the through-2023 subseries the main sensitivity" and "although power was limited".
6. Ratio labelled a non-epidemiological administrative ratio (line 48).
7. LFS absence covers all illness or disability, not work injuries, and serves only as context (lines 54 and 134 and S4 Panel A note); no unverifiable direction-of-bias magnitude claimed.
8. EV2 implied FTE multiples 1.47 and 1.86 times LFS employment now in Results (line 130).
9. Title page, funding statement (also closes STROBE item 22 Partial), separate Excel tables/figures, cover letter and public repository sync remain mandatory pre-submission U5 items; not yet done.
Minor items adopted (8):
- ON slope wording changed to "made the estimated annual decline shallower by about 0.44 percentage points" (line 74).
- EV1 windows described as ending in 2023, 2024 using published values, and 2025 (line 54).
- "return to baseline after revision" replaced by "anomalous values would not appear in 2025 was consistent with the 2025 values" (line 138).
- What is already known: "noted without jurisdiction-level reconciliation" (line 24).
- Abstract adds "although power was limited" (line 13).
- New Supplementary Table S5: 12 jurisdictions + National, 2024 NWISP vs KSM lost-time claims and fatalities with difference and ratio; cited at Results line 95.
- "a targeted public-source search, not a systematic review" (line 52).
- S2 note: 1993-2019 scenario is a pre-pandemic window."""

MAIN_RESULTS = """KEY NUMBERS IN v4 (for independent recomputation):
- Lost-time claims: 479,558 (1982) to 273,076 (2025), -43.06%, log-linear annual change -2.05% (block bootstrap 95% CI -3.21% to -1.47%), R2 0.7600, peak 1989 (620,979), trough 2015 (232,629); 1993-2025: 424,848 to 273,076, -35.72%, -1.50% (95% CI -2.98% to -0.57%), R2 0.5528.
- Fatalities: 758 (1993) to 970 (2025), +27.97%, +0.81% (95% CI -0.12% to +1.34%), R2 0.4572, peak 2005 (1,098), trough 1996 (703); Newey-West 95% CI +0.39% to +1.23%.
- Fatality-to-lost-time-claim count ratio (administrative, non-epidemiological): 17.842 (95% CI 16.615-19.159) in 1993 to 35.521 (33.351-37.833) in 2025, +99.09% (81.02-118.96), peak 40.569 in 2010; Pearson log levels -0.484, log changes 0.094.
- Sensitivity: scenarios starting 1982 -2.05% to -2.24%; starting 1993 -1.50% to -1.79%; end-2023 subseries -2.24% (95% CI -3.32% to -1.81%, R2 0.8097); KSM 2024 -2.12% (R2 0.7978); replace QC 2022 -2.08%; ON 2024 -2.11%; both -2.15%; KSM+QC -2.15%; four fatality scenarios +0.81% to +0.91% (all intervals include zero).
- 2025 national lost-time claims 273,076 vs 274,022 in 2023 (-0.35%); ON 76,912 (vs 72,027), NL 2,910 (vs 3,176), YT 373 (vs 367); 2025 count ratio 35.521 vs 38.574 in 2023 (-7.91%, 95% CI -15.61% to +0.49%).
- Jurisdictions: lost-time claims fell in all 11 with positive 1982 values (-16.75% BC to -62.53% NL; annual changes -0.87% to -2.66%); fatalities rose in 5 (NL +54.55%, QC +91.79%, ON +8.56%, AB +87.01%, BC +11.29%) and fell in 5 (NS -32.50%, NB -7.14%, MB -40.00%, SK -18.18%, NT/NU -20.00%); ratio 10.72 (MB) to 76.27 (PE), about seven-fold; net national fatalities +212 = QC +123 + AB +67 (190; 89.62%) + other eight +14 + PE/YT non-comparable +8; ON slope -2.66% vs -3.10% through 2023 (0.44 points).
- Convergence (S3): sigma incl YT 1.626 to 1.811 (slope +0.00205); excl YT 1.626 to 1.660 (slope -0.00079, 95% CI -0.00341 to +0.00101); fatality sigma 1.231 to 1.422 (slope +0.00313); beta 0.0025 (95% CI -0.0782 to 0.1633), 0.0104 through 2023, 0.1206 (95% CI -0.0508 to 0.3567); top-three share 76.8% to 76.1%; HHI 0.2300 to 0.2119.
- 2025 structure (Table 4, Figure 3): age: 65+ 560 fatalities (57.73% of 970), 11,863 lost-time claims (4.34% of 273,076), structural fatality share 4.508%, 472.06 per 10,000; top LTC age 25-29 (32,536; 11.91%); ranks 10 and 9; Spearman -0.218; one top-five overlap. Event: harmful substances/environments 620 (63.92%), 23,654 LTC, 262.11 per 10,000; top LTC bodily reaction and exertion 101,179 (37.05%); Spearman 0.583 (0.452 excluding unclassified); four top-five overlaps; 18 unclassified fatalities (1.86%). Industry: unclassified 198 (20.41%); agriculture 183 (18.87%), 6,205 LTC, 2.865%, 294.92; mining 216.76 (45, 2,076); utilities 105.68 (8, 757); construction 58.44; top LTC health care 64,281 (23.54%); Spearman 0.528 (0.498); three overlaps. Occupation: trades 469 (48.35%), LTC 85,488 (31.31%), 0.546%, 54.86; natural resources 1.349%, 136.72 (85, 6,217); Spearman 0.273 (0.317); three overlaps; 43 unclassified fatalities (4.43%). Overlaps across dimensions 1, 4, 3, 3.
- External comparisons (S4): EV1 as above; EV2 as above; EV3 4,382.0 to 1,298.6 per 100,000 employed persons (-70.37%, -3.43%/yr), LFS employment 10.94 to 21.03 million.
- 2024 NWISP-KSM crosswalk (S5): 12 jurisdictions + National; lost-time claims NWISP total 342,714, KSM 267,199, difference 75,515 = 71,781 + 2,960 + 774; ON 143,562 vs 71,781 (2.000), NL 5,920 vs 2,960 (2.000), YT 774 vs no data, other 9 identical, national ratio 1.283; fatalities NWISP 1,046 vs KSM 1,042 (381 + 661), difference 4 = YT 4, 11 jurisdictions identical, national ratio 1.004.
- Structure counts (v4): abstract 238 words without labels (244 with labels); 7 keywords; 17 references numbered 1-17 in first-appearance order, all cited; 3 Health Reports self-citations (ref 12, 13, 17); 4 tables and 3 figure legends (7 display items); main text 3,325 words (3,298 without citation tokens) + What this paper adds box 167 words = 3,492 <= 3,500; 51 passive constructions, 0 first-person pronouns; Discussion non-year non-citation numbers 12, 40%, 55 only."""

GATE_EVIDENCE = """GATE EVIDENCE FOR v4:
- Manuscript: Manuscript_en_v4_HealthReports.md, 194 lines, 37,572 bytes, SHA-256 a60fe674c7bf60feab070f6ac8df97db5b6b896603ddebcecbedadb5619927db.
- Numeric reconciliation (check_numbers_en_v4_HealthReports.py): 158 assertions, 0 failures. Recomputes the raw panels (528 lost-time claim cells row sums = national total 44/44; fatality panel 396 cells, 55 X cells, constraints 33/33; 54 structural rows summing to 273,076), Table 1 three rows from national series CSV, Table 2 all 12 jurisdictions, Table 3 exact closure 71,781 + 2,960 + 774 = 75,515 = 342,714 - 267,199 and fatality difference 4 = YT 2024 count, S2 14 scenarios, S3 convergence rows, Table 4 four dimensions, S5 crosswalk row by row against ksm_2024_crosswalk.csv, external validations from Statistics Canada source CSVs and the Tucker & Keefe Table 10 row-by-row check (PDF page 24), and v4-specific revised text/number assertions (implied FTE intervals 11.48-12.48 and 0.44-0.47, multiples 1.47 and 1.86, abstract 238/244 words, main text 3,325 + box 167 = 3,492 words).
- STROBE checklist v4: build_strobe_v4_healthreports.py 145 assertions passed. 34 sub-items: Reported 28, Partial 1 (item 22 funding statement: manuscript has Data Availability and Ethics statements; funding is on the separate title page, to be updated when the title page is built), Pending 0, N/A 5 (6b, 12b, 12d, 14c, 16c with reasons). Applicable coverage 28/29 = 96.6% >= 95%; all sub-items 28/34 = 82.4%.
- Gate A page-by-page proof v4: 21-page DOCX/PDF proof (A4, 2.54 cm margins, Times New Roman 12 pt, continuous line numbers 2-426, footer Page X of 21, 4 tables with 239 non-empty cells, 3 English figures on pages 19-21 with legends); all 21 pages rendered at 110 dpi and read page by page; verdict PASS. Source manuscript hash unchanged.
- Innovation self-assessment: 36/40 (requirement for resubmission >= 36/40).
- writing_check passed for v4, S2, S3, S4 and S5 (0 dashes, 0 semicolons); gate_text FAIL 0 / WARN 0 for all five files.
- References: 17 references verified (3 Health Reports self-citations verified via PubMed and cite_verify ok; DataCite DOI not in Crossref so retraction_check returned unknown, recorded honestly).
- NO SUBMISSION HAS BEEN MADE. The public repository has NOT yet been updated to the Health Reports v4 materials; the sync plus anonymous no-token read-back, the separate title page, cover letter, separate Excel tables/figures and the submission package are U5 pre-submission items still to be done. The double-anonymized manuscript withholds the repository URL."""

INSTRUCTIONS = r"""INSTRUCTIONS (v4 re-review after the v3 first-round Gate B):
1. This is a re-review of the v4 manuscript. First verify whether each of the v3 must-fix items (9) and minor items (8) listed in the V3 -> V4 REVISION LIST was actually implemented correctly in the v4 text (quote the v4 line and say Fixed = yes/no/partial). Flag any fix that introduced a new error, contradiction, overclaim or word-limit breach.
2. Then answer the FOUR gate questions explicitly, each in 2-4 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark, and does the main analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (compensation acceptance counts vs incidence; small fatal counts; interval approximations; single-year structure; LFS absence includes non-work illness and counts persons not FTE; KSM rates only 2024 with one-decimal rounding; implied FTE shared-base assumption; any causal or prevention-effect reading)?
   4. Would Health Reports send it for review / accept its scope (Methodological Insights)? Check hard requirements: main text <= 3,500 words (including the What this paper adds box in v4), structured abstract <= 250 words with headings Background, Data and methods, Results, Interpretation, 3-10 keywords, tables+figures <= 7, references <= 50 Vancouver superscript, level-one headings only, passive voice, What this paper adds box, Discussion minimal numbers and no policy recommendations, STROBE, double-anonymized.
3. Verify internal consistency yourself: abstract numbers vs text vs Tables 1-4; recompute arithmetic, e.g. 528 = 44 x 12; 396 = 33 x 12; 55 = 21 + 25 + 9; 479,558 -> 273,076 = -43.06%; 758 -> 970 = +27.97%; 17.842 -> 35.521 = +99.09%; 342,714 - 267,199 = 75,515 = 71,781 + 2,960 + 774; 143,562 / 71,781 = 2.000; 5,920 / 2,960 = 2.000; 1,046 - 1,042 = 4; 273,076 vs 274,022 = -0.35%; 35.521 vs 38.574 = -7.91%; 123 + 67 = 190 = 89.62% of 212; 560 / 970 = 57.73%; 11,863 / 273,076 = 4.34%; 620 / 970 = 63.92%; 101,179 / 273,076 = 37.05%; 64,281 / 273,076 = 23.54%; 469 / 970 = 48.35%; 85,488 / 273,076 = 31.31%; 4,382.0 -> 1,298.6 = -70.37%; 11.96 vs 8.15 = 1.47x; 0.46 vs 0.25 = 1.86x; 5.98 / 8.15 = 0.73; 0.23 / 0.25 = 0.93; 2011-2024 9/10 provinces LFS absence up median +13.40%, 5/10 claims down median -1.11%; 99.32% and 86.40% rises; check S5 closure (ON 2.000, NL 2.000, YT lost-time 774, YT fatalities 4, national 1.283 and 1.004); check every abstract number appears in the text; check v4 word counts (abstract, main text, main text + box), display items 7, references 17 numbered 1-17 first-appearance order with 3 Health Reports self-citations, no AJIM self-citations, no policy recommendations in Discussion, passive voice, What this paper adds present.
4. List problems explicitly as P0 (fatal: must fix before submission, e.g. wrong number, fatal overclaim, scope/format disqualifier), P1 (major, should fix), P2 (minor/optional), each citing the manuscript line/table number and the exact text or number. If you find a P0, say so explicitly. If you find no fatal flaw, state "No P0 remains" explicitly.
5. Do NOT invent literature or numbers. If you cannot verify something from the text, say it is unverifiable rather than inventing a defect or a source.
6. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), whether "No P0 remains", and the top 3 concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 2000 words. Required structure:
## v3 -> v4 fix verification
## Answers to four gate questions
## Arithmetic and internal consistency check
## Health Reports format and scope check
## Problems (P0 / P1 / P2)
## Verdict
## Top 3 fixes"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the MAIN ADVERSARIAL + VERIFICATION reviewer from DeepSeek (deepseek-v4-pro), re-reviewing the v4 manuscript of this study. You reviewed the v3 version in an earlier round? Treat the v4 manuscript on its own evidence and verify the claimed fixes. The manuscript below is the English submission manuscript v4 prepared for Health Reports (Statistics Canada) as a Methodological Insights article, upgraded from a version declined at editor screening by the American Journal of Industrial Medicine (2026-12-29). Your job: try to break the paper. Attack the data definitions, the denominator, the small-count and suppression handling, the 2024 NWISP-KSM reconciliation, the external validations (LFS work absence, KSM rates, LFS employment denominator), the implied-FTE arithmetic and shared-base assumption, the uncertainty intervals, the convergence tests, the 2025 structure comparisons, the abstract-vs-text-vs-table consistency and the conclusion strength. Every objection must cite the manuscript text or numbers. Be skeptical but fair. Respond in English.

""",
    "glmsf": """ROLE ASSIGNMENT: You are the VERIFICATION + ADVERSARIAL reviewer from Zhipu AI (GLM-5.3), re-reviewing the v4 manuscript of this study after the v3 first round. The manuscript below is the English submission manuscript v4 prepared for Health Reports (Statistics Canada) as a Methodological Insights article, upgraded from a version declined at editor screening by the American Journal of Industrial Medicine (2026-12-29). Your job: verify that every v3 must-fix item and minor item listed in the V3 -> V4 REVISION LIST is actually implemented in v4 (line-level, Fixed yes/no/partial), verify the arithmetic and internal coherence of the abstract, text, Tables 1-4, S5 and Figure legends; recompute the percentages and ratios; check v4 word counts (main text + What this paper adds box <= 3,500; abstract <= 250 words), Health Reports format requirements, and the external validation arithmetic (LFS absence, implied FTE and its rounding interval and shared-base assumption, per-100,000 employment denominator). Report problems as P0 / P1 / P2 citing the manuscript text or numbers. State "No P0 remains" explicitly if you find no fatal flaw. Respond in English.

""",
    "qwen": """ROLE ASSIGNMENT: You are the INDEPENDENT ADVERSARIAL reviewer from Alibaba (Qwen3.6-35B-A3B), re-reviewing the v4 manuscript of this study. The manuscript below is the English submission manuscript v4 prepared for Health Reports (Statistics Canada) as a Methodological Insights article, upgraded from a version declined at editor screening by the American Journal of Industrial Medicine (2026-12-29). Your job: verify the v3->v4 fixes at line level, judge whether this is novel and substantial enough for Health Reports, whether scope fit is real (Canadian administrative databases; methodological information sharing; data quality), whether conclusions are proportionate to the evidence, whether the exclusion of claims and limitations is honest, whether word limits and display-item limits are respected, and whether anything in the methods or results would be rejected by a careful referee. Cite the manuscript text or numbers for every objection. State "No P0 remains" explicitly if you find no fatal flaw. Respond in English.

""",
    "seed": """ROLE ASSIGNMENT: You are the INDEPENDENT ADVERSARIAL + VERIFICATION reviewer from ByteDance (Seed-OSS-36B-Instruct). You are a NEW vendor that did not review the earlier version; read this v4 manuscript cold and independently. The manuscript below is the English submission manuscript v4 prepared for Health Reports (Statistics Canada) as a Methodological Insights article, upgraded from a version declined at editor screening by the American Journal of Industrial Medicine (2026-12-29). Your job: judge whether the study is a genuine methodological contribution for Health Reports' readers (data quality, definitions, suppression, cross-source reconciliation, external validation), whether the conclusions are proportionate to the evidence, and check the arithmetic and internal consistency of abstract, text, Tables 1-4 and S5 yourself, plus the Health Reports hard requirements (main text + box <= 3,500 words; structured abstract <= 250 words with four fixed headings; 3-10 keywords; <=7 display items; <=50 Vancouver superscript references; level-one headings; passive voice; What this paper adds; Discussion minimal numbers and no policy recommendations; STROBE). Also check whether the listed v3->v4 fixes appear in the text. Do not invent literature or numbers; cite the manuscript text or numbers for every objection. Report problems as P0 / P1 / P2. State "No P0 remains" explicitly if you find no fatal flaw. Respond in English.

""",
}

BANNED = ["Chengxuan", "Chengxuan Wang", "16263597@cumt.edu.cn", "cumt.edu.cn", "Wang Chengxuan", "Weihua Yang"]


def build():
    ms = open(MS, encoding="utf-8").read()
    ms_bytes = open(MS, "rb").read()
    sha = hashlib.sha256(ms_bytes).hexdigest()
    print("manuscript", len(ms), "chars", len(ms_bytes), "bytes", "sha256", sha)
    for b in BANNED:
        assert b.lower() not in ms.lower(), b
    head_common = "\n\n".join([
        JOURNAL_CONTEXT, STUDY_SUMMARY, REJECTION_CONTEXT, V3_TO_V4_CHANGES,
        MAIN_RESULTS, GATE_EVIDENCE, INSTRUCTIONS,
    ])
    for role, role_head in ROLE_HEAD.items():
        prompt = (role_head + head_common
                  + "\n\n--- MANUSCRIPT (English submission manuscript v4, Health Reports; 194 lines) ---\n\n"
                  + ms)
        out = os.path.join(OUT_DIR, "gateB_en_v4_HealthReports_prompt_%s.txt" % role)
        open(out, "w", encoding="utf-8", newline="\n").write(prompt)
        print(role, "prompt chars", len(prompt), "bytes", len(prompt.encode("utf-8")),
              "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
              "->", os.path.basename(out))


if __name__ == "__main__":
    build()
