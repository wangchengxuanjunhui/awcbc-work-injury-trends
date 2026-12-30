# -*- coding: utf-8 -*-
"""Assemble Manuscript_en_v3_HealthReports.md (R-04 U3, Health Reports Methodological Insights).

Inputs:
  - draft_en_v3_healthreports.md (produced by make_draft_v3_healthreports.py from draft v2)
  - Manuscript_en_v4_AJIM.md (frozen source of the four main tables and figure legends)
Writes:
  - 阶段3-AWCBC索赔死亡趋势/Manuscript_en_v3_HealthReports.md
  - build_en_v3_healthreports_meta.json
"""
import hashlib
import io
import json
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = BASE / "阶段3-AWCBC索赔死亡趋势"
SRC = BASE / "_src" / "round015_awcbc" / "retreat_r04"
DRAFT_V3 = SRC / "draft_en_v3_healthreports.md"
V4 = D3 / "Manuscript_en_v4_AJIM.md"
OUT = D3 / "Manuscript_en_v3_HealthReports.md"
META = SRC / "build_en_v3_healthreports_meta.json"

v4_lines = io.open(V4, encoding="utf-8").read().splitlines()


def block(a, b):
    return "\n".join(v4_lines[a - 1:b]).strip()


TABLES_V4 = {
    "T1": block(61, 69),
    "T3": block(100, 117),
    "T4": block(123, 133),
    "T6": block(167, 176),
}
FIGLEG_V4 = block(266, len(v4_lines))
assert "**Figure 3**" in FIGLEG_V4 and "**Figure 1**" in FIGLEG_V4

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

15. Statistics Canada. Table 14-10-0463-01: Work absence of full-time employees by geography, annual. Statistics Canada; 2025. doi:10.25318/1410046301-eng

16. Statistics Canada. Table 14-10-0327-01: Labour force characteristics by sex and detailed age group, annual. Statistics Canada; 2019. doi:10.25318/1410032701-eng

17. Antonipillai V, Ng E, Baumann A, Crea-Arsenio M, Kohen D. Work precarity, employment characteristics and health among Canada's long-term care and seniors' home workers during the COVID-19 pandemic. Health Rep. 2024;35(2):3-16. doi:10.25318/82-003-x202400200001-eng"""

T_MAIN_1 = TABLES_V4["T1"]
T_MAIN_2 = TABLES_V4["T3"].replace("Table 3 Changes in accepted", "Table 2 Changes in accepted", 1)
T_MAIN_3 = TABLES_V4["T4"].replace("Table 4 Jurisdiction-level", "Table 3 Jurisdiction-level", 1)
T_MAIN_4 = TABLES_V4["T6"].replace("Table 6 Structural mismatch", "Table 4 Structural mismatch", 1)
assert T_MAIN_2.startswith("Table 2 Changes")
assert T_MAIN_3.startswith("Table 3 Jurisdiction")
assert T_MAIN_4.startswith("Table 4 Structural")

draft = io.open(DRAFT_V3, encoding="utf-8").read().replace("\r\n", "\n")
assert "Supplementary Table S4" in draft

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

# Update the companion pointer in Supplementary Tables S2 and S3 from v2 to v3
# (content rows and notes unchanged).
V2_SHA = "3ce59cd51c102ba02b16defa617c4942bdbda23f27657b44a9d9dbe29c06c477"
OLD_PTR = ("**Companion manuscript:** `Manuscript_en_v2_HealthReports.md` "
           "(Health Reports, Methodological Insights; R-04 U2; SHA-256 `%s`)." % V2_SHA)
NEW_PTR = ("**Companion manuscript:** `Manuscript_en_v3_HealthReports.md` "
           "(Health Reports, Methodological Insights; R-04 U2 tables, companion pointer updated in U3; "
           "SHA-256 `%s`)." % sha_out)
sup_hashes = {}
for sup in (D3 / "Supplementary_Table_S2_HealthReports.md", D3 / "Supplementary_Table_S3_HealthReports.md"):
    txt = sup.read_text(encoding="utf-8").replace("\r\n", "\n")
    out_lines = []
    replaced = False
    for line in txt.splitlines():
        if line.startswith("**Companion manuscript:**"):
            out_lines.append(NEW_PTR)
            replaced = True
        else:
            out_lines.append(line)
    assert replaced, sup
    txt = "\n".join(out_lines) + "\n"
    assert NEW_PTR in txt, sup
    sup.write_text(txt, encoding="utf-8", newline="\n")
    sup_hashes[sup.name] = hashlib.sha256(sup.read_bytes()).hexdigest()


def count_words(text: str) -> int:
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
    "chars_lf": len(out),
    "abstract_words_without_labels": count_words(ab_clean),
    "abstract_words_with_labels": count_words(ab),
    "main_text_words": main_words,
    "main_text_words_without_citation_tokens": main_words_nocite,
    "main_tables": len(re.findall(r"^Table \d+ [A-Z]", out, flags=re.M)),
    "figures": len(re.findall(r"^\*\*Figure \d\*\*", out, flags=re.M)),
    "references": len([l for l in REF_LIST.splitlines() if re.match(r"^\d+\.\s", l)]),
    "source_v4_sha256": hashlib.sha256(V4.read_bytes()).hexdigest(),
    "supplementary_hashes": sup_hashes,
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
