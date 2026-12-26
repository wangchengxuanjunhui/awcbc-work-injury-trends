# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v3_AJIM.md from v2 checklist, updating manuscript
and title-page hashes, the v3 change log, and the evidence notes for gate-B fixes."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

D3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势")
HERE = Path(__file__).resolve().parent
V2 = D3 / "STROBE_checklist_en_v2_AJIM.md"
V3 = D3 / "STROBE_checklist_en_v3_AJIM.md"
MS_V3 = D3 / "Manuscript_en_v3_AJIM.md"
TP_V2 = D3 / "Title_Page_AJIM_v2.md"
META = HERE / "build_strobe_en_v3_ajim_meta.json"

text = V2.read_text(encoding="utf-8")
ms_sha = hashlib.sha256(MS_V3.read_bytes()).hexdigest()
tp_sha = hashlib.sha256(TP_V2.read_bytes()).hexdigest()
tp_lines = len(TP_V2.read_text(encoding="utf-8").splitlines())
assert ms_sha == "aa5bd375806730e5749c7d0ea01fc1378cc93916673442f9bff823cefde7de47", ms_sha
assert tp_sha == "cbadad98f632f5a8bbfd36a8b13bc4c611cf1eb7fe04268fb01976490c35dd38", tp_sha

REPL = [
    ("# Supplementary Checklist · STROBE Statement Checklist (English, v2)",
     "# Supplementary Checklist · STROBE Statement Checklist (English, v3)"),
    ("- **Manuscript:** `论文流水线/阶段3-AWCBC索赔死亡趋势/Manuscript_en_v2_AJIM.md` (blinded main document for American Journal of Industrial Medicine, 272 lines, SHA-256 cd481fc8a02ae4f4f0fc91adfc5ea9d4b8f8bac80dc7d154ec81fedd97689f89).",
     f"- **Manuscript:** `论文流水线/阶段3-AWCBC索赔死亡趋势/Manuscript_en_v3_AJIM.md` (blinded main document for American Journal of Industrial Medicine, 272 lines, SHA-256 {ms_sha})."),
    ("- **Separate title page:** `Title_Page_AJIM_v1.md` (37 lines, SHA-256 786ebac9a40bb588c6494994308a6da8acd6bea34231e79f28b4e87389c1f7f9).",
     f"- **Separate title page:** `Title_Page_AJIM_v2.md` ({tp_lines} lines, SHA-256 {tp_sha})."),
    ("- In v2, 1a is Reported because Abstract Methods L11 now names the design (descriptive ecological analysis, restated in Methods L53). The structured abstract is 244 words, 248 with labels, under the 250-word limit. No subitem is Partial.",
     "- In v3, 1a remains Reported because Abstract Methods L11 names the design (descriptive ecological analysis, restated in Methods L53). The structured abstract is 246 words, 250 with labels, under the 250-word limit. No subitem is Partial. Gate-B v1 fixes (P0-1 blinding and accepted P1 items) are mapped to items 9, 12e, 16a, 19, and 20 below."),
    ("Line numbers refer to `Manuscript_en_v1_AJIM.md` unless marked as Title Page. L means line.",
     "Line numbers refer to `Manuscript_en_v3_AJIM.md` unless marked as Title Page. L means line."),
    ("| 1a | Indicate the study design with a commonly used term in the title or the abstract | Title L3; Abstract L9–L17; design term in Abstract Methods L11 and Methods L53 | Reported | Abstract Methods L11 opens with \"This descriptive ecological analysis used\" and Methods L53 states that the study is a descriptive ecological analysis of publicly available aggregate administrative statistics. The structured abstract is 244 words (248 with labels), within the 250-word limit. |",
     "| 1a | Indicate the study design with a commonly used term in the title or the abstract | Title L3; Abstract L9–L17; design term in Abstract Methods L11 and Methods L53 | Reported | Abstract Methods L11 opens with \"This descriptive ecological analysis used\" and Methods L53 states that the study is a descriptive ecological analysis of publicly available aggregate administrative statistics. The structured abstract is 246 words (250 with labels), within the 250-word limit. |"),
    ("| 9 | Describe any efforts to address potential sources of bias | L35 (suppression and historical restatement); L37 (dual source); L43 (14 sensitivity scenarios); L45 (anomalous years and public source search); L204 | Reported | Underreporting, X suppression, definitional breaks, cross-source differences, historical restatement, provisional 2025 values, and coverage differences are addressed. |",
     "| 9 | Describe any efforts to address potential sources of bias | L35 (suppression and historical restatement); L37 (dual source); L43 (14 sensitivity scenarios and NWISP main-series rationale); L45 (anomalous years and public source search); L59 and L182 (two interval definitions for the fatality trend); L204 | Reported | Underreporting, X suppression, definitional breaks, cross-source differences, historical restatement, provisional 2025 values, coverage differences, and the choice of the NWISP main series are addressed; the long-term fatality rise is framed as a point-estimate pattern rather than a confirmed trend. |"),
    ("| 12e | Describe any sensitivity analyses | L43 (10 lost-time claim and 4 fatality scenarios); L73–L94; L121–L133; L204 | Reported | Fourteen scenarios cover KSM correction for 2024, adjacent-year replacement for QC 2022 and ON 2024, window restrictions, the through-2023 endpoint, and dual-source reconciliation. Sigma excluding YT is also reported in Table 5 L143–L155. |",
     "| 12e | Describe any sensitivity analyses | L43 (10 lost-time claim and 4 fatality scenarios; main-series rationale with slopes −2.05%, −2.12%, and −2.24%); L73–L94; L121–L133; L204 | Reported | Fourteen scenarios cover KSM correction for 2024, adjacent-year replacement for QC 2022 and ON 2024, window restrictions, the through-2023 endpoint, and dual-source reconciliation. L43 states why the NWISP published values remain the main series and reports the full-period lost-time claim slopes across the published, KSM-corrected, and through-2023 series. Sigma excluding YT is also reported in Table 5 L143–L155. |"),
    ("| 16a | Give unadjusted estimates and, if applicable, confounder-adjusted estimates, with precision, and state which confounders were adjusted for | L41 (bootstrap and Newey-West); L47 (sigma and beta intervals); L59 and L69; L137 and L155; L182; L210 | Reported | Unadjusted point estimates and 95% intervals are fully reported. There is no covariate adjustment. Fatal sigma uses 9–12 positive jurisdictions per year and limited power is stated (L137, L155, L204). |",
     "| 16a | Give unadjusted estimates and, if applicable, confounder-adjusted estimates, with precision, and state which confounders were adjusted for | L41 (bootstrap and Newey-West); L47 (sigma and beta intervals); L59 and L69; L137 and L155; L182; L210 | Reported | Unadjusted point estimates and 95% intervals are fully reported. There is no covariate adjustment. For the fatality trend, L59 and L182 report the pre-specified moving-block bootstrap 95% CI (−0.12% to +1.34%) and the Newey-West (3-year lag) 95% CI (+0.39% to +1.23%) side by side (also Table 1 note L69) and frame the long-term rise as a point-estimate pattern rather than a confirmed trend. Fatal sigma uses 9–12 positive jurisdictions per year, beta convergence uses 10–11 jurisdictions, and low power is stated (L137, L155, L204). |"),
    ("| 19 | Discuss limitations, including potential bias or imprecision | L204 (seven limitations); L35; L37; L53 | Reported | Limitations cover acceptance counts as distinct from incidence, underreporting, unexplained breakpoints, 55 X cells, coverage differences, single-year structure, small beta samples with limited power, and ecological limits. |",
     "| 19 | Discuss limitations, including potential bias or imprecision | L204 (seven limitations); L35; L37; L53 | Reported | Limitations cover acceptance counts as distinct from incidence, underreporting, unexplained breakpoints, 55 X cells, coverage differences, single-year structure, small beta samples with limited power, NL and ON definitional differences affecting sigma dispersion, and ecological limits. |"),
    ("| 20 | Give a cautious overall interpretation considering objectives, limitations, multiplicity, similar studies, and other evidence | L53; L182–L194; L198–L206; L49 | Reported | No causal inference is drawn. Four competing explanations with testable implications are presented. Policy implications are described as monitoring signals. |",
     "| 20 | Give a cautious overall interpretation considering objectives, limitations, multiplicity, similar studies, and other evidence | L53; L159; L182–L194; L198–L206; L49 | Reported | No causal inference is drawn. L159 defines structural mismatch as rank-order inconsistency of the two acceptance count distributions and not a difference in risk. Four competing explanations with testable implications are presented, and policy implications are described as monitoring signals. |"),
    ("| 22 | Give the source of funding and the role of funders for the present study | Title Page L21 (funding) and L33 (reporting guideline); manuscript L218–L224 | Reported | The author received no funding, and there is no funder role. Data availability (L218–L220) and the ethics statement (L222–L224) are in the blinded manuscript, while funding is on the separate title page required by AJIM. |",
     "| 22 | Give the source of funding and the role of funders for the present study | Title Page L21 (funding) and L33 (reporting guideline); manuscript L218–L224; Title Page L29 (data availability repository link) | Reported | The author received no funding, and there is no funder role. The blinded manuscript Data Availability Statement (L218–L220) states that the repository link is provided on the separate title page (Title Page L29), and the ethics statement (L222–L224) is in the blinded manuscript; funding is on the separate title page required by AJIM. |"),
]

new = text
for idx, (old, rep) in enumerate(REPL):
    assert new.count(old) == 1, ("replace count", idx, new.count(old), old[:70])
    new = new.replace(old, rep, 1)

# Replace the v2 change-log section with v3 change log covering v2 and v3
old_log_start = "## 3. Change log from v1"
old_log_end = "## 4. Audit notes"
i0 = new.index(old_log_start)
i1 = new.index(old_log_end)
new_log = """## 3. Change log from v1 to v3

- v2: Abstract Methods L11 added the study design ("This descriptive ecological analysis used..."), and L9, L13 and the Methods sentence were shortened to stay within the 250-word limit. Abstract length went from 245 words (249 with labels) in v1 to 244 words (248 with labels) in v2.
- v3 (gate-B v1 fixes): the blinded main document Data Availability Statement (L220) removes the repository URL that contained the author's user name and now points to the separate title page (P0-1). L11, L13, L15, L43, L59, L137, L155, L159, L182, L200, L204, L206 and L220 were edited; no other line changed.
- v3 accepted P1 items: L43 adds the NWISP main-series rationale and the sensitivity slopes; L59 and L182 report the moving-block bootstrap and Newey-West fatality intervals side by side and frame the long-term rise as a point-estimate pattern; L159 defines structural mismatch as rank-order inconsistency of the two acceptance count distributions; L13 and L15 state point estimates and accepted counts; L200 replaces "looks more like" with "is consistent with"; L137 and L204 state the low power of the convergence tests and the NL/ON definitional difference.
- v3 P2 items: beta convergence is marked exploratory (L137, L155), and a public changelog of definition changes is suggested (L206). The abstract is now 246 words (250 with labels), within the 250-word limit.
- No study value, table, figure, reference, or conclusion was changed. The manuscript keeps 272 lines, so every line anchor from v1 and v2 remains valid. Subitem 1a remains Reported: 29 Reported, 0 Partial, 5 Not applicable, applicable coverage 29/29 = 100%.

"""
new = new[:i0] + new_log + new[i1:]

lines = new.splitlines()
rows = []
for ln, line in enumerate(lines, 1):
    if line.startswith("|"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and re.fullmatch(r"\d+[a-z]?", cells[0]):
            rows.append(cells)
assert len(rows) == 34, len(rows)
assert all(len(r) == 5 for r in rows), [len(r) for r in rows]
status = {}
for r in rows:
    status[r[3]] = status.get(r[3], 0) + 1
assert status == {"Reported": 29, "Not applicable": 5}, status
row1a = [r for r in rows if r[0] == "1a"][0]
assert row1a[3] == "Reported" and "Abstract Methods L11" in row1a[2]
assert "246 words (250 with labels)" in row1a[4]

V3.write_text(new, encoding="utf-8", newline="\n")
meta = {
    "source": str(V2),
    "output": str(V3),
    "bytes": V3.stat().st_size,
    "sha256": hashlib.sha256(V3.read_bytes()).hexdigest(),
    "lines": len(lines),
    "manuscript_sha256": ms_sha,
    "title_page_sha256": tp_sha,
    "title_page_lines": tp_lines,
    "status_counts": status,
    "row_1a": row1a,
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
