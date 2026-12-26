# -*- coding: utf-8 -*-
"""Build Manuscript_en_v4_AJIM.md from v3, fixing the four adopted P1 items of
the gate-B v3 re-review (对抗自审_en_v3_AJIM.md section 4).

Edits (all inside existing lines; line count stays 272 so STROBE line anchors hold):
- P1-A: Abstract Results "No sigma or beta convergence was found." ->
  "No evidence of sigma or beta convergence was found." and compress three words
  in Abstract Conclusions ("in accepted counts") to stay within 250 words incl. labels.
- P1-B: Conclusion item 1 adds "in point estimates" after "rose".
- P1-C: Table 3 note adds a sentence explaining that change (first vs last year) and
  the log-linear annual change (fitted across all years) can have opposite signs
  for non-monotonic or fluctuating series.
- P1-D: L200 adds "unverified explanations such as" and "pending official clarification"
  around the 2.000-fold ON/NL explanation.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

D3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势")
HERE = Path(__file__).resolve().parent
V3 = D3 / "Manuscript_en_v3_AJIM.md"
V4 = D3 / "Manuscript_en_v4_AJIM.md"
META = HERE / "build_manuscript_en_v4_ajim_meta.json"

V3_SHA = "aa5bd375806730e5749c7d0ea01fc1378cc93916673442f9bff823cefde7de47"

v3_bytes = V3.read_bytes()
v3_sha = hashlib.sha256(v3_bytes).hexdigest()
assert v3_sha == V3_SHA, ("v3 changed", v3_sha)
s = v3_bytes.decode("utf-8")

EDITS = [
    ("L13_P1A_evidence_of",
     "No sigma or beta convergence was found.",
     "No evidence of sigma or beta convergence was found."),
    ("L15_P1A_trim_words",
     "alongside jurisdictional heterogeneity and structural mismatch in accepted counts.",
     "alongside jurisdictional heterogeneity and structural mismatch."),
    ("L210_P1B_point_estimates",
     "while accepted fatalities rose from 758 in 1993 to 970 in 2025",
     "while accepted fatalities rose in point estimates from 758 in 1993 to 970 in 2025"),
    ("L117_P1C_table3_note",
     "The last column is the 2025 fatality-to-lost-time-claim count ratio; the numerator and denominator are not the same claims.",
     "The last column is the 2025 fatality-to-lost-time-claim count ratio; the numerator and denominator are not the same claims. Because change compares the first and last years and the annual change is fitted across all years, the two measures can have opposite signs for non-monotonic or fluctuating series."),
    ("L200_P1D_unverified",
     "The exact 2.000-fold relationship for ON and NL in 2024 is consistent with a data version, double counting, or definitional adjustment rather than a change in true risk.",
     "The exact 2.000-fold relationship for ON and NL in 2024 is consistent with unverified explanations such as a data version, double counting, or definitional adjustment rather than a change in true risk, pending official clarification."),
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


v3_lab, v3_nol = abstract_counts(s)
v4_lab, v4_nol = abstract_counts(new)
assert v4_lab <= 250 and v4_nol <= 250, (v4_nol, v4_lab)

old_lines = s.splitlines()
new_lines = new.splitlines()
assert len(old_lines) == len(new_lines) == 272, (len(old_lines), len(new_lines))
changed = [i + 1 for i, (a, b) in enumerate(zip(old_lines, new_lines)) if a != b]
assert changed == [13, 15, 117, 200, 210], changed

# blinding guards: no repository URL, user name, author identity or contact in main text
body = new.split("## References", 1)[0]
forbidden = ["github", "wangchengxuanjunhui", "Chengxuan", "Weihua", "Xuzhou", "cumt.edu.cn",
             "China University of Mining", "ORCID", "0009-0002-9609-2968", "School of Safety Engineering"]
leaks = [w for w in forbidden if w.lower() in body.lower()]
assert not leaks, ("blinding leak", leaks)
assert "separate title page" in new_lines[219]
assert "public repository" in new_lines[219]

V4.write_text(new, encoding="utf-8", newline="\n")
b = V4.read_bytes()
meta = {
    "source": str(V3),
    "source_sha256": v3_sha,
    "output": str(V4),
    "output_bytes": len(b),
    "output_sha256": hashlib.sha256(b).hexdigest(),
    "lines": len(new_lines),
    "changed_lines": changed,
    "abstract_words_without_labels_v3": v3_nol,
    "abstract_words_with_labels_v3": v3_lab,
    "abstract_words_without_labels_v4": v4_nol,
    "abstract_words_with_labels_v4": v4_lab,
    "blinding_leaks": leaks,
    "edits_applied": [e[0] for e in EDITS],
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
