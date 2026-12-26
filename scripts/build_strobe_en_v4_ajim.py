# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v4_AJIM.md from v3 checklist, updating manuscript
and title-page hashes, the v4 change log, abstract word counts and evidence notes
for the four adopted gate-B v3 P1 items (P1-A to P1-D)."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

D3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势")
HERE = Path(__file__).resolve().parent
V3 = D3 / "STROBE_checklist_en_v3_AJIM.md"
V4 = D3 / "STROBE_checklist_en_v4_AJIM.md"
MS_V4 = D3 / "Manuscript_en_v4_AJIM.md"
TP_V3 = D3 / "Title_Page_AJIM_v3.md"
META = HERE / "build_strobe_en_v4_ajim_meta.json"

text = V3.read_text(encoding="utf-8")
ms_sha = hashlib.sha256(MS_V4.read_bytes()).hexdigest()
tp_sha = hashlib.sha256(TP_V3.read_bytes()).hexdigest()
tp_lines = len(TP_V3.read_text(encoding="utf-8").splitlines())
assert ms_sha == "a742030ca619412689ab6caf1cdbaea65a1df09889f9e17cfc444c8b0d3bfa23", ms_sha
assert tp_sha == "e8afdd7188c271b001fb51e25e77d898e5848e5e5373b51addeb68a8e71fa8d4", tp_sha

REPL = [
    ("# Supplementary Checklist · STROBE Statement Checklist (English, v3)",
     "# Supplementary Checklist · STROBE Statement Checklist (English, v4)"),
    ("- **Manuscript:** `论文流水线/阶段3-AWCBC索赔死亡趋势/Manuscript_en_v3_AJIM.md` (blinded main document for American Journal of Industrial Medicine, 272 lines, SHA-256 aa5bd375806730e5749c7d0ea01fc1378cc93916673442f9bff823cefde7de47).",
     f"- **Manuscript:** `论文流水线/阶段3-AWCBC索赔死亡趋势/Manuscript_en_v4_AJIM.md` (blinded main document for American Journal of Industrial Medicine, 272 lines, SHA-256 {ms_sha})."),
    ("- **Separate title page:** `Title_Page_AJIM_v2.md` (37 lines, SHA-256 cbadad98f632f5a8bbfd36a8b13bc4c611cf1eb7fe04268fb01976490c35dd38).",
     f"- **Separate title page:** `Title_Page_AJIM_v3.md` ({tp_lines} lines, SHA-256 {tp_sha})."),
    ("- In v3, 1a remains Reported because Abstract Methods L11 names the design (descriptive ecological analysis, restated in Methods L53). The structured abstract is 246 words, 250 with labels, under the 250-word limit. No subitem is Partial. Gate-B v1 fixes (P0-1 blinding and accepted P1 items) are mapped to items 9, 12e, 16a, 19, and 20 below.",
     "- In v4, 1a remains Reported because Abstract Methods L11 names the design (descriptive ecological analysis, restated in Methods L53). The structured abstract is 245 words, 249 with labels, under the 250-word limit. No subitem is Partial. Gate-B v3 re-review fixes (P1-A to P1-D) are mapped in the change log below."),
    ("Line numbers refer to `Manuscript_en_v3_AJIM.md` unless marked as Title Page. L means line.",
     "Line numbers refer to `Manuscript_en_v4_AJIM.md` unless marked as Title Page. L means line."),
    ("| 1a | Indicate the study design with a commonly used term in the title or the abstract | Title L3; Abstract L9–L17; design term in Abstract Methods L11 and Methods L53 | Reported | Abstract Methods L11 opens with \"This descriptive ecological analysis used\" and Methods L53 states that the study is a descriptive ecological analysis of publicly available aggregate administrative statistics. The structured abstract is 246 words (250 with labels), within the 250-word limit. |",
     "| 1a | Indicate the study design with a commonly used term in the title or the abstract | Title L3; Abstract L9–L17; design term in Abstract Methods L11 and Methods L53 | Reported | Abstract Methods L11 opens with \"This descriptive ecological analysis used\" and Methods L53 states that the study is a descriptive ecological analysis of publicly available aggregate administrative statistics. The structured abstract is 245 words (249 with labels), within the 250-word limit. |"),
    ("Unadjusted point estimates and 95% intervals are fully reported. There is no covariate adjustment. For the fatality trend, L59 and L182 report the pre-specified moving-block bootstrap 95% CI (−0.12% to +1.34%) and the Newey-West (3-year lag) 95% CI (+0.39% to +1.23%) side by side (also Table 1 note L69) and frame the long-term rise as a point-estimate pattern rather than a confirmed trend. Fatal sigma uses 9–12 positive jurisdictions per year, beta convergence uses 10–11 jurisdictions, and low power is stated (L137, L155, L204). |",
     "Unadjusted point estimates and 95% intervals are fully reported. There is no covariate adjustment. For the fatality trend, L59 and L182 report the pre-specified moving-block bootstrap 95% CI (−0.12% to +1.34%) and the Newey-West (3-year lag) 95% CI (+0.39% to +1.23%) side by side (also Table 1 note L69) and frame the long-term rise as a point-estimate pattern rather than a confirmed trend. The Table 3 note (L117) states that the endpoint change and the log-linear annual change can have opposite signs for non-monotonic or fluctuating series, and the abstract Results (L13) states that no evidence of sigma or beta convergence was found. Fatal sigma uses 9–12 positive jurisdictions per year, beta convergence uses 10–11 jurisdictions, and low power is stated (L137, L155, L204). |"),
]

new = text
for idx, (old, rep) in enumerate(REPL):
    assert new.count(old) == 1, ("replace count", idx, new.count(old), old[:70])
    new = new.replace(old, rep, 1)

old_log_start = "## 3. Change log from v1 to v3"
old_log_end = "## 4. Audit notes"
i0 = new.index(old_log_start)
i1 = new.index(old_log_end)
new_log = """## 3. Change log from v1 to v4

- v2: Abstract Methods L11 added the study design ("This descriptive ecological analysis used..."), and L9, L13 and the Methods sentence were shortened to stay within the 250-word limit. Abstract length went from 245 words (249 with labels) in v1 to 244 words (248 with labels) in v2.
- v3 (gate-B v1 fixes): the blinded main document Data Availability Statement (L220) removes the repository URL that contained the author's user name and now points to the separate title page (P0-1). L11, L13, L15, L43, L59, L137, L155, L159, L182, L200, L204, L206 and L220 were edited; no other line changed. Abstract length became 246 words (250 with labels), within the 250-word limit.
- v4 (gate-B v3 re-review fixes, P1-A to P1-D): L13 changes "No sigma or beta convergence was found." to "No evidence of sigma or beta convergence was found." and L15 drops "in accepted counts" to keep the structured abstract within 250 words (now 245 words, 249 with labels). L210 adds "in point estimates" to Conclusion item 1. L117 (Table 3 note) adds that endpoint change compares the first and last years while the log-linear annual change is fitted across all years, so the two measures can have opposite signs for non-monotonic or fluctuating series. L200 marks the 2.000-fold ON/NL explanation as "unverified explanations such as ... pending official clarification". Five lines changed (L13, L15, L117, L200, L210); no other line changed.
- No study value, table, figure, reference, or conclusion direction was changed. The manuscript keeps 272 lines, so every line anchor from v1 to v3 remains valid. Subitem 1a remains Reported: 29 Reported, 0 Partial, 5 Not applicable, applicable coverage 29/29 = 100%.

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
assert "245 words (249 with labels)" in row1a[4]

V4.write_text(new, encoding="utf-8", newline="\n")
meta = {
    "source": str(V3),
    "output": str(V4),
    "bytes": V4.stat().st_size,
    "sha256": hashlib.sha256(V4.read_bytes()).hexdigest(),
    "lines": len(lines),
    "manuscript_sha256": ms_sha,
    "title_page_sha256": tp_sha,
    "title_page_lines": tp_lines,
    "status_counts": status,
    "row_1a": row1a,
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
