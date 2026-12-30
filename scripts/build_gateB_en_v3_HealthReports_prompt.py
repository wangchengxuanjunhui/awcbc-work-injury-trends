# -*- coding: utf-8 -*-
"""Build Gate B prompts for the rejection-handling lane R-04
(AWCBC NWISP measurement audit, Health Reports English manuscript v3,
Manuscript_en_v3_HealthReports.md).

Gate B requires >= 3 different vendors independently answering the four gate
questions (adversarial role + verification role), with per-vendor prompts and
raw replies stored separately. The manuscript file on disk is not modified.
A scan asserts that no author identity token appears in the manuscript.
"""
import hashlib
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势"
SRC = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round015_awcbc\retreat_r04"
MS = os.path.join(STAGE3, "Manuscript_en_v3_HealthReports.md")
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

REJECTION_CONTEXT = """SUBMISSION HISTORY AND UPGRADE: The previous version (v4) was submitted to the American Journal of Industrial Medicine (AJIM-26-00619) on 2026-12-27 and rejected on 2026-12-29 at editor screening without external review: "After careful assessment, we have made the decision not to consider your manuscript for publication in American Journal of Industrial Medicine." There were no reviewer comments. For the Health Reports resubmission the manuscript was re-targeted and substantively upgraded (not reformatted):
- U1 positioning: rewritten as a Methodological Insights measurement audit ("what the two official count series can measure and cannot measure"); title changed; structured abstract with Health Reports headings; 7 keywords; What this paper adds box; four level-one sections; passive voice (56 passive constructions, 0 first-person pronouns); main text compressed from 7,382 to 3,485 words (sections: Introduction 350, Data and methods 989, Results 1,352, Discussion 794); Discussion rewritten as qualitative synthesis (only three non-year non-citation numbers: 12, 40%, 55; no policy recommendations; should/recommend/must 0 hits); limitations consolidated.
- U2 display items and references: 9 display items reduced to 7 (4 tables: Table 1 trends, Table 2 jurisdictions, Table 3 2024 NWISP-KSM comparison, Table 4 2025 structure; 3 figures); sensitivity table moved to Supplementary Table S2, convergence/concentration to Supplementary Table S3, external comparisons to Supplementary Table S4; 19 references reduced to 17, the four AJIM self-citations and three Chinese-journal references removed, three Health Reports self-citations added (ref 12 Christopher 2024; ref 13 Liu 2026; ref 17 Antonipillai 2024), Vancouver superscript style, numbered 1-17 in first-appearance order.
- U3 substantive enhancement and external validation (new in v3, not present in the AJIM v4 submission): (EV1) LFS provincial illness/disability work absence 2011-2024 vs KSM-corrected accepted lost-time claims: LFS days lost per worker rose in 9/10 provinces (median +13.40%) while claims fell in 5/10 (median -1.11%), Spearman -0.176, Pearson -0.316; window sensitivity 2011-2023 (10/10 provinces rise, Spearman -0.200), 2011-2024 published values (+0.152), 2011-2025 (+0.115); national NWISP +7.09% vs LFS absence +15.38%. (EV2) KSM lost-time injury rates fell in all 11 jurisdictions with data in 2024 vs their 2021-2023 average (-24% to -1%, ON -12%, NL -14%) whereas published NWISP counts for ON and NL rose 99.32% and 86.40% from 2023; implied FTE from published counts: ON 11.96 million (rounding interval 11.48-12.48) vs LFS employment 8.15 million (1.47x); NL 0.46 million (0.44-0.47) vs 0.25 million (1.86x); KSM-corrected counts imply 5.98 and 0.23 million (0.73x and 0.93x); the other 8 provinces' implied FTE never exceed LFS employment. (EV3) LFS annual employment as external denominator: claims per 100,000 employed persons fell from 4,382.0 in 1982 to 1,298.6 in 2025 (-70.37%; log-linear annual change -3.43%), while LFS employment rose from 10.94 to 21.03 million.
- Robustness/sensitivity count: 14 trend scenarios (Supplementary Table S2: 10 lost-time claim + 4 fatality), moving-block bootstrap vs Newey-West, sigma convergence with and without YT, beta convergence with 10,000 resamples, EV1 four windows, EV2 rounding bounds, EV3 external denominator."""

MAIN_RESULTS = """KEY NUMBERS IN v3 (for independent recomputation):
- Lost-time claims: 479,558 (1982) to 273,076 (2025), -43.06%, log-linear annual change -2.05% (block bootstrap 95% CI -3.21% to -1.47%), R2 0.7600, peak 1989 (620,979), trough 2015 (232,629); 1993-2025: 424,848 to 273,076, -35.72%, -1.50% (95% CI -2.98% to -0.57%), R2 0.5528.
- Fatalities: 758 (1993) to 970 (2025), +27.97%, +0.81% (95% CI -0.12% to +1.34%), R2 0.4572, peak 2005 (1,098), trough 1996 (703); Newey-West 95% CI +0.39% to +1.23%.
- Fatality-to-lost-time-claim count ratio: 17.842 (95% CI 16.615-19.159) in 1993 to 35.521 (33.351-37.833) in 2025, +99.09% (81.02-118.96), peak 40.569 in 2010; Pearson log levels -0.484, log changes 0.094.
- Sensitivity: scenarios starting 1982 -2.05% to -2.24%; starting 1993 -1.50% to -1.79%; end-2023 subseries -2.24% (95% CI -3.32% to -1.81%, R2 0.8097); KSM 2024 -2.12% (R2 0.7978); replace QC 2022 -2.08%; ON 2024 -2.11%; both -2.15%; KSM+QC -2.15%; four fatality scenarios +0.81% to +0.91% (all intervals include zero).
- 2025 national lost-time claims 273,076 vs 274,022 in 2023 (-0.35%); ON 76,912 (vs 72,027), NL 2,910 (vs 3,176), YT 373 (vs 367); 2025 count ratio 35.521 vs 38.574 in 2023 (-7.91%, 95% CI -15.61% to +0.49%).
- Jurisdictions: lost-time claims fell in all 11 with positive 1982 values (-16.75% BC to -62.53% NL; annual changes -0.87% to -2.66%); fatalities rose in 5 (NL +54.55%, QC +91.79%, ON +8.56%, AB +87.01%, BC +11.29%) and fell in 5 (NS -32.50%, NB -7.14%, MB -40.00%, SK -18.18%, NT/NU -20.00%); ratio 10.72 (MB) to 76.27 (PE), about seven-fold; net national fatalities +212 = QC +123 + AB +67 (190; 89.62%) + other eight +14 + PE/YT non-comparable +8; ON slope -2.66% vs -3.10% through 2023 (0.44 points).
- Convergence (S3): sigma incl YT 1.626 to 1.811 (slope +0.00205); excl YT 1.626 to 1.660 (slope -0.00079, 95% CI -0.00341 to +0.00101); fatality sigma 1.231 to 1.422 (slope +0.00313); beta 0.0025 (95% CI -0.0782 to 0.1633), 0.0104 through 2023, 0.1206 (95% CI -0.0508 to 0.3567); top-three share 76.8% to 76.1%; HHI 0.2300 to 0.2119.
- 2025 structure (Table 4, Figure 3): age: 65+ 560 fatalities (57.73% of 970), 11,863 lost-time claims (4.34% of 273,076), structural fatality share 4.508%, 472.06 per 10,000; top LTC age 25-29 (32,536; 11.91%); ranks 10 and 9; Spearman -0.218; one top-five overlap. Event: harmful substances/environments 620 (63.92%), 23,654 LTC, 262.11 per 10,000; top LTC bodily reaction and exertion 101,179 (37.05%); Spearman 0.583 (0.452 excluding unclassified); four top-five overlaps; 18 unclassified fatalities (1.86%). Industry: unclassified 198 (20.41%); agriculture 183 (18.87%), 6,205 LTC, 2.865%, 294.92; mining 216.76 (45, 2,076); utilities 105.68 (8, 757); construction 58.44; top LTC health care 64,281 (23.54%); Spearman 0.528 (0.498); three overlaps. Occupation: trades 469 (48.35%), LTC 85,488 (31.31%), 0.546%, 54.86; natural resources 1.349%, 136.72 (85, 6,217); Spearman 0.273 (0.317); three overlaps; 43 unclassified fatalities (4.43%). Overlaps across dimensions 1, 4, 3, 3.
- External comparisons (S4): EV1 as above; EV2 as above; EV3 4,382.0 to 1,298.6 per 100,000 employed persons (-70.37%, -3.43%/yr), LFS employment 10.94 to 21.03 million.
- Structure counts: abstract 244 words without labels (250 with labels); 7 keywords; 17 references numbered 1-17 in first-appearance order, all cited; 3 Health Reports self-citations (ref 12, 13, 17); 4 tables and 3 figure legends (7 display items); main text 3,485 words (3,458 without citation tokens) <= 3,500; 56 passive constructions, 0 first-person pronouns; Discussion numbers 12, 40%, 55 only."""

GATE_EVIDENCE = """GATE EVIDENCE FOR v3:
- Numeric reconciliation (check_numbers_en_v3_HealthReports.py): 146 assertions, 0 failures. Recomputes the raw panels (528 lost-time claim cells row sums = national total 44/44; fatality panel 396 cells, 55 X cells, constraints 33/33; 54 structural rows summing to 273,076), Table 1 three rows from national series CSV, Table 2 all 12 jurisdictions, Table 3 exact closure 71,781 + 2,960 + 774 = 75,515 = 342,714 - 267,199 and fatality difference 4 = YT 2024 count, S2 14 scenarios, S3 convergence rows, Table 4 four dimensions, external validations from Statistics Canada source CSVs and the Tucker & Keefe Table 10 row-by-row check (PDF page 24). v3 manuscript SHA-256 28d01883... (194 lines, 38,749 bytes) unchanged after reconciliation.
- STROBE checklist v3: build_strobe_v3_healthreports.py 133 assertions passed. 34 sub-items: Reported 28, Partial 1 (item 22 funding statement: the manuscript has Data Availability and Ethics statements; funding is on the separate title page, to be updated when the title page is built), Pending 0, N/A 5 (6b, 12b, 12d, 14c, 16c with reasons). Applicable coverage 28/29 = 96.6% >= 95%; all sub-items 28/34 = 82.4%.
- Gate A page-by-page proof v3: 21-page DOCX/PDF proof (A4, 2.54 cm margins, Times New Roman 12 pt, continuous line numbers 2-441, footer Page X of 21, 4 tables with 239 non-empty cells, 3 English figures on pages 19-21 with legends); all 21 pages rendered at 110 dpi and read page by page; verdict PASS (no overflow, no garbled glyphs, no dropped columns). Source manuscript hash unchanged.
- Innovation self-assessment: 36/40 (four dimensions 9/10 each; requirement for resubmission >= 36/40). The innovation file re-written; old version archived.
- writing_check passed for v3, S2, S3, S4 and innovation assessment (0 dashes, 0 semicolons); gate_text FAIL 0 / WARN 0 for all five files.
- References: 17 references verified (3 Health Reports self-citations verified via PubMed and cite_verify ok; DataCite DOI not in Crossref so retraction_check returned unknown, recorded honestly).
- NO SUBMISSION HAS BEEN MADE. The public repository has NOT yet been updated to the Health Reports v3 materials; the sync plus anonymous no-token read-back will be completed before submission. The double-anonymized manuscript withholds the repository URL (to appear on the separate title page). The separate title page, cover letter and submission package have NOT been built yet."""

INSTRUCTIONS = r"""INSTRUCTIONS:
1. Answer the FOUR gate questions explicitly, each in 3-5 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (e.g., a plain national endpoint table, one NWISP table alone, an aggregate table without jurisdiction reconciliation, or an administration-counts-only analysis without external benchmarks), and does the main analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (compensation acceptance counts vs incidence; small fatal counts; interval approximations; single-year structure; external LFS absence includes non-work illness and counts persons not FTE; KSM rates only 2024 with one-decimal rounding; any causal or prevention-effect reading)? Are competing explanations handled adequately?
   4. Would Health Reports send it for review / accept its scope (Methodological Insights)? Check the Aims & Scope fit (Canadian national/provincial administrative databases; sharing methodological information; data quality) and the journal hard requirements (main text <= 3,500 words; structured abstract <= 250 words with headings Background, Data and methods, Results, Interpretation; 3-10 keywords; tables+figures <= 7; references <= 50 Vancouver superscript; only level-one headings Introduction, Data and methods, Results, Discussion; passive voice; What this paper adds box; Discussion minimal numbers and no policy recommendations; STROBE; double-anonymized).
2. Check whether the Health Reports upgrade substantively addresses the AJIM editor-screening rejection and is more than a reformatted/re-worded version: i.e., is U1 positioning, U2 display-item/reference restructuring and U3 external validation (EV1, EV2, EV3) a real substantive advance?
3. Verify the manuscript against its own reported evidence: abstract numbers vs text vs Tables 1-4; recompute the arithmetic yourself, e.g. 528 = 44 x 12; 396 = 33 x 12; 55 = 21 + 25 + 9; 479,558 -> 273,076 = -43.06%; 758 -> 970 = +27.97%; 17.842 -> 35.521 = +99.09%; 342,714 - 267,199 = 75,515 = 71,781 + 2,960 + 774; 143,562 / 71,781 = 2.000; 5,920 / 2,960 = 2.000; 1,046 - 1,042 = 4; 273,076 vs 274,022 = -0.35%; 35.521 vs 38.574 = -7.91%; 123 + 67 = 190 = 89.62% of 212; 560 / 970 = 57.73%; 11,863 / 273,076 = 4.34%; 620 / 970 = 63.92%; 101,179 / 273,076 = 37.05%; 64,281 / 273,076 = 23.54%; 469 / 970 = 48.35%; 85,488 / 273,076 = 31.31%; 4,382.0 -> 1,298.6 = -70.37%; 11.96 vs 8.15 = 1.47x; 0.46 vs 0.25 = 1.86x; 5.98 / 8.15 = 0.73; 0.23 / 0.25 = 0.93; 2011-2024 9/10 provinces LFS absence up median +13.40%, 5/10 claims down median -1.11%; 99.32% and 86.40% rises; check Tables 1-4 internally consistent and that every abstract number appears in the text; check the abstract <= 250 words, main text <= 3,500 words, 7 display items <= 7, 17 refs <= 50 and Vancouver superscript numbering 1-17 first-appearance order, 3 Health Reports self-citations substantively used, no AJIM self-citations left, no policy recommendations in the Discussion (should/recommend/must), passive voice, What this paper adds present.
4. List problems explicitly as P0 (fatal: must fix before submission, e.g. wrong number, fatal overclaim, scope/format disqualifier), P1 (major, should fix), P2 (minor/optional), each citing the manuscript line/table number and the exact text or number. If you find a P0, say so explicitly. If you find no fatal flaw, state "No P0 remains" explicitly.
5. Do NOT invent literature or numbers. If you cannot verify something from the text, say it is unverifiable rather than inventing a defect or a source.
6. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), whether "No P0 remains", and the top 3 concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 2000 words. Required structure:
## Answers to four gate questions
## Upgrade vs the AJIM rejection (is it substantive?)
## Arithmetic and internal consistency check
## Health Reports format and scope check
## Problems (P0 / P1 / P2)
## Verdict
## Top 3 fixes"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the MAIN ADVERSARIAL + VERIFICATION reviewer from DeepSeek (deepseek-v4-pro). You have not reviewed this manuscript before. The manuscript below is the English submission manuscript v3 prepared for Health Reports (Statistics Canada) as a Methodological Insights article, upgraded from a version declined at editor screening by the American Journal of Industrial Medicine (2026-12-29). Your job: try to break the paper. Attack the data definitions, the denominator, the small-count and suppression handling, the 2024 NWISP-KSM reconciliation, the external validations (LFS work absence, KSM rates, LFS employment denominator), the implied-FTE arithmetic, the uncertainty intervals, the convergence tests, the 2025 structure comparisons, the abstract-vs-text-vs-table consistency and the conclusion strength. Every objection must cite the manuscript text or numbers. Be skeptical but fair. Respond in English.

""",
    "kimi": """ROLE ASSIGNMENT: You are the INDEPENDENT ADVERSARIAL reviewer from Moonshot AI (Kimi-K2.6). You have not reviewed this manuscript before; read it cold and independently. The manuscript below is the English submission manuscript v3 prepared for Health Reports (Statistics Canada) as a Methodological Insights article, upgraded from a version declined at editor screening by the American Journal of Industrial Medicine (2026-12-29). Your job: judge whether this is a genuine methodological contribution for Health Reports' readers (data quality, definitions, suppression, cross-source reconciliation, external validation), whether the upgrade is substantive rather than repackaged, whether the design and evidence support the stated contribution, and whether any claim is over-stated. Also check Health Reports' Aims & Scope and hard requirements. Do not invent literature or numbers; cite the manuscript text or numbers for every objection. State "No P0 remains" explicitly if you find no fatal flaw. Respond in English.

""",
    "glmsf": """ROLE ASSIGNMENT: You are the VERIFICATION + ADVERSARIAL reviewer from Zhipu AI (GLM-5.3). You have not reviewed this manuscript before. The manuscript below is the English submission manuscript v3 prepared for Health Reports (Statistics Canada) as a Methodological Insights article, upgraded from a version declined at editor screening by the American Journal of Industrial Medicine (2026-12-29). Your job: verify the arithmetic and internal coherence of the abstract, text, Tables 1-4 and Figure legends; recompute the percentages and ratios; check every abstract number against the text and tables; audit Health Reports format requirements (3,500-word main text; 250-word structured abstract with the four fixed headings; 3-10 keywords; <=7 display items; <=50 Vancouver superscript references numbered in first-appearance order; level-one headings only; passive voice; What this paper adds; Discussion minimal numbers and no policy recommendations; STROBE); and check the external validation arithmetic (LFS absence, implied FTE, per-100,000 employment denominator). Report problems as P0 / P1 / P2 citing the manuscript text or numbers. State "No P0 remains" explicitly if you find no fatal flaw. Respond in English.

""",
    "qwen": """ROLE ASSIGNMENT: You are the INDEPENDENT ADVERSARIAL reviewer from Alibaba (Qwen3.6-35B-A3B). You have not reviewed this manuscript before; read it cold and independently. The manuscript below is the English submission manuscript v3 prepared for Health Reports (Statistics Canada) as a Methodological Insights article, upgraded from a version declined at editor screening by the American Journal of Industrial Medicine (2026-12-29). Your job: decide whether this is novel and substantial enough for Health Reports, whether scope fit is real (Canadian administrative databases; methodological information sharing; data quality), whether conclusions are proportionate to the evidence, whether the exclusion of claims and limitations is honest, and whether anything in the methods or results would be rejected by a careful referee. Cite the manuscript text or numbers for every objection. State "No P0 remains" explicitly if you find no fatal flaw. Respond in English.

""",
    "ling": """ROLE ASSIGNMENT: You are the INDEPENDENT QUICK VERIFICATION + ADVERSARIAL reviewer from inclusionAI (Ling-flash-2.0). You have not reviewed this manuscript before. The manuscript below is the English submission manuscript v3 prepared for Health Reports (Statistics Canada) as a Methodological Insights article. Your job: verify the arithmetic and internal consistency of abstract, text and Tables 1-4; check Health Reports format requirements (3,500 words; 250-word structured abstract; <=7 display items; <=50 Vancouver references; level-one headings; passive voice; What this paper adds); check whether the conclusions are supported and the external validation arithmetic is correct; and report problems as P0 / P1 / P2 citing the manuscript text or numbers. State "No P0 remains" explicitly if you find no fatal flaw. Respond in English.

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
        JOURNAL_CONTEXT, STUDY_SUMMARY, REJECTION_CONTEXT, MAIN_RESULTS,
        GATE_EVIDENCE, INSTRUCTIONS,
    ])
    for role, role_head in ROLE_HEAD.items():
        prompt = (role_head + head_common
                  + "\n\n--- MANUSCRIPT (English submission manuscript v3, Health Reports; 194 lines) ---\n\n"
                  + ms)
        out = os.path.join(OUT_DIR, "gateB_en_v3_HealthReports_prompt_%s.txt" % role)
        open(out, "w", encoding="utf-8", newline="\n").write(prompt)
        print(role, "prompt chars", len(prompt), "bytes", len(prompt.encode("utf-8")),
              "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
              "->", os.path.basename(out))


if __name__ == "__main__":
    build()
