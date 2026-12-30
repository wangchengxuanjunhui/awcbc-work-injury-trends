# -*- coding: utf-8 -*-
"""Assemble Manuscript_en_v1_HealthReports.md (R-04 U1, Health Reports Methodological Insights).

Prose of the U1 rewrite lives in draft_en_v1_healthreports.md (U1 draft);
Tables 1-6, References 1-19 and Figure legends are carried over verbatim from
Manuscript_en_v4_AJIM.md so that U1 touches only the text (positioning,
structure, compression, voice, What this paper adds) and U2 can rebuild the
tables/figures and references without ambiguity.
"""
import hashlib
import io
import json
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = BASE / "阶段3-AWCBC索赔死亡趋势"
SRC = BASE / "_src" / "round015_awcbc" / "retreat_r04"
DRAFT = SRC / "draft_en_v1_healthreports.md"
V4 = D3 / "Manuscript_en_v4_AJIM.md"
OUT = D3 / "Manuscript_en_v1_HealthReports.md"
META = SRC / "build_en_v1_healthreports_meta.json"

v4_lines = io.open(V4, encoding="utf-8").read().splitlines()


def block(a, b):
    return "\n".join(v4_lines[a - 1:b]).strip()


TABLES = {
    "T1": block(61, 69),
    "T2": block(75, 94),
    "T3": block(100, 117),
    "T4": block(123, 133),
    "T5": block(139, 155),
    "T6": block(167, 176),
}
REFS = block(226, 264)
FIGLEG = block(266, len(v4_lines))
assert REFS.startswith("## References") and REFS.count("\n") == 38, REFS.count("\n")
assert FIGLEG.startswith("## Figure Legends") and "**Figure 3**" in FIGLEG

raw = io.open(DRAFT, encoding="utf-8").read().replace("\r\n", "\n")

# insert table blocks right after the matching results paragraph
anchors = [
    ("National trends and the fatality-to-lost-time-claim count ratio are shown in Table 1 and Figure 1.", "T1"),
    ("All 14 sensitivity scenarios are shown in Table 2.", "T2"),
    ("Changes across the 12 jurisdictions are shown in Table 3 and Figure 2.", "T3"),
    ("Table 4 compares the 2024 NWISP and KSM values jurisdiction by jurisdiction.", "T4"),
    ("Table 5 presents convergence and concentration.", "T5"),
    ("For occupation, the top category was trades, transport and equipment operators and related occupations", "T6"),
]

blocks = raw.split("\n\n")
for anchor, key in anchors:
    idx = [i for i, b in enumerate(blocks) if b.startswith(anchor)]
    assert len(idx) == 1, (anchor, idx)
    i = idx[0]
    blocks.insert(i + 1, TABLES[key])

out = "\n\n".join(blocks)
out = out.rstrip() + "\n\n" + REFS + "\n\n" + FIGLEG + "\n"
out = out.replace("\r\n", "\n")
OUT.write_text(out, encoding="utf-8", newline="\n")

def count_words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9][^\s]*", text))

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

meta = {
    "output": str(OUT),
    "output_bytes": OUT.stat().st_size,
    "output_sha256": hashlib.sha256(OUT.read_bytes()).hexdigest(),
    "lines": len(out.splitlines()),
    "abstract_words_without_labels": count_words(ab_clean),
    "abstract_words_with_labels": count_words(ab),
    "main_text_words": count_words(" ".join(kept)),
    "tables": len(re.findall(r"^Table \d+ [A-Z]", out, flags=re.M)),
    "figures": len(re.findall(r"^\*\*Figure \d\*\*", out, flags=re.M)),
    "references": len([l for l in REFS.splitlines() if re.match(r"^\d+\.\s", l)]),
    "source_v4_sha256": hashlib.sha256(V4.read_bytes()).hexdigest(),
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
