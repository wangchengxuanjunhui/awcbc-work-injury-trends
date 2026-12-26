# -*- coding: utf-8 -*-
"""Build Manuscript_en_v2_AJIM.md from v1 with one STROBE 1a fix:
add the study-design term ("descriptive ecological analysis") to the Abstract
Methods paragraph (L11) and stay within the 250-word structured-abstract limit
by compressing three phrases in the abstract. Only lines 9, 11, 13 change;
line count stays 272 so every existing STROBE line anchor remains valid."""
import hashlib
import io
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

D3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势")
HERE = Path(__file__).resolve().parent
V1 = D3 / "Manuscript_en_v1_AJIM.md"
V2 = D3 / "Manuscript_en_v2_AJIM.md"
META = HERE / "build_manuscript_en_v2_ajim_meta.json"

V1_SHA = "18498adbe4accb7477ed99423b7a9bdda1ff39cf9f297d8f95e681b1e11efa77"

v1_bytes = V1.read_bytes()
v1_sha = hashlib.sha256(v1_bytes).hexdigest()
assert v1_sha == V1_SHA, ("v1 changed", v1_sha)
s = v1_bytes.decode("utf-8")

EDITS = [
    ("L9_background",
     "jurisdictions are published in the same annual report, yet",
     "jurisdictions share the same annual report, yet"),
    ("L11_methods",
     "**Methods:** We analyzed publicly available aggregate counts from the Association of Workers' Compensation Boards of Canada National Work Injury, Disease and Fatality Statistics (lost-time claims, 1982–2025; fatalities, 1993–2025) and four 2025 structure workbooks. Log-linear trends with moving-block bootstrap 95% confidence intervals (CIs), sensitivity analyses, a 2024 cross-source comparison with Key Statistical Measures (KSM), sigma and beta convergence tests, and Spearman correlations were used.",
     "**Methods:** This descriptive ecological analysis used publicly available aggregate counts from the Association of Workers' Compensation Boards of Canada National Work Injury, Disease and Fatality Statistics (lost-time claims, 1982–2025; fatalities, 1993–2025) and four 2025 structure workbooks, with log-linear trends and moving-block bootstrap 95% confidence intervals (CIs), sensitivity analyses, a 2024 cross-source comparison with Key Statistical Measures (KSM), sigma and beta convergence tests, and Spearman correlations."),
    ("L13_results",
     "The accepted fatality-to-lost-time-claim count ratio (not the same claims) rose",
     "The fatality-to-lost-time-claim count ratio (not the same claims) rose"),
]

new = s
for tag, old, rep in EDITS:
    assert new.count(old) == 1, (tag, "old count", new.count(old))
    new = new.replace(old, rep, 1)


def abstract_counts(text):
    ab = text.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
    lab = len(re.findall(r"[A-Za-z0-9][^\s]*", ab))
    cl = ab
    for x in ["**Background:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
        cl = cl.replace(x, "")
    nol = len(re.findall(r"[A-Za-z0-9][^\s]*", cl))
    return lab, nol


v1_lab, v1_nol = abstract_counts(s)
v2_lab, v2_nol = abstract_counts(new)
assert v2_lab <= 250 and v2_nol <= 250, (v2_lab, v2_nol)

old_lines = s.splitlines()
new_lines = new.splitlines()
assert len(old_lines) == len(new_lines) == 272, (len(old_lines), len(new_lines))
changed = [i + 1 for i, (a, b) in enumerate(zip(old_lines, new_lines)) if a != b]
assert changed == [9, 11, 13], changed

V2.write_text(new, encoding="utf-8", newline="\n")
b = V2.read_bytes()
meta = {
    "source": str(V1),
    "source_sha256": v1_sha,
    "output": str(V2),
    "output_bytes": len(b),
    "output_sha256": hashlib.sha256(b).hexdigest(),
    "lines": len(new_lines),
    "changed_lines": changed,
    "abstract_words_without_labels_v1": v1_nol,
    "abstract_words_with_labels_v1": v1_lab,
    "abstract_words_without_labels_v2": v2_nol,
    "abstract_words_with_labels_v2": v2_lab,
    "design_term_in_abstract_methods": "**Methods:** This descriptive ecological analysis used" in new_lines[10],
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
