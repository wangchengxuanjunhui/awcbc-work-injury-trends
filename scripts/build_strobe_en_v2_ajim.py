# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v2_AJIM.md from the v1 checklist: subitem 1a is
upgraded to Reported after Manuscript_en_v2_AJIM.md adds the design term to
Abstract Methods; line anchors are unchanged because v2 keeps 272 lines."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

D3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势")
HERE = Path(__file__).resolve().parent
V1 = D3 / "STROBE_checklist_en_v1_AJIM.md"
V2 = D3 / "STROBE_checklist_en_v2_AJIM.md"
MS_V2 = D3 / "Manuscript_en_v2_AJIM.md"
TP = D3 / "Title_Page_AJIM_v1.md"
META = HERE / "build_strobe_en_v2_ajim_meta.json"

text = V1.read_text(encoding="utf-8")
ms_sha = hashlib.sha256(MS_V2.read_bytes()).hexdigest()
tp_sha = hashlib.sha256(TP.read_bytes()).hexdigest()

REPL = [
    ("# Supplementary Checklist · STROBE Statement Checklist (English, v1)",
     "# Supplementary Checklist · STROBE Statement Checklist (English, v2)"),
    ("- **Manuscript:** `论文流水线/阶段3-AWCBC索赔死亡趋势/Manuscript_en_v1_AJIM.md` (blinded main document for American Journal of Industrial Medicine, 272 lines, SHA-256 18498adbe4accb7477ed99423b7a9bdda1ff39cf9f297d8f95e681b1e11efa77).",
     f"- **Manuscript:** `论文流水线/阶段3-AWCBC索赔死亡趋势/Manuscript_en_v2_AJIM.md` (blinded main document for American Journal of Industrial Medicine, 272 lines, SHA-256 {ms_sha})."),
    ("| Reported | 28 | 96.6% |", "| Reported | 29 | 100% |"),
    ("| Partial | 1 | 3.4% |", "| Partial | 0 | 0.0% |"),
    ("- Reported coverage of applicable subitems is 28/29 = 96.6%, which meets the minimum threshold of 95%.\n- One subitem, 1a, is Partial: the title and abstract describe the long-term trend analyses but do not name the study design with a common term; the design is named in Methods L53 as a descriptive ecological analysis. This should be corrected in the next manuscript version.",
     "- Reported coverage of applicable subitems is 29/29 = 100%, which meets the minimum threshold of 95%. Measured against all 34 subitems, 29 are Reported (85.3%) and 5 are Not applicable.\n- In v2, 1a is Reported because Abstract Methods L11 now names the design (descriptive ecological analysis, restated in Methods L53). The structured abstract is 244 words, 248 with labels, under the 250-word limit. No subitem is Partial."),
    ("| 1a | Indicate the study design with a commonly used term in the title or the abstract | Title L3; Abstract L9–L17; design term in Methods L53 | Partial | The title and abstract describe long-term trends, jurisdictional divergence, and structure but do not name the design with a common term. L53 calls the study a descriptive ecological analysis. The next version should add this term to Abstract Methods without exceeding the 250-word limit. |",
     "| 1a | Indicate the study design with a commonly used term in the title or the abstract | Title L3; Abstract L9–L17; design term in Abstract Methods L11 and Methods L53 | Reported | Abstract Methods L11 opens with \"This descriptive ecological analysis used\" and Methods L53 states that the study is a descriptive ecological analysis of publicly available aggregate administrative statistics. The structured abstract is 244 words (248 with labels), within the 250-word limit. |"),
    ("## 3. Open item for the next manuscript version\n\n- **1a Partial:** In `Manuscript_en_v1_AJIM.md` the design is named only in Methods L53 (\"descriptive ecological analysis\"). In the next version, add a design term to Abstract Methods L11, for example \"In this descriptive ecological analysis, we analyzed...\" The structured abstract is currently 245 words including labels 249 words, with a 250-word limit; the wording change must be offset to remain within the limit. After that change, recheck 1a and rerun the checklist.",
     "## 3. Change log from v1\n\n- Abstract Methods L11 now names the study design (\"This descriptive ecological analysis used...\"), and L9, L13 and the Methods sentence were shortened to stay within the 250-word limit: \"are published in\" became \"share\" at L9, \"The accepted\" was dropped before \"fatality-to-lost-time-claim count ratio\" at L13, and the closing \"were used\" was folded into the sentence. Abstract length went from 245 words (249 with labels) in v1 to 244 words (248 with labels) in v2.\n- No study value, table, figure, reference, or conclusion was changed. The manuscript keeps 272 lines, so every line anchor from v1 remains valid.\n- Subitem 1a moved from Partial to Reported: 29 Reported, 0 Partial, 5 Not applicable, applicable coverage 29/29 = 100%."),
    ("- The 34 subitems contain 28 Reported, 1 Partial, and 5 Not applicable. Applicable coverage is 28/29 = 96.6%.",
     "- The 34 subitems contain 29 Reported, 0 Partial, and 5 Not applicable. Applicable coverage is 29/29 = 100%; 29/34 = 85.3% of all subitems are Reported."),
]

new = text
for old, rep in REPL:
    assert new.count(old) == 1, ("replace count", new.count(old), old[:60])
    new = new.replace(old, rep, 1)

lines = new.splitlines()
assert len(lines) == 76, len(lines)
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

V2.write_text(new, encoding="utf-8", newline="\n")
meta = {
    "source": str(V1),
    "output": str(V2),
    "bytes": V2.stat().st_size,
    "sha256": hashlib.sha256(V2.read_bytes()).hexdigest(),
    "lines": len(lines),
    "manuscript_sha256": ms_sha,
    "title_page_sha256": tp_sha,
    "status_counts": status,
    "row_1a": row1a,
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
