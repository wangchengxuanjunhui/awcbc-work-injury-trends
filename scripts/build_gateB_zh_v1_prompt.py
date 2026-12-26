# -*- coding: utf-8 -*-
"""Build the Gate B adversarial review prompts (3 vendors, 3 roles) for the
Chinese submission manuscript v2 of round-015 candidate 3
(Canadian AWCBC NWISP accepted lost-time claims 1982-2025 and accepted
fatalities 1993-2025 across 12 jurisdictions).
Target journal: 中国安全科学学报 (China Safety Science Journal)."""
import hashlib
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势"
MS = os.path.join(STAGE3, "Manuscript_zh_v2_中国安全科学学报.md")
OUT_DIR = STAGE3

COMMON = """You are a peer reviewer conducting a Gate B adversarial review for 中国安全科学学报 \
(China Safety Science Journal, ISSN 1003-3033; Chinese core journal: 北大中文核心, CSCD core, \
Ei Compendex, Scopus, 中国科技核心, 中国科技期刊卓越行动计划, 安全科学领域高质量科技期刊 T1; Chinese-language \
journal, no JCR/中科院 quartile; scope covers safety science theory and methods, safety technology \
and engineering, public safety and emergency management, disaster prevention and occupational \
health including occupational hazard identification and risk assessment; publishes domestic and \
international safety research with no geographic restriction). The manuscript below is the Chinese \
submission manuscript v2 prepared for 中国安全科学学报 under its Guide for Authors (2026-05-19 \
revision): research papers must be innovative and complete, length <= 7-8 A4 pages including tables, \
figures and references, double-column Word, Chinese abstract ~400 characters with 【目的】【方法】\
【结果】【结论】, English abstract ~300 words, 5-8 Chinese and English keywords, 10+ references in \
GB/T 7714-2015 numbered order of first appearance (first 3 authors then 等/et al., Chinese \
references give an English version), figures/tables with Chinese and English titles, at most 6 \
authors. The journal declined an earlier submission because the first author was an undergraduate, \
so this manuscript lists Weihua Yang as first author and Chengxuan Wang as second author and \
corresponding author (corresponding e-mail 16263597@cumt.edu.cn). Be concrete, terse, and \
evidence-grounded; do not invent literature or numbers. Respond in English; quote short Chinese \
phrases from the manuscript where useful.

STUDY SUMMARY: An ecological descriptive analysis of the 44-year (1982-2025) series of accepted \
lost-time claims and the 33-year (1993-2025) series of accepted fatalities across the 12 Canadian \
workers' compensation jurisdictions, from the Association of Workers' Compensation Boards of \
Canada (AWCBC) National Work Injury, Disease and Fatality Statistics (NWISP) 2023-2025 annual \
report (Table 1 and Table 22) plus the four 2025 workbooks by age, event, industry and occupation, \
and the 2024 Key Statistical Measures (KSM) values quoted in Tucker and Keefe's 2026 report. \
Analysis unit is country-year and jurisdiction-year aggregate counts; no individual records; no \
exposure denominator (no full-time-equivalent employment), so no incidence rate per 100,000 \
worker is computed. Main analyses: log-linear OLS trends (annual % change), start-to-end % change, \
peak/trough, accepted fatalities per 10,000 accepted lost-time claims, 14 sensitivity scenarios \
(10 for claims: published 1982-2025, 1982-2023, 1993-2025, 1993-2023, KSM-corrected 2024, QC 2022 \
neighbour-mean replacement, ON 2024 replacement, both replacements, KSM plus QC replacement, QC \
replacement 1993-2025; 4 for fatalities: published 1993-2025, 1993-2019, 1993-2023, KSM-corrected \
2024), jurisdiction-level comparison of NWISP vs KSM 2024, sigma convergence and beta convergence \
and concentration (top-3 share, HHI), and 2025 structural mismatch across age, event, industry and \
occupation (shares, deaths per 10,000 claims, Spearman rank correlation between fatality counts \
and claim counts, top-5 overlap). All deterministic Python 3.14; analysis plan pre-locked in the \
stage 2 directory. Main results: accepted lost-time claims fell from 479,558 in 1982 to 273,076 in \
2025 (-43.06%, -2.05%/yr, R2 0.760; peak 620,979 in 1989, trough 232,629 in 2015), while accepted \
fatalities rose from 758 in 1993 to 970 in 2025 (+27.97%, +0.81%/yr, R2 0.4572; peak 1,098 in \
2005, trough 703 in 1996); over 1993-2025 claims fell 424,848 to 273,076 (-35.72%, -1.50%/yr, R2 \
0.5528) while fatalities rose 758 to 970; deaths per 10,000 lost-time claims rose from 17.842 \
(1993) to 35.521 (2025), peaking at 40.569 in 2010; log-level Pearson correlation -0.484, \
year-on-year log-change correlation 0.094. Sensitivity: 1982-start claim scenarios -2.05% to \
-2.24%/yr, 1993-start scenarios -1.50% to -1.79%/yr; fatality scenarios +0.81% to +0.91%/yr; \
2024 KSM vs NWISP difference moves the full-period claim slope by about 0.07 percentage points. \
Jurisdictions: all 11 claim-comparable jurisdictions fell (BC -16.75% smallest to NL -62.53% \
largest; annual -0.87% BC to -2.66% ON); among 10 fatality-comparable jurisdictions 5 rose (NL \
+54.55%, QC +91.79%, ON +8.56%, AB +87.01%, BC +11.29%) and 5 fell (NS -32.50%, NB -7.14%, MB \
-40.00%, SK -18.18%, NT/NU -20.00%); PE and YT had X-suppressed 1993 fatalities (X = cell <= 3 \
suppressed, 55 X cells total: PE 21, YT 25, NT/NU 9); 2025 deaths per 10,000 claims ranged from \
MB 10.72 to PE 76.27 (about 7-fold), YT 373 claims in 2025 from 0 in 1982-1990. 2024 dual-source \
check: NWISP 342,714 vs KSM 267,199 lost-time claims (difference 75,515 = ON 71,781 + NL 2,960 + \
YT 774; ON and NL exactly 2.000x, other 9 jurisdictions identical); NWISP 1,046 vs KSM 1,042 \
fatalities (381 injury + 661 occupational disease), difference 4 = YT 2024. Anomalies: QC 2022 \
+57.49% then -34.51%, ON 2024 +99.32% then -46.43%, NL 2024 +86.40% then -50.84%, YT 2024 \
+110.90% then -51.81%, no official explanation found; treated as unexplained breaks in sensitivity. \
Convergence: sigma (ln claims) 1.626 in 1982-84 to 1.811 in 2023-25 (slope +0.00205, R2 0.1078), \
1.626 to 1.660 excluding YT (slope -0.00079, R2 0.0461); fatality sigma 1.231 to 1.422; beta \
slopes 0.0025 (R2 0.0002, n=11), 0.0104 (R2 0.0045, n=11) for claims and 0.1206 (R2 0.1394, n=10) \
for fatalities; top-3 share 76.8% to 76.1%, HHI 0.2300 to 0.2119. 2025 structure: fatalities top \
age 65+ 560 (57.73%) vs claims top 25-29 32,536 (11.91%), Spearman -0.218, top-5 overlap 1; \
fatalities top event exposure to harmful substances 620 (63.92%) vs claims top bodily reaction \
37.05% (101,179), Spearman 0.583 (0.452 excl. unclassified), overlap 4; fatalities top industry \
unclassified NC 198 (20.41%), top coded agriculture 183 (18.87%, 294.92 per 10,000) vs claims top \
health care 64,281 (23.54%), Spearman 0.528 (0.498), overlap 3; fatalities top occupation trades \
469 (48.35%) and claims top also trades 85,488 (31.31%), Spearman 0.273 (0.317), overlap 3, \
natural resources highest fatality ratio 136.72 per 10,000. Authors: Weihua Yang (first author) \
and Chengxuan Wang (second author, corresponding, 16263597@cumt.edu.cn), School of Safety \
Engineering, China University of Mining and Technology.

MANUSCRIPT METADATA: v2 has 295 lines, 44,290 bytes, 25,863 characters (22,269 non-space), \
SHA-256 7b6ac9aaacce36745b6ed43af5388e5f79f000e13bca6b63e0b8e7746ab77ae6 (v1 had 3 numeric wording \
errors in 2.2/2.3/3.3 corrected in v2 with only 3 lines changed; line numbers unchanged). Title 38 \
Chinese characters; Chinese abstract 496 characters including 288 Chinese characters with \
【目的】【方法】【结果】【结论】; English abstract about 300 words; 6 Chinese and English keywords; \
6 tables (Table 1 national trends; Table 2 sensitivity; Table 3 12 jurisdictions; Table 4 2024 \
NWISP vs KSM; Table 5 sigma/beta convergence; Table 6 2025 four-dimension structure) and 3 figures \
(Figure 1 national trends and per-10,000 ratio; Figure 2 jurisdiction changes; Figure 3 2025 \
structure); 17 references in first-appearance order with 3 journal self-citations ([14] 赵一归等 \
2025, [15] 焦宇等 2024, [16] 李敏等 2024), 2 reports ([1] AWCBC NWISP, [2] Tucker & Keefe), \
1 STROBE statement [17]. Declarations: ethics not applicable (public aggregate statistics); \
data & code availability currently says derived panels, analysis plan, scripts and results are \
stored in the author project directory and available from the corresponding author on request \
(NO public repository link yet); competing interests none; funding none; author contributions; \
AI-use disclosure. KNOWN GATE STATE (transparent): Numbers_traceability.md with 83 assertions PASS \
0 FAIL (check_numbers_v02.py cross-checking manuscript v2 against results_stage2.json and figure \
source CSVs); STROBE checklist 34 subitems: 29 applicable, 27 Reported (93.10%), 2 Partial (13c \
no data-flow diagram; 16a no 95% CI/interval estimates), 5 N/A - Reported coverage 93.10% is \
BELOW the 95% quality threshold, so these two Partial items must still be closed; writing_check \
pass (0 quotes, 0 dashes, 0 semicolons); gate_text FAIL 0 / WARN 0; writing-gate PASS (AI rate \
44.8 low, 2 limitation-flag hits non-blocking); paper_quality_gate 92/100 FAIL with the single \
FAIL being this Gate B report not yet generated; innovation self-assessment 34/40; figures 600 \
dpi PNG + TIFF with source CSV and captions matching v2. NOT YET DONE and planned next: close \
STROBE 13c/16a (country-cluster or year-block bootstrap intervals for main estimates and/or a \
data-flow diagram); public repository; double-column Word/PDF typesetting and Gate A/Gate C on \
typeset output; copyright transfer signatures. Also note a known typographic residue: line 1 of \
the v2 source file still reads "中文投稿稿 v1".

INSTRUCTIONS:
1. Answer the FOUR gate questions explicitly, each in 2-4 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (e.g., a plain table of the \
raw AWCBC Table 1 and Table 22 counts, or simply subtracting first and last year), and does the \
main analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (especially any causal, risk, \
"prevention priority", trend-divergence, convergence, under-reporting, or policy claim)?
   4. Would 中国安全科学学报 send it for review / accept its scope, and what would reviewers \
demand? Consider that this is a Canadian administrative aggregate-counts analysis in a Chinese \
safety journal, with no China data except three journal self-citations, and that the outcome is \
accepted workers' compensation counts rather than exposure-normalized rates.
2. List problems as P0 (must fix before submission; fatal to credibility or journal acceptance), \
P1 (should fix; material weakness), P2 (optional improvement), each item tight and concrete. If \
there is no P0, say so explicitly.
3. Check the manuscript against its own reported evidence: abstract numbers vs text vs Tables 1-6; \
trend percentages and per-10,000 arithmetic (479,558 to 273,076 = -43.06%, 758 to 970 = +27.97%, \
17.842 to 35.521, peak 40.569 in 2010, 2024 30.521 vs 38.997); sensitivity ranges and count of \
scenarios (14 = 10+4); jurisdiction changes and which 11/10 are comparable; 2024 dual-source \
closure (71,781 + 2,960 + 774 = 75,515; 1,046 - 1,042 = 4 = YT); sigma/beta values and n; 2025 \
structure shares, per-10,000 ratios, Spearman values and top-5 overlaps; reference numbering and \
self-citation placement; whether STROBE Partial items 13c and 16a and the "available on request" \
data statement and the "v1" header line are acceptable for this journal.
4. Do NOT invent literature or numbers. Quote short Chinese phrases where useful.
5. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), \
and the top 3 concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 1400 words. Required structure:
## Answers to four gate questions
## Problems (P0 / P1 / P2)
## Verdict
## Top 3 fixes

--- MANUSCRIPT (Chinese submission manuscript v2, 中国安全科学学报) ---
"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the ADVERSARIAL reviewer. Your primary job is to attack the manuscript: \
try to refute its main claims, question the data and definitions (accepted counts without exposure \
denominator, ecological design, compensation-coverage differences across jurisdictions, X \
suppression, unexplained 2022/2024 breaks, dual-source discrepancy), identify fatal flaws and \
overclaims (e.g., calling a count-based ratio "risk", treating convergence tests on 10-12 units \
as strong evidence), and test whether it deserves publication in 中国安全科学学报. Be skeptical \
but fair; every objection must cite the manuscript text or numbers.\n\n""",
    "zhipu": """ROLE ASSIGNMENT: You are the VERIFICATION reviewer. Your primary job is to audit internal coherence: \
check abstract numbers against text and Tables 1-6, every arithmetic claim (percent changes, \
per-10,000 ratios, 2024 dual-source sums and multiples, sensitivity ranges, sigma/beta values, \
2025 structure shares, per-10,000 category ratios, Spearman correlations, top-5 overlaps, ranking \
statements), jurisdiction comparability counts, reference numbering and self-citations, and \
whether the journal's requirements (abstract length, keywords 5-8, 10+ references, 7-8 pages) are \
met or pending. Report any mismatch you can verify from the text; do not invent numbers.\n\n""",
    "kimi": """ROLE ASSIGNMENT: You are an INDEPENDENT third-vendor reviewer. Give a fresh, balanced assessment of \
the study's contribution, validity, and fit to 中国安全科学学报, focusing on whether aligning the two \
NWISP series over 44 years, the per-10,000-claim fatality ratio, the sigma/beta convergence analysis \
and the 2024 NWISP-vs-KSM reconciliation are a genuine, non-trivial addition over the raw AWCBC \
report, and whether the study meets the journal's scope and quality expectations.\n\n""",
}


def build():
    ms = open(MS, encoding="utf-8").read()
    ms_bytes = open(MS, "rb").read()
    print("manuscript", len(ms), "chars", len(ms_bytes), "bytes",
          "sha256", hashlib.sha256(ms_bytes).hexdigest())
    for role, head in ROLE_HEAD.items():
        prompt = head + COMMON + ms
        out = os.path.join(OUT_DIR, "gateB_zh_v1_prompt_%s.txt" % role)
        open(out, "w", encoding="utf-8", newline="\n").write(prompt)
        print(role, "prompt chars", len(prompt), "bytes", len(prompt.encode("utf-8")),
              "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest(), "->", out)


if __name__ == "__main__":
    build()
