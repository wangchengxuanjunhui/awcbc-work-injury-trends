# -*- coding: utf-8 -*-
"""Build the Gate B v3 (re-review) independent multi-vendor review prompts for
round-015 candidate 3 (AWCBC 12 Canadian workers' compensation jurisdictions,
accepted lost-time claims 1982-2025 and accepted fatalities 1993-2025),
English submission manuscript v3 for American Journal of Industrial Medicine
(AJIM, Wiley-Liss).

Four vendors, four roles:
  deepseek (adversarial, original), kimi (independent third, original),
  zhipu (verification, original), newvendor (new-vendor independent, v3 round).
Writes prompts into 阶段3-AWCBC索赔死亡趋势/.
"""
import hashlib
import os

STAGE3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势"
MS = os.path.join(STAGE3, "Manuscript_en_v3_AJIM.md")
OUT_DIR = STAGE3

COMMON = """You are a peer reviewer conducting Gate B (independent, adversarial, multi-vendor) RE-REVIEW of a revised \
manuscript (v3) for American Journal of Industrial Medicine (AJIM; Wiley-Liss; ISSN 0271-3586, eISSN 1097-0274; SCIE + \
MEDLINE + Scopus; JCR Q2 in Public, Environmental & Occupational Health, rank 193/443 per a secondary source checked \
2026-12-27 pending Clarivate confirmation, Chinese Academy of Sciences partition pending; JIF 2.4; acceptance rate \
26%; median submission to first decision 3 days; subscription route has no mandatory APC). Aims & Scope (Wiley \
website, 2026-12-27): the Journal considers reports of original research, review articles, instructive case reports, \
and analyses of policy in the fields of occupational and environmental health and safety; its goals are to advance \
and disseminate knowledge, promote research and foster the prevention of disease and injury; specific topics include \
occupational disease, environmental disease, pesticides, cancer, occupational epidemiology, environmental \
epidemiology, disease surveillance systems, ergonomics, dust diseases, lead poisoning, neurotoxicology, and \
endocrine disruptors. Author Guidelines (Wiley website, 2026-12-27): original research published as Research \
Article; structured abstract of 250 words with Background, Methods, Results, and Conclusions; five to ten keywords \
after the abstract; text order Introduction, Materials and Methods, Results, and Discussion; no length restriction \
for Research Articles; AMA style references in numerical order (up to six authors all listed, more than six list \
first three then et al.); the manuscript text must be fully blinded for review with no author names or \
institutional information; a separate title page is required; a Conflict of Interest Disclosure Form is required at \
submission; a data availability statement is required and data sharing is expected; submission through Wiley \
Research Exchange; subscription route no mandatory APC, optional open access price not a fixed published amount \
(verify at submission), plan black-and-white print figures to avoid color charges.

STUDY SUMMARY: This is a descriptive ecological analysis of publicly available aggregate administrative counts \
from the Association of Workers' Compensation Boards of Canada (AWCBC) National Work Injury, Disease and Fatality \
Statistics (NWISP) program, covering 12 Canadian provincial and territorial workers' compensation jurisdictions. \
Two series are analyzed together for the first time: accepted lost-time claims 1982-2025 (Table 1 of the 2023-2025 \
report) and accepted fatalities 1993-2025 (Table 22 of the same report; cells <=3 suppressed as X), plus four 2025 \
structure workbooks (age, event, industry, occupation), and a 2024 cross-source comparison with the AWCBC Key \
Statistical Measures (KSM) reported in Tucker and Keefe (2026). Methods: log-linear trends with moving-block \
bootstrap 95% CIs (block length 4, 10,000 resamples, seed 20261226); 14 sensitivity scenarios (10 lost-time claim, \
4 fatality); same-window fatality-to-lost-time-claim count ratio (per 10,000 accepted lost-time claims; numerator \
and denominator are not the same claims); sigma convergence (sample SD of log values) and beta convergence \
(regression of log growth on initial log level); concentration (top-three share, HHI); 2025 Spearman rank \
correlations between category counts and top-five overlap across four dimensions. Key findings: accepted lost-time \
claims declined from 479,558 (1982) to 273,076 (2025) (-43.06%; -2.05% per year; 95% CI -3.21% to -1.47%; R2 0.760) \
while accepted fatalities rose from 758 (1993) to 970 (2025) (+27.97%; +0.81% per year; 95% CI -0.12% to +1.34%; \
R2 0.4572, interval includes zero); the count ratio rose from 17.842 to 35.521 (peak 40.569 in 2010); among 10 \
comparable jurisdictions fatalities rose in 5 and fell in 5, with Quebec and Alberta contributing 89.62% of the \
national net increase; no sigma or beta convergence was found; in 2024 NWISP lost-time claims exceeded KSM by \
75,515 (exactly ON and NL each 2.000 times KSM plus Yukon 774) and 2024 NWISP fatalities exceeded KSM by 4 (the \
Yukon fatalities); in 2025 workers aged 65 years or older accounted for 57.73% of fatalities and harmful-substance \
exposure events for 63.92%, whereas lost-time claims concentrated at ages 25-29 years (11.91%) and in bodily \
reaction and exertion (37.05%); all four dimensions showed structural mismatch (top-five overlap 1, 4, 3, 3; age \
Spearman -0.218). The manuscript repeatedly states that accepted counts are not incidence rates, that no employment \
denominator is available for 1982-2025, that the numerator and denominator of the ratio are not the same claims, \
that it is a descriptive ecological analysis that does not estimate individual risk or causal effects, and that \
2025 structure is a single-year cross-section.

AJIM V3 MANUSCRIPT METADATA: blinded main document, 272 lines, 68,688 bytes, SHA-256 \
aa5bd375806730e5749c7d0ea01fc1378cc93916673442f9bff823cefde7de47. Structured abstract 246 words without labels \
(250 with labels; limit 250) with Background/Methods/Results/Conclusions; 6 keywords; 19 references in AMA numeric \
order cited strictly in first-appearance order 1-19, including 4 AJIM self-citations [4] Odes et al 2026, [6] Sears \
et al 2022, [12] Macpherson et al 2022, [13] McLeod et al 2024 (each cited substantially in the body), 3 Chinese \
safety-science papers [16]-[18] kept for a methodological comparison paragraph, and STROBE [19]; 6 tables (Table 1 \
national trends, Table 2 fourteen sensitivity scenarios, Table 3 twelve jurisdictions, Table 4 2024 NWISP vs KSM, \
Table 5 sigma/beta convergence, Table 6 2025 structural mismatch) and 3 black-and-white 600 dpi figures (Figure 1 \
national trends and ratio, Figure 2 jurisdictional changes, Figure 3 four-dimensional structure), figure legends at \
the end. Data Availability Statement (line 220) now states the derived panels, scripts, seeds, results, figures and \
reconciliation files are in a public repository and that the repository link is on the separate title page to \
preserve blinding; it carries no URL. A separate Title Page v2 exists for submission (not part of the blinded \
manuscript): author Chengxuan Wang (single author, B.Eng. candidate), School of Safety Engineering, China \
University of Mining and Technology, corresponding email 16263597@cumt.edu.cn, ORCID 0009-0002-9609-2968, plus \
contributions, funding (none), competing interests (none), disclaimers, the public repository link, and abstract word \
counts 246/250. An English STROBE checklist v3 exists (34 sub-items: 29 Reported, 0 Partial, 5 Not applicable; \
non-N/A coverage 29/29 = 100%) and a Supplementary Table S1 records the data screening flow. A signed AJIM Conflict \
of Interest Disclosure Form v1 exists (nothing to disclose).

V1 TO V2 TO V3 CHANGE: v2 (earlier round) changed only three abstract Methods phrases (lines 9, 11, 13) to add the \
design term and stay within 250 words; no number changed. v3 responds to the first-round Gate B review and changed \
13 lines of v2 (11, 13, 15, 43, 59, 137, 155, 159, 182, 200, 204, 206, 220), keeping the line count at 272 and \
changing no number, no table, no figure legend, no reference and no conclusion number. Claimed v3 changes (verify \
independently; do not assume correct):
  P0-1 fix: line 220 Data Availability removed the GitHub URL that contained the author's full name as username \
(moved to the separate Title Page v2 line 29); the blinded main document should contain no github, username, author \
name, affiliation, email or ORCID.
  P1-1 (partly accepted): line 43 now justifies the NWISP published main series as a same-source 44-year series and \
reports the KSM-corrected-2024 and through-2023 sensitivity slopes for lost-time claims (-2.05%, -2.12%, -2.24%); \
main series unchanged.
  P1-2: lines 59 and 182 report both the moving-block bootstrap 95% CI (-0.12% to +1.34%, pre-specified primary \
interval) and the Newey-West 3-year-lag 95% CI (+0.39% to +1.23%), and frame the fatality rise as a point-estimate \
pattern rather than a confirmed trend.
  P1-3: line 159 defines structural mismatch only as rank-order inconsistency of the two acceptance count \
distributions (low top-five overlap, low or negative Spearman), not a risk difference; lines 13 and 15 abstract add \
point estimates and accepted counts qualifiers.
  P1-4 (partly accepted): line 59 states the count ratio is only the relative magnitude of two acceptance counts, not \
a risk measure.
  P1-5: line 13 abstract Results now reads accepted fatalities rose in point estimates from 758 in 1993 to 970 in \
2025; abstract word count is now 246 without labels / 250 with labels.
  P1-6: line 200 changed looks more like ... than to is consistent with ... rather than.
  P1-7: lines 137 and 204 state the beta sample is only 10-11 jurisdictions, the sigma series 9-12 jurisdictions per \
year, convergence tests have low power, no convergence does not exclude true convergence, and the NL and ON \
definition difference (no permanent disability without lost time) affects sigma dispersion.
  P2: lines 137 and 155 mark beta convergence as exploratory; line 206 adds a suggestion for publicly maintained \
count-definition change logs.

PRIOR GATE EVIDENCE FOR V3 (claimed by authors; verify independently, do not assume correct): number reconciliation \
script verify_manuscript_en_v3_ajim.py 52 checks 0 failures (including G1-G9 fix checks, blind-text assertions, \
abstract word count 246/250, 272 lines unchanged); STROBE verification script verify_strobe_en_v3_ajim.py 201 checks \
0 failures; title page verification script 39 checks 0 failures; writing_check passed (0 straight quotes, 0 em dashes, \
0 semicolons, 0 ellipses); gate_text FAIL 0 / WARN 0; writing-gate PASS (AI rate 58.4 low, no blocking or warning \
items); paper_quality_gate PASS 100/100 (innovation 40/40, academic 30/30, quality 30/30).

INSTRUCTIONS:
1. P0 clearance check first: inspect line 220 and search the whole blinded manuscript text yourself for github, \
username, author name, affiliation, email or ORCID. State explicitly whether the single P0 from the first round \
(GitHub URL with identifying username in the blinded main document) is cleared. Also check whether moving the link \
to the Title Page leaves the Data Availability Statement and STROBE item 22 internally coherent.
2. Verify each claimed v3 fix (P1-1 to P1-7 and P2 items) is actually present and coherent in the text: quote the \
line or table evidence, and flag any fix that is missing, self-contradictory, or created a new inconsistency or \
overclaim. Do not take the change log on trust.
3. Answer the FOUR gate questions explicitly, each in 2-4 sentences:
   1. Contribution in one sentence: is it supported by the evidence actually shown?
   2. How much stronger is it than the simplest reasonable benchmark (e.g., a reader simply opening the AWCBC annual \
report tables or a plain descriptive table of national/jurisdictional counts and percentages), and does the main \
analysis contain the appropriate comparison?
   3. Do the conclusions exceed what the evidence supports (especially any causal, trend, "decline", "increase", \
"mismatch", "divergence", "stable" or policy claim)? Pay attention to the fatality trend whose bootstrap CI includes \
zero, the count ratio not being a rate, the ecological design, the single-year 2025 structure, the 2.000-fold 2024 \
NWISP/KSM difference with no official explanation, and the X-suppressed cells.
   4. Would AJIM send it for review and accept it as within scope, and what would AJIM reviewers demand? Consider \
that AJIM publishes occupational epidemiology and disease surveillance research, has no length limit but a \
250-word structured abstract and fully blinded main text, and values research that advances prevention of disease \
and injury; also consider whether a purely descriptive, denominator-free ecological analysis of administrative \
acceptance counts without individual inference is competitive at AJIM (26% acceptance), and whether the paper \
positions itself adequately against AJIM's readership.
4. Independently audit internal consistency from the text itself: abstract vs text vs Tables 1-6; arithmetic (for \
example 479,558 to 273,076 = -43.06%; 424,848 to 273,076 = -35.72%; 758 to 970 = +27.97%; ratio 17.842 to 35.521 = \
+99.09%; 190/212 = 89.62%; 71,781 + 2,960 + 774 = 75,515; 143,562 vs 71,781 = 2.000; 5,920 vs 2,960 = 2.000; \
342,714 - 267,199 = 75,515; 1,046 - 1,042 = 4; the sum of component categories equals totals; jurisdiction counts); \
definitions and limitations consistent throughout (lost-time claims not incidence rates; ratio numerator and \
denominator not the same claims; X cells missing not zero; YT 1982-1990 zero so 11-jurisdiction change and \
balanced sigma sample; 10 comparable fatality jurisdictions; n = 9-12 for fatality sigma and 9 to 12 per year; \
2025 provisional); sample-flow arithmetic; whether the 10 per-2025 structure categories are used consistently; \
reference numbering and whether cited studies are used accurately; adherence to AJIM format (structured abstract \
250 words, 5-10 keywords, order Introduction/Materials and Methods/Results/Discussion, AMA numeric references, \
blinded main text, separate title page, COI form, data availability, STROBE); anonymity; figure legends \
self-contained; STROBE statement pointer.
5. List any REMAINING problems as P0 (must fix before submission; fatal to credibility or journal acceptance), P1 \
(should fix; material weakness), P2 (optional improvement), each item tight and concrete with the evidence (line or \
table). If there is no P0, say explicitly "No P0".
6. Check journal fit for AJIM: scope, abstract 250-word limit, blinded main document, separate title page, COI \
form, data availability, STROBE, AMA, >=3 AJIM self-citations adequate and substantive, black-and-white figures; \
whether the topic and framing fit AJIM's readership.
7. Do NOT invent literature or numbers. If something cannot be verified from the text provided, say it is \
unverifiable.
8. Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), and the top 3 \
concrete fixes (or state that no further mandatory fix is needed).

Keep the whole answer under 1500 words. Required structure:
## P0 clearance check
## Verification of v3 fixes
## Answers to four gate questions
## Internal consistency and format checks
## Problems (P0 / P1 / P2)
## Journal fit (AJIM)
## Verdict
## Top 3 fixes

--- MANUSCRIPT (English submission manuscript v3, blinded main document, American Journal of Industrial Medicine) ---

"""

ROLE_HEAD = {
    "deepseek": """ROLE ASSIGNMENT: You are the ADVERSARIAL reviewer (you also reviewed the first round). Your primary job \
is to attack the revised manuscript: try to refute its main claims, check whether the v3 fixes genuinely neutralize \
the earlier weaknesses or merely add disclaimers, look for overclaims, hidden confounding, denominator and \
measurement problems, whether the two-series comparison (lost-time claims vs accepted fatalities) is meaningful or \
is a comparison of non-comparable administrative counts, whether the 2024 NWISP/KSM difference and 2022/2024 jumps \
are handled defensibly, whether the 2025 structure analysis is overinterpreted, and whether the paper is too \
descriptive for AJIM. Be skeptical but fair; every objection must cite the manuscript text or numbers.\n\n""",
    "kimi": """ROLE ASSIGNMENT: You are an INDEPENDENT third-vendor reviewer (you also reviewed the first round). Give a \
fresh, balanced assessment of the study's contribution, validity and fit to AJIM, focusing on whether the combined \
analysis (aligned two-series trends, jurisdictional divergence and convergence tests, 2024 cross-source \
reconciliation, 2025 four-dimensional structure) is a genuine, non-trivial addition over AWCBC annual report tables \
and existing Canadian compensation literature, whether claims stay within the descriptive ecological evidence, \
whether the v3 revisions are adequate, and whether the study meets AJIM's scope and quality expectations.\n\n""",
    "zhipu": """ROLE ASSIGNMENT: You are the VERIFICATION reviewer (you also reviewed the first round). Your primary job \
is to audit internal coherence and verify the revision: check the P0 blinding fix and the claimed v3 changes line \
by line, the abstract numbers against the text and Tables 1-6, the reported arithmetic and sums, the definitions of \
the count ratio and denominators, the sample sizes and exclusion rules (YT, PE, X cells, 9-12 per year), reference \
numbering and self-citations, blinded manuscript anonymity, abstract word count (246/250), and whether the \
AJIM/STROBE format items are met. Report any mismatch you can verify; do not invent numbers.\n\n""",
    "newvendor": """ROLE ASSIGNMENT: You are the NEW-VENDOR independent reviewer (first independent read; you did not \
see earlier rounds). Give a fresh, impartial evaluation of whether the v3 manuscript is internally consistent, \
whether the first-round blinding problem is now fixed, whether its conclusions stay within its descriptive \
evidence, whether the jurisdictional divergence/convergence and 2025 structural mismatch analyses are substantive \
rather than decorative, and whether the paper fits AJIM. Audit the abstract-text-table consistency and key \
arithmetic from the text yourself; verify the claimed v3 fixes yourself; report any mismatch you can verify and do \
not invent numbers.\n\n""",
}


def build():
    ms_bytes = open(MS, "rb").read()
    ms = ms_bytes.decode("utf-8")
    print("manuscript", len(ms), "chars", len(ms_bytes), "bytes",
          "sha256", hashlib.sha256(ms_bytes).hexdigest())
    for role, head in ROLE_HEAD.items():
        prompt = head + COMMON + ms
        out = os.path.join(OUT_DIR, "gateB_en_v3_ajim_prompt_%s.txt" % role)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(prompt)
        print(role, "prompt chars", len(prompt),
              "sha256", hashlib.sha256(prompt.encode("utf-8")).hexdigest(), "->", os.path.basename(out))


if __name__ == "__main__":
    build()
