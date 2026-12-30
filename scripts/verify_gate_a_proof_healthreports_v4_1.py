# -*- coding: utf-8 -*-
"""Independent verification of the Health Reports v4.1 Gate A proof (docx + pdf)."""
import hashlib
import json
import re
import sys
from pathlib import Path

import pymupdf
from docx import Document

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势")
HERE = Path(__file__).resolve().parent
SRC = ROOT / "Manuscript_en_v4.1_HealthReports.md"
DOCX = ROOT / "GateA_proof_Manuscript_en_v4.1_HealthReports.docx"
PDF = ROOT / "GateA_proof_Manuscript_en_v4.1_HealthReports.pdf"
OUT = HERE / "verify_gate_a_proof_healthreports_v4_1_result.json"

SRC_SHA = "5171907856628aabe9016fcc93ab0c1daf79550e09a6fe0288aff13d17b44daa"
checks = []


def chk(name, ok, detail=""):
    checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})


def sha256(p: Path):
    return hashlib.sha256(p.read_bytes()).hexdigest()


raw_bytes = SRC.read_bytes()
raw = raw_bytes.decode("utf-8")
chk("source_sha256_51719078", sha256(SRC) == SRC_SHA, sha256(SRC))
chk("source_lines_194_bytes_37048",
    len(raw.splitlines()) == 194 and SRC.stat().st_size == 37048,
    (len(raw.splitlines()), SRC.stat().st_size))

doc = Document(DOCX)
d = pymupdf.open(PDF)
chk("pdf_pages_20", len(d) == 20, len(d))
chk("page_size_a4",
    all(abs(pg.rect.width - 595.3) < 1 and abs(pg.rect.height - 841.9) < 1 for pg in d))
chk("docx_core_author_empty_blinded", (doc.core_properties.author or "") == "",
    repr(doc.core_properties.author))
chk("docx_no_tracked_changes_comments",
    all(tag not in doc.element.xml for tag in ("w:ins ", "w:del ", "w:commentReference")))

# footer once per page
foot_bad = []
for i, pg in enumerate(d, 1):
    n = pg.get_text().count(f"Page {i} of 20")
    if n != 1:
        foot_bad.append((i, n))
chk("footer_once_per_page", not foot_bad, foot_bad)

# continuous line numbers 2..423 from left margin
line_nums = []
for i, pg in enumerate(d, 1):
    for x0, y0, x1, y1, w, *_ in pg.get_text("words"):
        if w.isdigit() and x0 < 58 and y1 < pg.rect.height - 50:
            line_nums.append(int(w))
expected = list(range(2, 424))
chk("line_numbers_continuous_2_to_423", line_nums == expected,
    {"count": len(line_nums), "first": line_nums[:4], "last": line_nums[-4:]})

# docx tables against markdown tables
md_lines = raw.splitlines()
md_tables = []
i = 0
while i < len(md_lines):
    if md_lines[i].strip().startswith("|"):
        tbl = []
        while i < len(md_lines) and md_lines[i].strip().startswith("|"):
            tbl.append(md_lines[i].strip())
            i += 1
        rows = [r for k, r in enumerate(tbl) if k != 1]
        cells = []
        for r in rows:
            s = r.strip().strip("|")
            cells += [c.strip() for c in s.split("|")]
        md_tables.append(cells)
    else:
        i += 1
chk("md_tables_4_docx_tables_4", len(md_tables) == 4 and len(doc.tables) == 4,
    (len(md_tables), len(doc.tables)))
tbl_bad = []
for ti, (mdc, dt) in enumerate(zip(md_tables, doc.tables), 1):
    dc = [c.text.strip() for row in dt.rows for c in row.cells]
    if len(dc) != len(mdc):
        tbl_bad.append((ti, "len", len(dc), len(mdc)))
        continue
    for j, (a, b) in enumerate(zip(mdc, dc)):
        aa = a.replace("**", "").strip()
        if aa != b:
            tbl_bad.append((ti, j, aa[:40], b[:40]))
            break
chk("table_cells_match_markdown", not tbl_bad, tbl_bad)
nonempty = sum(1 for t in doc.tables for row in t.rows for c in row.cells if c.text.strip())
chk("table_cells_nonempty_239", nonempty == 239, nonempty)
chk("table_dims_11x4_10x13_5x6_7x5",
    [(len(t.columns), len(t.rows)) for t in doc.tables] == [(11, 4), (10, 13), (5, 6), (7, 5)],
    [(len(t.columns), len(t.rows)) for t in doc.tables])

# figures embedded: 1 image on each of pages 18, 19, 20
img_counts = [(i, len(pg.get_images())) for i, pg in enumerate(d, 1)]
chk("figures_one_image_on_pages_18_19_20",
    all(n == 0 for i, n in img_counts[:17]) and img_counts[17:] == [(18, 1), (19, 1), (20, 1)],
    img_counts[16:])
for srcname in ("Figure1_AJIM.png", "Figure2_AJIM.png", "Figure3_AJIM.png"):
    chk(f"english_figure_source_{srcname}",
        (ROOT / "figures_en_AJIM" / srcname).exists(),
        sha256(ROOT / "figures_en_AJIM" / srcname))

# page anchors (v4.1: 20 pages)
anchors = {
    1: ["Measuring work-related injury through workers' compensation counts", "Running head:", "Abstract", "Background:", "Results:"],
    2: ["Interpretation:", "Keywords:", "What this paper adds", "What is already known on this subject", "What does this study add"],
    3: ["Introduction", "Three gaps remain"],
    4: ["Data and methods", "KSM values reproduced in Table 2", "STROBE"],
    5: ["National trends used log-linear regression", "targeted public-source search"],
    6: ["With 2025 the only workbook year", "A descriptive ecological analysis was conducted"],
    7: ["Results", "Table 1", "479,558", "35.521"],
    8: ["19.159) in 1993", "implied residual of +8", "The 2025 values were provisional"],
    9: ["Table 2", "−62.53", "Not comparable"],
    10: ["Table 3", "75,515", "1.283", "Between 1982 and 2025, the top-three share changed"],
    11: ["For event, the top fatality category", "For industry, the top fatality category"],
    12: ["Table 4", "0.583 (0.452)", "0.528 (0.498)", "multiples calculated from unrounded values", "11.48 to 12.48 million"],
    13: ["Discussion", "The two series record different aspects", "KSM rates declined in every jurisdiction"],
    14: ["anomalous values would not appear in 2025", "This audit has several limitations"],
    15: ["Data Availability Statement", "Ethics Statement", "References", "Tucker S", "Regina"],
    16: ["Ekimci Deniz F"],
    17: ["Antonipillai V"],
    18: ["Figure Legends", "Figure 1", "Annual trends in national accepted lost-time claims", "2010 peak marked"],
    19: ["Figure 2", "X-suppressed endpoints marked"],
    20: ["Figure 3", "Comparison of the structure of fatalities and lost-time claims"],
}
anchor_bad = []
for pno, keys in anchors.items():
    t = re.sub(r"\s+", " ", d[pno - 1].get_text())
    for k in keys:
        if re.sub(r"\s+", " ", k) not in t:
            anchor_bad.append((pno, k))
chk("page_content_anchors", not anchor_bad, anchor_bad)

full = "\n".join(pg.get_text() for pg in d)
absent_keys = ["TODO", "TBD", "PLACEHOLDER", "MAINWORDCOUNT", "**", "<sup>", "</sup>",
               "$$", "\\frac", "NaN", "AJIM", "American Journal of Industrial Medicine",
               "provided as supplementary material", "English manuscript v3", "English manuscript v4",
               "English manuscript v4.1", "Version (Health Reports",
               "were treated as provisional", "same direction", "The two series count different things",
               "cross-ranks", "Taken together", "These findings are consistent with previous work",
               "inactivity", "the non-comparable PE and YT +8",
               "This study is a descriptive ecological analysis",
               "The wide heterogeneity is compatible with institutional and definitional explanations",
               "The ratio is an administrative ratio, not a risk measure", "Public Health Reports"]
bad_absent = [k for k in absent_keys if k in full]
chk("no_template_and_internal_markers", not bad_absent, bad_absent)
cjk = re.findall(r"[\u4e00-\u9fff]", full)
chk("no_cjk_text_in_pdf", len(cjk) == 0, len(cjk))

# v4.1-specific required strings in the proof PDF (v4 base keys + v4.1 revision keys)
v4_1_keys = [
    "non-epidemiological administrative ratio",
    "the 2025 values were provisional and the through-2023 subseries the main sensitivity",
    "no evidence of convergence was found, although power is limited",
    "No evidence of convergence was found, although power was limited",
    "1.47 and 1.86 times",
    "11.48 to 12.48 million",
    "0.44 to 0.47 million",
    "Supplementary Table S5",
    "targeted public-source search, not a systematic review",
    "noted without jurisdiction-level reconciliation",
    "anomalous values would not appear in 2025",
    "made the estimated annual decline shallower by about 0.44 percentage points",
    "multiples calculated from unrounded values",
    "KSM rates declined in every jurisdiction with data in 2024",
    "accepted lost-time claims (KSM-corrected 2024) fell in 5 of 10",
    "an implied residual of +8 for the non-comparable PE and YT",
    "Between 1982 and 2025, the top-three share changed from 76.8% to 76.1% and the HHI from 0.2300 to 0.2119",
    "slope +0.00313; 95% CI, −0.00435 to +0.00605",
    "Two official acceptance-count series from 12 Canadian jurisdictions were examined",
    "A descriptive ecological analysis was conducted using",
    "The two series record different aspects of compensation acceptance and are not interchangeable indicators of injury risk",
    "are addressed",
    "is added",
]
flat = re.sub(r"\s+", "", re.sub(r"(?m)^\s*\d{1,4}\s*$", "", full))
v4_1_missing = [k for k in v4_1_keys if re.sub(r"\s+", "", k) not in flat]
chk("v4_1_specific_strings_present", not v4_1_missing, v4_1_missing)

# source unchanged after all checks
chk("source_sha256_unchanged_after", sha256(SRC) == SRC_SHA, sha256(SRC))

d.close()
passed = sum(1 for c in checks if c["ok"])
result = {
    "timestamp": __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "checks_total": len(checks), "checks_passed": passed, "checks_failed": len(checks) - passed,
    "docx_sha256": sha256(DOCX), "docx_bytes": DOCX.stat().st_size,
    "pdf_sha256": sha256(PDF), "pdf_bytes": PDF.stat().st_size,
    "source_sha256": sha256(SRC),
    "summary": "PASS" if passed == len(checks) else "FAIL",
    "checks": checks,
}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
for c in checks:
    if not c["ok"]:
        print("FAIL", c["name"], c["detail"])
print(json.dumps({k: v for k, v in result.items() if k != "checks"}, ensure_ascii=False, indent=2))
