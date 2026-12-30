# -*- coding: utf-8 -*-
"""Build Manuscript_en_v2_HealthReports.md (R-04 U2, Health Reports Methodological Insights).

U2 changes (relative to v1):
  1. Main display items reduced from 9 (6 tables + 3 figures) to 7 (4 tables + 3 figures):
     old Table 2 (sensitivity scenarios) -> Supplementary Table S2
     old Table 5 (convergence and concentration) -> Supplementary Table S3
     old Table 3 -> Table 2, old Table 4 -> Table 3, old Table 6 -> Table 4 (titles renumbered in text)
  2. References converted to Vancouver superscript numeric style:
     4 AJIM self-citations removed (Odes 2026, Sears 2022, Macpherson 2022, McLeod 2024)
     and 3 out-of-scope Chinese safety-journal references removed (old refs 16-18)
     3 Health Reports self-citations added (Christopher 2024, Liu 2026, Antonipillai 2024)
     final reference list: 15 entries, numbered by first citation in the text.
  3. In-text citations converted from AMA brackets [n] to superscript markers <sup>n</sup>
     (true superscript runs are produced from these markers in the DOCX proof build).

All table bodies and notes, and all figure legends, are carried over from
Manuscript_en_v4_AJIM.md verbatim except the table number/title prefix.
"""
import hashlib
import io
import json
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = BASE / "阶段3-AWCBC索赔死亡趋势"
SRC = BASE / "_src" / "round015_awcbc" / "retreat_r04"
DRAFT_V1 = SRC / "draft_en_v1_healthreports.md"
DRAFT_V2 = SRC / "draft_en_v2_healthreports.md"
V4 = D3 / "Manuscript_en_v4_AJIM.md"
OUT = D3 / "Manuscript_en_v2_HealthReports.md"
SUP_S2 = D3 / "Supplementary_Table_S2_HealthReports.md"
SUP_S3 = D3 / "Supplementary_Table_S3_HealthReports.md"
META = SRC / "build_en_v2_healthreports_meta.json"

v4_lines = io.open(V4, encoding="utf-8").read().splitlines()


def block(a, b):
    return "\n".join(v4_lines[a - 1:b]).strip()


TABLES_V4 = {
    "T1": block(61, 69),
    "T2": block(75, 94),
    "T3": block(100, 117),
    "T4": block(123, 133),
    "T5": block(139, 155),
    "T6": block(167, 176),
}
FIGLEG_V4 = block(266, len(v4_lines))
assert "**Figure 3**" in FIGLEG_V4 and "**Figure 1**" in FIGLEG_V4

raw = io.open(DRAFT_V1, encoding="utf-8").read().replace("\r\n", "\n")

REPLACEMENTS = [
    ("> English manuscript v1 (Health Reports, Methodological Insights; U1 draft)",
     "> English manuscript v2 (Health Reports, Methodological Insights; U2 tables, figures and references)",
     1),
    ("accepted fatalities from 1993.[1] Because",
     "accepted fatalities from 1993.<sup>1</sup> Because",
     1),
    ("The 2026 report by Tucker and Keefe compared AWCBC and Key Statistical Measures (KSM) data for 2020 to 2024 and cited an estimate that underreporting of work injuries in Canada may reach about 40%.[2] Reporting definitions themselves can dominate apparent trends,[3] and claims series can serve as a surveillance tool only when the stability and boundaries of the claims definition are made explicit.[4] Previous Canadian research has described an ageing profile of compensated musculoskeletal injuries,[5] the sensitivity of rate estimates for older workers to exposure denominators and reporting thresholds,[6] declines in lost-time claims,[7-9] low compensation rates for occupational cancer,[10] productivity losses from occupational cancer,[11] differences in claim rates between within-province and out-of-province workers,[12] and the relationship between regulatory inspections and claim rates.[13] Criticism of lost-time injury rates as institutionally constructed measures,[14] work on pension outcomes among injured workers,[15] and analyses of long-term safety governance and accident composition in other systems[16-18] carry the same methodological message: administrative injury statistics are shaped by definitions and institutions.",
     "The 2026 report by Tucker and Keefe compared AWCBC and Key Statistical Measures (KSM) data for 2020 to 2024 and cited an estimate that underreporting of work injuries in Canada may reach about 40%.<sup>2</sup> Reporting definitions themselves can dominate apparent trends,<sup>3</sup> so the stability and boundaries of a claims definition need to be made explicit before counts are used for surveillance. Previous Canadian research has described an ageing profile of compensated musculoskeletal injuries,<sup>4</sup> declines in lost-time claims,<sup>5-7</sup> low compensation rates for occupational cancer,<sup>8</sup> productivity losses from occupational cancer,<sup>9</sup> and persistent criticism of lost-time injury rates as institutionally constructed measures.<sup>10</sup> Work on pension outcomes among injured workers<sup>11</sup> carries the same methodological message: administrative injury statistics are shaped by definitions and institutions. Canadian studies have documented occupational and sex differences in active commuting<sup>12</sup> and in suicide mortality by occupation and industry.<sup>13</sup>",
     1),
    ("statement.[19]", "statement.<sup>14</sup>", 2),
    ("2023–2025.[1]", "2023–2025.<sup>1</sup>", 1),
    ("disease.[1]", "disease.<sup>1</sup>", 1),
    ("deaths).[2]", "deaths).<sup>2</sup>", 1),
    ("All 14 sensitivity scenarios are shown in Table 2.",
     "All 14 sensitivity scenarios are shown in Supplementary Table S2.",
     1),
    ("Changes across the 12 jurisdictions are shown in Table 3 and Figure 2.",
     "Changes across the 12 jurisdictions are shown in Table 2 and Figure 2.",
     1),
    ("Table 4 compares the 2024 NWISP and KSM values jurisdiction by jurisdiction.",
     "Table 3 compares the 2024 NWISP and KSM values jurisdiction by jurisdiction.",
     1),
    ("Table 5 presents convergence and concentration.",
     "Supplementary Table S3 presents convergence and concentration.",
     1),
    ("Table 6 and Figure 3 compare the 2025 structures.",
     "Table 4 and Figure 3 compare the 2025 structures.",
     1),
    ("These findings are consistent with previous work. Canadian studies have reported an ageing profile of compensated musculoskeletal injuries and the sensitivity of rate estimates for older workers to exposure denominators and reporting thresholds.[5,6] The decline in accepted lost-time claims agrees with declines reported in Canadian claim series and rate analyses,[7,9] and the jurisdictional differences are consistent with evidence that provincial eligibility standards and adjudication policies shape claim counts.[9] The concentration of fatalities among the oldest age group and in harmful-substance exposure events is compatible with occupational disease forming the larger component of accepted fatalities, as indicated by the KSM decomposition into injury deaths and occupational disease deaths,[2] although the two components cannot be separated across the full NWISP fatality series. Claims data have been discussed as a surveillance source elsewhere,[4] and reporting definitions have been shown to affect apparent trends.[3] This audit adds an aligned, jurisdiction-by-jurisdiction account of what the two national series can and cannot support.",
     "These findings are consistent with previous work. Canadian studies have reported an ageing profile of compensated musculoskeletal injuries,<sup>4</sup> and the decline in accepted lost-time claims agrees with declines reported in Canadian claim series and rate analyses.<sup>5,7</sup> The jurisdictional differences are consistent with evidence that provincial eligibility standards and adjudication policies shape claim counts.<sup>7</sup> The concentration of fatalities among the oldest age group and in harmful-substance exposure events is compatible with occupational disease forming the larger component of accepted fatalities, as indicated by the KSM decomposition into injury deaths and occupational disease deaths,<sup>2</sup> although the two components cannot be separated across the full NWISP fatality series. Reporting definitions have been shown to affect apparent trends.<sup>3</sup> Occupational and sex differences in health behaviours<sup>12</sup> and suicide mortality by occupation and industry<sup>13</sup> indicate that worker health differs across occupational groups, and work precarity and employment characteristics are associated with health among long-term care workers.<sup>15</sup> This audit adds an aligned, jurisdiction-by-jurisdiction account of what the two national series can and cannot support.",
     1),
    ("40%.[2]", "40%.<sup>2</sup>", 1),
]

draft = raw
for old, new, n in REPLACEMENTS:
    cnt = draft.count(old)
    assert cnt == n, (old[:70], cnt, n)
    draft = draft.replace(old, new)

# no bracket numeric citations may remain
leftover = re.findall(r"\[\d+(?:[,\-–]\d+)*\]", draft)
assert not leftover, leftover
DRAFT_V2.write_text(draft, encoding="utf-8", newline="\n")

REF_LIST = """## References

1. Association of Workers' Compensation Boards of Canada. National Work Injury, Disease and Fatality Statistics 2023–2025. Association of Workers' Compensation Boards of Canada; 2026.

2. Tucker S, Keefe A. 2026 Report on Work Fatality and Injury Rates in Canada. University of Regina; 2026.

3. Ekimci Deniz F, Töreyin ZN, Akgün M. Asymmetric impact of the 2012 Occupational Health and Safety Law on occupational injury and disease reporting in Türkiye: an interrupted time series analysis with emphasis on emerging female occupational disease patterns. Scand J Work Environ Health. 2026. doi:10.5271/sjweh.4331

4. Macpherson RA, Lane TJ, Collie A, McLeod CB. Age, sex, and the changing disability burden of compensated work-related musculoskeletal disorders in Canada and Australia. BMC Public Health. 2018;18(1):758. doi:10.1186/s12889-018-5590-7

5. Habib Y, Mulla DM, Keir PJ. Work-related upper extremity and back injury claims across Canada from 2000–2019. Explor Musculoskelet Dis. 2026;4:1007125. doi:10.37349/emd.2026.1007125

6. Essien SK, Feng C, Trask C. General unemployment and serious workplace injury rates: workers compensation claims analysis from the Canadian province of Saskatchewan, 2007–2018. Can J Public Health. 2024;115(6):892-902. doi:10.17269/s41997-024-00952-z

7. Yassi A, Gilbert M, Cvitkovich Y. Trends in injuries, illnesses, and policies in Canadian healthcare workplaces. Can J Public Health. 2005;96(5):333-339. doi:10.1007/bf03404026

8. Kirkham TL, Koehoorn MW, McLeod CB, Demers PA. Surveillance of mesothelioma and workers' compensation in British Columbia, Canada. Occup Environ Med. 2010;68(1):30-35. doi:10.1136/oem.2009.048629

9. Wranik WD, Muir A, Hu M. Costs of productivity loss due to occupational cancer in Canada: estimation using claims data from Workers' Compensation Boards. Health Econ Rev. 2017;7(1):9. doi:10.1186/s13561-017-0145-7

10. Finkelstein R. Lost-Time Injury Rates: A Marxist Critique of Workers' Compensation Systems. Brill; 2022. doi:10.1163/9789004509689

11. MacEachen E, Hopwood P, Crouch MK. Retirement pension poverty among injured workers with long-term workers' compensation claims. Econ Labour Relat Rev. 2023;34(4):753-771. doi:10.1017/elr.2023.43

12. Christopher G, Biswas A, Lang JJ, Prince SJ. Occupational and sex differences in active commuting among Canadian workers from 2006 to 2016. Health Rep. 2024;35(9):3-15. doi:10.25318/82-003-x202400900001-eng

13. Liu L, Contreras G, Thompson W. Suicide mortality by occupation and industry in Canada: a population-based study, 2016 to 2023. Health Rep. 2026;37(12):20-39. doi:10.25318/82-003-x202601200002-eng

14. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. J Clin Epidemiol. 2008;61(4):344-349. doi:10.1016/j.jclinepi.2007.11.008

15. Antonipillai V, Ng E, Baumann A, Crea-Arsenio M, Kohen D. Work precarity, employment characteristics and health among Canada's long-term care and seniors' home workers during the COVID-19 pandemic. Health Rep. 2024;35(2):3-16. doi:10.25318/82-003-x202400200001-eng"""

# main display items: old T1 -> Table 1, old T3 -> Table 2, old T4 -> Table 3, old T6 -> Table 4
T_MAIN_1 = TABLES_V4["T1"]
T_MAIN_2 = TABLES_V4["T3"].replace("Table 3 Changes in accepted", "Table 2 Changes in accepted", 1)
T_MAIN_3 = TABLES_V4["T4"].replace("Table 4 Jurisdiction-level", "Table 3 Jurisdiction-level", 1)
T_MAIN_4 = TABLES_V4["T6"].replace("Table 6 Structural mismatch", "Table 4 Structural mismatch", 1)
assert T_MAIN_2.startswith("Table 2 Changes")
assert T_MAIN_3.startswith("Table 3 Jurisdiction")
assert T_MAIN_4.startswith("Table 4 Structural")

anchors = [
    ("National trends and the fatality-to-lost-time-claim count ratio are shown in Table 1 and Figure 1.", T_MAIN_1),
    ("Changes across the 12 jurisdictions are shown in Table 2 and Figure 2.", T_MAIN_2),
    ("Table 3 compares the 2024 NWISP and KSM values jurisdiction by jurisdiction.", T_MAIN_3),
    ("For occupation, the top category was trades, transport and equipment operators and related occupations", T_MAIN_4),
]

blocks = draft.split("\n\n")
for anchor, tbl in anchors:
    idx = [i for i, b in enumerate(blocks) if b.startswith(anchor)]
    assert len(idx) == 1, (anchor[:60], idx)
    blocks.insert(idx[0] + 1, tbl)

out = "\n\n".join(blocks).rstrip() + "\n\n" + REF_LIST + "\n\n" + FIGLEG_V4 + "\n"
out = out.replace("\r\n", "\n")
OUT.write_text(out, encoding="utf-8", newline="\n")
sha_out = hashlib.sha256(OUT.read_bytes()).hexdigest()

# supplementary tables S2 (old T2) and S3 (old T5)
S2_BLOCK = TABLES_V4["T2"].replace("Table 2 Sensitivity scenarios", "Supplementary Table S2 Sensitivity scenarios", 1)
S3_BLOCK = TABLES_V4["T5"].replace("Table 5 Sigma and beta", "Supplementary Table S3 Sigma and beta", 1)
assert S2_BLOCK.startswith("Supplementary Table S2") and S3_BLOCK.startswith("Supplementary Table S3")

sup_header = (
    "# Supplementary Material · Health Reports · {label}\n\n"
    "**Companion manuscript:** `Manuscript_en_v2_HealthReports.md` (Health Reports, Methodological Insights; R-04 U2; SHA-256 `{sha}`).\n"
)
SUP_S2.write_text(sup_header.format(label="Table S2", sha=sha_out) + "\n" + S2_BLOCK + "\n", encoding="utf-8", newline="\n")
SUP_S3.write_text(sup_header.format(label="Table S3", sha=sha_out) + "\n" + S3_BLOCK + "\n", encoding="utf-8", newline="\n")


def count_words(text: str) -> int:
    # count a superscript citation group as one token, as [n] was counted in v1
    t = re.sub(r"<sup>[^<]+</sup>", " 1 ", text)
    return len(re.findall(r"[A-Za-z0-9][^\s]*", t))


ab = out.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
ab_clean = ab
for lab in ["**Background:**", "**Data and methods:**", "**Results:**", "**Interpretation:**"]:
    ab_clean = ab_clean.replace(lab, "")
main = out.split("## Introduction", 1)[1].split("## Data Availability Statement", 1)[0]
kept = []
for l in main.splitlines():
    s = l.strip()
    if not s or s.startswith("#") or s.startswith("|") or s.startswith("Note:"):
        continue
    if re.match(r"^Table \d+ [A-Z]", s):
        continue
    kept.append(s)
main_words = count_words(" ".join(kept))
main_words_nocite = len(re.findall(r"[A-Za-z0-9][^\s]*", " ".join(kept)))
meta = {
    "output": str(OUT),
    "output_bytes": OUT.stat().st_size,
    "output_sha256": sha_out,
    "lines": len(out.splitlines()),
    "abstract_words_without_labels": count_words(ab_clean),
    "abstract_words_with_labels": count_words(ab),
    "main_text_words": main_words,
    "main_text_words_without_citation_tokens": main_words_nocite,
    "main_tables": len(re.findall(r"^Table \d+ [A-Z]", out, flags=re.M)),
    "figures": len(re.findall(r"^\*\*Figure \d\*\*", out, flags=re.M)),
    "references": len([l for l in REF_LIST.splitlines() if re.match(r"^\d+\.\s", l)]),
    "supplementary_s2_bytes": SUP_S2.stat().st_size,
    "supplementary_s2_sha256": hashlib.sha256(SUP_S2.read_bytes()).hexdigest(),
    "supplementary_s3_bytes": SUP_S3.stat().st_size,
    "supplementary_s3_sha256": hashlib.sha256(SUP_S3.read_bytes()).hexdigest(),
    "source_v4_sha256": hashlib.sha256(V4.read_bytes()).hexdigest(),
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
