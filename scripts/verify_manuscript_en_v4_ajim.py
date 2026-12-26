# -*- coding: utf-8 -*-
"""Independent verification of Manuscript_en_v4_AJIM.md (blinded AJIM main document, gate-B v3 re-review fixes).

Checks structure, AJIM format (structured abstract <=250 words, 5-10 keywords,
AMA numeric references in order of first citation, >=3 AJIM self-citations,
blinded text), numeric traceability against Chinese v5 and stage-2 results,
and table row counts. Also checks that v1/v2/v3 are unchanged and the four
adopted gate-B v3 P1 items (P1-A to P1-D). Writes verify_manuscript_en_v4_ajim.json.
"""
import hashlib
import io
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = BASE / "阶段3-AWCBC索赔死亡趋势"
EN = D3 / "Manuscript_en_v4_AJIM.md"
V1 = D3 / "Manuscript_en_v1_AJIM.md"
V2 = D3 / "Manuscript_en_v2_AJIM.md"
V3 = D3 / "Manuscript_en_v3_AJIM.md"
TP3 = D3 / "Title_Page_AJIM_v3.md"
ZH = D3 / "Manuscript_zh_v5_中国安全科学学报.md"
S2 = BASE / "阶段2-AWCBC索赔死亡趋势" / "results_stage2.json"
OUT = Path(__file__).resolve().parent / "verify_manuscript_en_v4_ajim.json"
V1_SHA = "18498adbe4accb7477ed99423b7a9bdda1ff39cf9f297d8f95e681b1e11efa77"
V2_SHA = "cd481fc8a02ae4f4f0fc91adfc5ea9d4b8f8bac80dc7d154ec81fedd97689f89"
V3_SHA = "aa5bd375806730e5749c7d0ea01fc1378cc93916673442f9bff823cefde7de47"

en_full = io.open(EN, encoding="utf-8").read()
zh = io.open(ZH, encoding="utf-8").read()
s2 = io.open(S2, encoding="utf-8").read()
en_body = en_full.split("## References", 1)[0]
en_refs = en_full.split("## References", 1)[1].split("## Figure Legends", 1)[0]
en_fig = en_full.split("## Figure Legends", 1)[1]

checks = []


def chk(cid, claim, ok, detail=""):
    checks.append({"id": cid, "claim": claim, "status": "PASS" if ok else "FAIL", "detail": str(detail)})


# ---------------------------------------------------------------- structure
H = ["## Abstract", "## Introduction", "## Materials and Methods", "## Results", "## Discussion", "## Conclusions",
     "## Data Availability Statement", "## Ethics Statement", "## References", "## Figure Legends"]
pos = [en_full.find(h) for h in H]
chk("S1", "main section order correct (AJIM order Introduction, Materials and Methods, Results, Discussion)", all(p >= 0 for p in pos) and pos == sorted(pos), pos)
chk("S2", "subheadings present",
    all(x in en_full for x in ["### Data sources and definitions", "### Measures and statistical analysis", "### Reporting guideline and positioning",
                               "### National long-term trends", "### Sensitivity analyses and anomalous years", "### Jurisdictional differences",
                               "### Cross-source comparison for 2024", "### Convergence and concentration",
                               "### Four-dimensional structural mismatch in 2025", "### Principal findings", "### Comparison with previous studies",
                               "### Competing explanations and testable implications", "### Limitations and boundaries"]))
chk("S3", "no TODO/placeholder leftovers", not re.search(r"TODO|TBD|XXX|\[INSERT|待补", en_full))

# ---------------------------------------------------------------- abstract
ab = en_full.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
ab_labels = len(re.findall(r"[A-Za-z0-9][^\s]*", ab))
ab_clean = ab
for lab in ["**Background:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
    ab_clean = ab_clean.replace(lab, "")
ab_nolab = len(re.findall(r"[A-Za-z0-9][^\s]*", ab_clean))
chk("A1", "structured abstract has Background/Methods/Results/Conclusions labels",
    all(x in ab for x in ["**Background:**", "**Methods:**", "**Results:**", "**Conclusions:**"]))
chk("A2", "abstract <=250 words (without labels and with labels)", ab_nolab <= 250 and ab_labels <= 250, f"nolab={ab_nolab}, labels={ab_labels}")
kw = en_full.split("**Keywords:**", 1)[1].split("\n", 1)[0].strip()
kws = [k.strip() for k in kw.split(";") if k.strip()]
chk("A3", "5-10 keywords", 5 <= len(kws) <= 10, f"{len(kws)}: {kws}")

# ---------------------------------------------------------------- v2 STROBE 1a fix
ab_methods_line = [l for l in en_full.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0].splitlines()
                   if l.strip().startswith("**Methods:**")]
chk("A4", "study design named with a common term in Abstract Methods (STROBE 1a)",
    len(ab_methods_line) == 1 and "descriptive ecological analysis" in ab_methods_line[0],
    ab_methods_line[0][:90] if ab_methods_line else "")
chk("A5", "v1 file left unchanged",
    hashlib.sha256(V1.read_bytes()).hexdigest() == V1_SHA,
    hashlib.sha256(V1.read_bytes()).hexdigest())
chk("A5b", "v2 file left unchanged",
    hashlib.sha256(V2.read_bytes()).hexdigest() == V2_SHA,
    hashlib.sha256(V2.read_bytes()).hexdigest())
chk("A5c", "v3 file left unchanged",
    hashlib.sha256(V3.read_bytes()).hexdigest() == V3_SHA,
    hashlib.sha256(V3.read_bytes()).hexdigest())
chk("A6", "v4 has the same 272 lines as v1/v2/v3 so STROBE line anchors hold",
    len(en_full.splitlines()) == 272 and len(V1.read_text(encoding="utf-8").splitlines()) == 272,
    len(en_full.splitlines()))

# ---------------------------------------------------------------- blinding
forbidden_body = ["Chengxuan", "Weihua", "Xuzhou", "cumt.edu.cn", "China University of Mining", "ORCID",
                  "0009-0002-9609-2968", "0000-0002-2849-2786", "School of Safety Engineering",
                  "github", "wangchengxuanjunhui"]
hits = [w for w in forbidden_body if w.lower() in en_body.lower()]
chk("B1", "blinded main text contains no author name/affiliation/email/ORCID/repository URL or user name", not hits, hits)
cjk_body = re.findall(r"[\u4e00-\u9fff]", en_body)
chk("B2", "no Chinese characters in main text (blinded English body)", not cjk_body, len(cjk_body))
das = en_body.split("## Data Availability Statement", 1)[1].split("## Ethics Statement", 1)[0]
chk("B3", "Data Availability Statement has no repository URL and points to the separate title page",
    "http" not in das and "github" not in das.lower() and "public repository" in das
    and "separate title page" in das, das[:200])
tp3 = TP3.read_text(encoding="utf-8")
chk("B4", "repository link is retained on Title_Page_AJIM_v3.md",
    "https://github.com/wangchengxuanjunhui/awcbc-work-injury-trends" in tp3)

# ---------------------------------------------------------------- references
ref_lines = [l.strip() for l in en_refs.strip().splitlines() if l.strip()]
chk("R1", "reference list has 19 numbered entries in sequence 1-19",
    len(ref_lines) == 19 and all(re.match(rf"^{i}\.\s", l) for i, l in enumerate(ref_lines, 1)), len(ref_lines))

seen = []
for m in re.finditer(r"\[(\d+(?:[\s,\-–]+\d+)*)\]", en_body):
    for part in re.split(r",\s*", m.group(1)):
        if "–" in part or "-" in part:
            a, b = re.split(r"[–-]", part)
            nums = list(range(int(a), int(b) + 1))
        else:
            nums = [int(part)]
        for n in nums:
            if n not in seen:
                seen.append(n)
chk("R2", "citations first appear in AMA numeric order 1-19, all 19 cited", seen == list(range(1, 20)), seen)
chk("R3", "in-text citation brackets use numeric AMA style only (no author-year citation forms)", not re.search(r"\([A-Z][a-z]+ et al\.,? (19|20)\d\d\)", en_body))
ref_text = "\n".join(ref_lines)
ajim_refs = [l for l in ref_lines if "Am J Ind Med." in l]
chk("R4", ">=3 AJIM self-citations in reference list", len(ajim_refs) >= 3, f"{len(ajim_refs)}: {[l.split('.')[0] for l in ajim_refs]}")
chk("R5", "4 AJIM self-citations are [4],[6],[12],[13] and all cited in body",
    all(any(l.startswith(f"{n}.") and "Am J Ind Med." in l for l in ref_lines) for n in [4, 6, 12, 13])
    and all(re.search(rf"\[(?:[^\]]*\b)?{n}\b[^\]]*\]", en_body) for n in [4, 6, 12, 13]))
# Odes in intro and discussion; Sears in intro and discussion
intro = en_body.split("## Introduction", 1)[1].split("## Materials and Methods", 1)[0]
disc = en_body.split("## Discussion", 1)[1].split("## Conclusions", 1)[0]
chk("R6", "Odes 2026 [4] cited substantively in Introduction and Discussion", "[4]" in intro and "[4]" in disc)
chk("R7", "Sears 2022 [6] cited substantively in Introduction and Discussion", "[6]" in intro and "[6]" in disc)
chk("R8", "Macpherson 2022 [12] and McLeod 2024 [13] cited substantively in the body (Introduction)",
    "[12]" in intro and "[13]" in intro and "[13]" in disc)
chk("R9", "reference entries carry years and DOIs (except 2 reports)",
    sum(1 for l in ref_lines if "doi:" in l) == 17 and sum(1 for l in ref_lines if re.search(r"\b(19|20)\d\d[;.]", l)) >= 18,
    f"doi={sum(1 for l in ref_lines if 'doi:' in l)}")
chk("R10", "Chinese references keep original titles with English translations",
    ref_text.count("China Safety Science Journal") == 3 and "安全生产治理系统演化模型及机制" in ref_text
    and "我国较大及以上生产安全事故特征及严重程度分析" in ref_text and "近20年重特大化工生产事故统计分析" in ref_text)

# ---------------------------------------------------------------- tables and figures
for i, m in enumerate(["Table 1 National", "Table 2 Sensitivity", "Table 3 Changes", "Table 4 Jurisdiction",
                       "Table 5 Sigma", "Table 6 Structural"]):
    chk(f"T{i+1}", f"table {i+1} present", m in en_body)
chk("F1", "Figures 1-3 cited and legends present",
    all(f"Figure {i}" in en_body for i in [1, 2, 3]) and all(f"**Figure {i}**" in en_fig for i in [1, 2, 3]))


def table_rows(text, marker):
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if marker in l and l.strip().startswith("|"):
            rows = [[c.strip() for c in lines[i].strip().strip("|").split("|")]]
            j = i + 1
            while j < len(lines) and lines[j].strip().startswith("|"):
                cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                if not all(set(c) <= set("-: ") for c in cells):
                    rows.append(cells)
                j += 1
            return rows[0], rows[1:]
    return None, None


tb = {}
for marker, label in [("| Series | Start year", "T1"), ("| Series and scenario |", "T2"), ("| Jurisdiction | Lost-time claims, 1982", "T3"),
                      ("| Jurisdiction | NWISP 2024", "T4"), ("| Indicator | Value |", "T5"), ("| Dimension | Top fatality", "T6")]:
    hdr, rows = table_rows(en_body, marker)
    tb[label] = rows
chk("T7", "table data row counts 3/14/12/5/11/4",
    [len(tb[k]) for k in ["T1", "T2", "T3", "T4", "T5", "T6"]] == [3, 14, 12, 5, 11, 4],
    [len(tb[k]) for k in ["T1", "T2", "T3", "T4", "T5", "T6"]])
chk("T8", "Table 1 end values 479,558->273,076 and 758->970 present",
    any("479,558" in " ".join(r) and "273,076" in " ".join(r) for r in tb["T1"])
    and any("758" in " ".join(r) and "970" in " ".join(r) for r in tb["T1"]))
chk("T9", "Table 3 includes 12 jurisdictions and X / Undefined / Not estimable markers",
    len(tb["T3"]) == 12 and sum(1 for r in tb["T3"] if "X" in r) == 2
    and any("Undefined" in " ".join(r) for r in tb["T3"]) and any("Not estimable" in " ".join(r) for r in tb["T3"]))
chk("T10", "Table 4 identity rows sum: 71,781+2,960+774=75,515",
    71781 + 2960 + 774 == 75515 and any("75,515" in r for r in tb["T4"]))

# ---------------------------------------------------------------- number traceability
NUM = re.compile(r"[+\u2212]?\d+(?:,\d{3})*(?:\.\d+)?%?")


def norm(x):
    return x.replace("\u2212", "-").replace(",", "").replace("%", "")


def numset(t):
    out = set()
    for x in NUM.findall(t):
        n = norm(x)
        if n in ("", "-", "+"):
            continue
        out.add(n)
        if n[0] in "+-":
            out.add(n[1:])
    return out


zh_set = numset(zh)
s2_set = numset(s2)
en_tokens = []
seen_tok = set()
for m in NUM.finditer(en_body):
    n = norm(m.group(0))
    if n in ("", "-", "+"):
        continue
    if n not in seen_tok:
        seen_tok.add(n)
        en_tokens.append(n)
    if n[0] in "+-":
        n2 = n[1:]
        if n2 not in seen_tok:
            seen_tok.add(n2)
            en_tokens.append(n2)

ALLOWED = {"18", "19", "100000"}  # new citation indices 18/19; 100,000 is the English rate unit "per 100,000 workers"
missing = sorted([n for n in en_tokens if n not in zh_set and n not in s2_set and n not in ALLOWED],
                 key=lambda x: (len(x), x))
chk("N1", "every number token in English body is traceable to Chinese v5 / stage-2 results (or is new citation index 18/19)",
    not missing, missing)

KEY = ["479558", "273076", "43.06", "2.05", "3.21", "1.47", "424848", "35.72", "1.50", "2.98", "0.57",
       "758", "970", "27.97", "0.81", "0.12", "1.34", "17.842", "35.521", "99.09", "81.02", "118.96",
       "40.569", "0.484", "0.094", "620979", "232629", "1098", "703", "430756", "2.24", "3.32", "1.81",
       "0.86", "0.28", "1.62", "38.574", "38.995", "38.997", "7.91", "15.61", "0.49", "62.53", "16.75",
       "89.62", "76.27", "10.72", "75515", "342714", "267199", "143562", "71781", "5920", "2960", "774",
       "1046", "1042", "381", "661", "30.521", "1.626", "1.811", "1.660", "1.231", "1.422", "0.00205",
       "0.00079", "0.00313", "0.0025", "0.0104", "0.1206", "76.8", "76.1", "0.2300", "0.2119", "57.73",
       "63.92", "4.508", "472.06", "32,536", "11.91", "262.11", "37.05", "20.41", "18.87", "294.92",
       "23.54", "0.528", "0.498", "0.273", "0.317", "48.35", "31.31", "54.86", "1.349", "136.72", "4.43"]
missing_key = [k for k in KEY if k.replace(",", "") not in [t.replace(",", "") for t in en_tokens]]
chk("N2", "key result numbers all present in English manuscript", not missing_key, missing_key)

chk("N3", "Table 1 Newey-West and ratio CIs present in note", "2.73" in en_body and "16.615" in en_body and "33.351" in en_body and "37.833" in en_body)

# ---------------------------------------------------------------- claims and scope
chk("C1", "count-ratio caveat stated (not same claims; not incidence/fatality rate)",
    en_body.count("not the same claims") >= 4 and "not incidence rates" in en_body and "not a fatality probability" in en_body)
chk("C2", "ecological / no causal inference boundary stated", "descriptive ecological analysis" in en_body and "does not estimate individual risk or make causal inferences" in en_body)
chk("C3", "STROBE cited", "STROBE" in en_body and "[19]" in en_body)
chk("C4", "data availability points to public repository without URL leak", "public repository" in das and "http" not in das)
# gate-B v1 P0/P1 fixes
lines = en_full.splitlines()
chk("G1", "P0-1 fixed: no GitHub URL/user name in blinded main document",
    "github" not in en_full.lower() and "wangchengxuanjunhui" not in en_full.lower())
chk("G2", "P1-1 methods rationale for NWISP main series and sensitivity slopes",
    "single source definition across the full 44-year window" in lines[42]
    and "−2.05%, −2.12%, and −2.24%" in lines[42])
chk("G3", "P1-2 both intervals for fatalities in Results and Discussion; point-estimate framing",
    "Newey-West (3-year lag) 95% CI, +0.39% to +1.23%" in lines[58]
    and "point-estimate pattern rather than a confirmed trend" in lines[58]
    and "Newey-West 95% CI, +0.39% to +1.23%" in lines[181]
    and "point-estimate pattern rather than a confirmed trend" in lines[181])
chk("G4", "P1-3 structural mismatch defined as rank-order inconsistency; accepted-count qualifier",
    "structural mismatch refers only to the rank-order inconsistency" in lines[158]
    and "alongside jurisdictional heterogeneity and structural mismatch." in lines[14]
    and "accepted-count distributions" in lines[181])
chk("G5", "P1-4 count-ratio caveat strengthened at the start of Results",
    "the ratio is reported only as the relative magnitude of two acceptance counts, not as a risk measure" in lines[58])
chk("G6", "P1-5 Abstract Results states point estimates",
    "accepted fatalities rose in point estimates from 758 in 1993 to 970 in 2025" in lines[12])
chk("G7", "P1-6 'is consistent with ... rather than' replaces 'looks more like'",
    "is consistent with unverified explanations such as a data version, double counting, or definitional adjustment rather than a change in true risk, pending official clarification" in lines[199]
    and "looks more like" not in en_body)
chk("G8", "P1-7 low power of convergence tests and NL/ON definition difference stated in Results and Limitations",
    "power to detect convergence is low" in lines[136]
    and "NL and ON not counting permanent disability claims without time loss" in lines[136]
    and "statistical power is limited" in lines[203]
    and "NL and ON not counting permanent disability claims without time loss" in lines[203])
chk("G9", "P2 beta convergence marked exploratory; public changelog suggestion added",
    "For beta convergence (exploratory, given the small number of jurisdictions)" in lines[136]
    and "Beta convergence (exploratory given the small number of jurisdictions)" in lines[154]
    and "public changelog of definition changes" in lines[205])
chk("G10", "P1-A Abstract Results uses 'No evidence of sigma or beta convergence' and abstract <=250 words with labels",
    "No evidence of sigma or beta convergence was found." in lines[12] and ab_labels <= 250 and ab_nolab <= 250,
    f"nolab={ab_nolab}, labels={ab_labels}")
chk("G11", "P1-B Conclusion item 1 states 'rose in point estimates'",
    "while accepted fatalities rose in point estimates from 758 in 1993 to 970 in 2025" in lines[209])
chk("G12", "P1-C Table 3 note explains endpoint change vs log-linear annual slope can have opposite signs",
    "Because change compares the first and last years and the annual change is fitted across all years, the two measures can have opposite signs for non-monotonic or fluctuating series." in lines[116])
chk("G13", "P1-D L200 marks the 2.000-fold explanation as unverified and pending official clarification",
    "unverified explanations such as" in lines[199] and "pending official clarification" in lines[199])
chk("C5", "ethics statement states public aggregate data, not required", "ethics approval was not required" in en_body)

passed = sum(1 for c in checks if c["status"] == "PASS")
failed = [c for c in checks if c["status"] == "FAIL"]
res = {
    "file": str(EN),
    "bytes": EN.stat().st_size,
    "sha256": hashlib.sha256(EN.read_bytes()).hexdigest(),
    "zh_sha256": hashlib.sha256(ZH.read_bytes()).hexdigest(),
    "abstract_words_without_labels": ab_nolab,
    "abstract_words_with_labels": ab_labels,
    "keywords": kws,
    "references": len(ref_lines),
    "ajim_self_citations": len(ajim_refs),
    "citation_first_appearance": seen,
    "numeric_tokens_checked": len(en_tokens),
    "numeric_missing": missing,
    "key_numbers_checked": len(KEY),
    "key_missing": missing_key,
    "checks": len(checks),
    "pass": passed,
    "fail": len(failed),
    "checks_detail": checks,
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
for c in checks:
    print(f"{c['status']} {c['id']} {c['claim']}" + (f" | {c['detail']}" if c["status"] == "FAIL" else ""))
print(f"TOTAL {len(checks)} PASS {passed} FAIL {len(failed)}")
sys.exit(1 if failed else 0)
