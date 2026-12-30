# -*- coding: utf-8 -*-
"""Verify Manuscript_en_v1_HealthReports.md (R-04 U1, Health Reports Methodological Insights).

Checks: Health Reports structure (Introduction/Data and methods/Results/Discussion,
level-1 headings only, structured abstract <=250 words with Background/Data and
methods/Results/Interpretation, 3-10 keywords, two What this paper adds boxes),
main text <=3,500 words, passive voice / no first-person pronouns, Discussion
contains few numbers and no policy recommendations, numeric traceability against
the frozen v4 AJIM manuscript and stage-2 results, unchanged tables/references/
figure legends from v4, citation order 1-19, blinding, and v1-v4 AJIM unchanged.
Writes verify_en_v1_healthreports.json.
"""
import hashlib
import io
import json
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = BASE / "阶段3-AWCBC索赔死亡趋势"
D2 = BASE / "阶段2-AWCBC索赔死亡趋势"
HR = D3 / "Manuscript_en_v1_HealthReports.md"
V4 = D3 / "Manuscript_en_v4_AJIM.md"
V1AJIM = D3 / "Manuscript_en_v1_AJIM.md"
V2AJIM = D3 / "Manuscript_en_v2_AJIM.md"
V3AJIM = D3 / "Manuscript_en_v3_AJIM.md"
S2 = D2 / "results_stage2.json"
OUT = Path(__file__).resolve().parent / "verify_en_v1_healthreports.json"

FROZEN = {
    str(V1AJIM): "18498adbe4accb7477ed99423b7a9bdda1ff39cf9f297d8f95e681b1e11efa77",
    str(V2AJIM): "cd481fc8a02ae4f4f0fc91adfc5ea9d4b8f8bac80dc7d154ec81fedd97689f89",
    str(V3AJIM): "aa5bd375806730e5749c7d0ea01fc1378cc93916673442f9bff823cefde7de47",
    str(V4): "a742030ca619412689ab6caf1cdbaea65a1df09889f9e17cfc444c8b0d3bfa23",
}

hr = io.open(HR, encoding="utf-8").read()
v4 = io.open(V4, encoding="utf-8").read()
s2 = io.open(S2, encoding="utf-8").read()
hr_body = hr.split("## Introduction", 1)[1].split("## References", 1)[0]
hr_pre = hr.split("## Abstract", 1)[1].split("## Introduction", 1)[0]
hr_abs = hr.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
hr_disc = hr.split("## Discussion", 1)[1].split("## Data Availability Statement", 1)[0]
hr_refs = hr.split("## References", 1)[1].split("## Figure Legends", 1)[0]
hr_fig = hr.split("## Figure Legends", 1)[1]

checks = []


def chk(cid, claim, ok, detail=""):
    checks.append({"id": cid, "claim": claim, "status": "PASS" if ok else "FAIL", "detail": str(detail)})


def count_words(text):
    return len(re.findall(r"[A-Za-z0-9][^\s]*", text))


# ---------------------------------------------------------------- structure
H = ["## Abstract", "## What this paper adds", "## Introduction", "## Data and methods",
     "## Results", "## Discussion", "## Data Availability Statement", "## Ethics Statement",
     "## References", "## Figure Legends"]
pos = [hr.find(h) for h in H]
chk("S1", "Health Reports section order (Abstract, What this paper adds, Introduction, Data and methods, Results, Discussion, declarations, References, Figure Legends)",
    all(p >= 0 for p in pos) and pos == sorted(pos), pos)
chk("S2", "level-1 headings only: no ### or deeper subheadings anywhere",
    not re.search(r"^#{3,}\s", hr, flags=re.M), re.findall(r"^#{3,}\s.*$", hr, flags=re.M)[:5])
chk("S3", "old AJIM section headings removed (no Materials and Methods / Conclusions headings, no AJIM label)",
    "## Materials and Methods" not in hr and "## Conclusions" not in hr
    and "American Journal of Industrial Medicine" not in hr and "AJIM" not in hr)
chk("S4", "title rewritten as methodological audit for Health Reports",
    hr.splitlines()[2].startswith("# Measuring work-related injury through workers' compensation counts: a methodological audit")
    and "1982–2025" in hr.splitlines()[2] and "Long-term trends, jurisdictional divergence" not in hr)
chk("S5", "running head present", "**Running head:**" in hr)
wta = hr.split("## What this paper adds", 1)[1].split("## Introduction", 1)[0]
blocks2 = re.split(r"\*\*What does this study add\*\*", wta)
b1 = [l for l in blocks2[0].splitlines() if l.strip().startswith("- ")]
b2 = [l for l in blocks2[1].splitlines() if l.strip().startswith("- ")] if len(blocks2) == 2 else []
chk("S6", "What this paper adds has two boxes (What is already known on this subject / What does this study add), 2-4 bullets each",
    "**What is already known on this subject**" in wta and "**What does this study add**" in wta
    and 2 <= len(b1) <= 4 and 2 <= len(b2) <= 4, f"known={len(b1)} add={len(b2)}")

# ---------------------------------------------------------------- abstract / keywords
labs = ["**Background:**", "**Data and methods:**", "**Results:**", "**Interpretation:**"]
ab_pos = [hr_abs.find(x) for x in labs]
chk("A1", "structured abstract uses Background, Data and methods, Results, Interpretation in order",
    all(p >= 0 for p in ab_pos) and ab_pos == sorted(ab_pos), ab_pos)
ab_clean = hr_abs
for lab in labs:
    ab_clean = ab_clean.replace(lab, "")
ab_nolab = count_words(ab_clean)
ab_labels = count_words(hr_abs)
chk("A2", "abstract <=250 words without and with labels", ab_nolab <= 250 and ab_labels <= 250,
    f"nolab={ab_nolab}, labels={ab_labels}")
kw = hr.split("**Keywords:**", 1)[1].split("\n", 1)[0].strip()
kws = [k.strip() for k in kw.split(";") if k.strip()]
chk("A3", "keywords 3-10", 3 <= len(kws) <= 10, f"{len(kws)}: {kws}")
chk("A4", "abstract names the study design as descriptive ecological analysis (STROBE 1a)",
    "descriptive ecological analysis" in hr_abs)
abs_nums = re.findall(r"[+\u2212]?\d+(?:,\d{3})*(?:\.\d+)?%?", ab_clean)
main_full = hr.split("## Introduction", 1)[1].split("## References", 1)[0].replace(",", "").replace("\u2212", "-")
missing_abs = sorted({n for n in abs_nums
                      if n.replace(",", "").rstrip("%").lstrip("+−-") not in main_full
                      and not re.fullmatch(r"(19|20)\d\d", n)})
chk("A5", "every numeric value in the abstract also appears in the main text", not missing_abs, missing_abs)

# ---------------------------------------------------------------- word count
main = hr.split("## Introduction", 1)[1].split("## Data Availability Statement", 1)[0]
kept = []
for l in main.splitlines():
    s = l.strip()
    if not s or s.startswith("#") or s.startswith("|") or s.startswith("Note:"):
        continue
    if re.match(r"^Table \d+ [A-Z]", s):
        continue
    kept.append(s)
main_words = count_words(" ".join(kept))
chk("W1", "main text <=3,500 words (Health Reports Research Article / Methodological Insights limit)",
    main_words <= 3500, f"main_words={main_words}")
sec_words = {}
for sec, nxt in [("Introduction", "Data and methods"), ("Data and methods", "Results"),
                 ("Results", "Discussion"), ("Discussion", "Data Availability Statement")]:
    seg = hr.split("## " + sec, 1)[1].split("## " + nxt, 1)[0]
    ks = [l.strip() for l in seg.splitlines() if l.strip() and not l.strip().startswith("#")
          and not l.strip().startswith("|") and not l.strip().startswith("Note:")
          and not re.match(r"^Table \d+ [A-Z]", l.strip())]
    sec_words[sec] = count_words(" ".join(ks))
chk("W2", "section word counts recorded (v4 AJIM main text was 7,382 words; compression >=50%)",
    main_words <= 7382 * 0.5 + 10, sec_words)
chk("W3", "compression stated: Health Reports target <=3,500; reported main text words",
    3200 <= main_words <= 3500, main_words)

# ---------------------------------------------------------------- voice
fp_body = re.findall(r"\b(we|our|us|ours|i|my|me)\b", hr_body, flags=re.I)
fp_abs = re.findall(r"\b(we|our|us|ours|i|my|me)\b", hr_abs, flags=re.I)
chk("V1", "no first-person pronouns in main text or abstract (passive voice)",
    not fp_body and not fp_abs, f"body={fp_body} abs={fp_abs}")
past = (r"\b(was|were|is|are|be|been|being)\s+(?:[a-z]+ed|made|shown|used|found|taken|given|"
        r"reported|drawn|held|kept|set|done|estimated|described|assessed|compared|"
        r"treated|defined|obtained|performed|searched|excluded|included)\b")
passive_n = len(re.findall(past, main, flags=re.I))
chk("V2", "methods and results written in passive voice (passive constructions counted)", passive_n >= 50,
    f"passive_constructions={passive_n}")

# ---------------------------------------------------------------- discussion numbers / policy
disc_no_cit = re.sub(r"\[[0-9,\-– ]+\]", "", hr_disc)
disc_toks = re.findall(r"[+\u2212]?\d+(?:,\d{3})*(?:\.\d+)?%?", disc_no_cit)
disc_non_year = [x for x in disc_toks if not re.fullmatch(r"(19|20)\d\d", x.rstrip("%"))]
chk("D1", "Discussion reports few numbers (non-year, non-citation numeric tokens <=8)", len(disc_non_year) <= 8,
    disc_non_year)
FORBIDDEN_DISC = ["479,558", "273,076", "43.06", "35.72", "27.97", "17.842", "35.521", "75,515",
                  "342,714", "267,199", "57.73", "63.92", "11.91", "37.05", "89.62", "99.09",
                  "620,979", "232,629", "1,098", "0.7600", "0.4572", "40.569", "30.521", "38.997"]
hit_disc = [x for x in FORBIDDEN_DISC if x in hr_disc]
chk("D2", "no headline result statistics restated in Discussion", not hit_disc, hit_disc)
pol = re.findall(r"\bpolic\w*", hr_disc, flags=re.I)
chk("D3", "Discussion gives no policy recommendations (no should/recommend/must/policy advice)",
    not re.search(r"\b(should|recommend\w*|must|ought|policy implication\w*)\b", hr_disc, flags=re.I)
    and pol == ["policies"], f"polic={pol}")
chk("D4", "Discussion includes competing explanations and testable implications, limitations, methodological implications",
    "Several competing explanations" in hr_disc and "testable implication" in hr_disc
    and "This audit has several limitations" in hr_disc and "For researchers and data users" in hr_disc)

# ---------------------------------------------------------------- number traceability
NUM = re.compile(r"[+\u2212]?\d+(?:,\d{3})*(?:\.\d+)?%?")


def norm(x):
    return x.replace("\u2212", "-").replace(",", "").replace("%", "")


v4_flat = v4.replace(",", "").replace("\u2212", "-")
s2_flat = s2.replace(",", "").replace("\u2212", "-")
missing = []
for m in NUM.finditer(hr_body.replace("## Figure Legends", "")):
    n = norm(m.group(0))
    if not n:
        continue
    if n not in v4_flat and n.lstrip("+-") not in v4_flat and n not in s2_flat and n.lstrip("+-") not in s2_flat:
        missing.append(n)
missing = sorted(set(missing))
chk("N1", "every numeric token in the Health Reports draft traces to v4 AJIM manuscript or stage-2 results",
    not missing, missing)
KEY = ["479558", "273076", "43.06", "2.05", "3.21", "1.47", "424848", "35.72", "1.50", "2.98", "0.57",
       "758", "970", "27.97", "0.81", "0.12", "1.34", "17.842", "35.521", "99.09", "81.02", "118.96",
       "40.569", "0.484", "0.094", "620979", "232629", "1098", "703", "2.24", "3.32", "1.81",
       "0.86", "0.28", "1.62", "38.574", "38.997", "7.91", "15.61", "0.49", "62.53", "16.75",
       "89.62", "76.27", "10.72", "75515", "342714", "267199", "143562", "71781", "5920", "2960", "774",
       "1046", "1042", "381", "661", "30.521", "1.626", "1.811", "1.660", "1.231", "1.422", "0.00205",
       "0.00079", "0.00313", "0.0025", "0.0104", "0.1206", "76.8", "76.1", "0.2300", "0.2119", "57.73",
       "63.92", "4.508", "472.06", "32536", "11.91", "262.11", "37.05", "20.41", "18.87", "294.92",
       "23.54", "0.528", "0.498", "0.273", "0.317", "48.35", "31.31", "54.86", "1.349", "136.72", "4.43"]
hr_flat = hr.replace(",", "").replace("\u2212", "-")
missing_key = [k for k in KEY if k not in hr_flat]
chk("N2", "key result numbers remain present in the Health Reports draft (text or tables)",
    not missing_key, missing_key)

# ---------------------------------------------------------------- tables / figure legends unchanged
v4_lines = v4.splitlines()
TABLE_RANGES = {"T1": (61, 69), "T2": (75, 94), "T3": (100, 117), "T4": (123, 133), "T5": (139, 155), "T6": (167, 176)}
same_tables = {}
for k, (a, b) in TABLE_RANGES.items():
    blk = "\n".join(v4_lines[a - 1:b]).strip()
    same_tables[k] = blk in hr
chk("T1", "Tables 1-6 carried over verbatim from v4 AJIM (no change in U1; rebuilt in U2)",
    all(same_tables.values()), same_tables)
v4_fig = v4.split("## Figure Legends", 1)[1].strip()
chk("T2", "Figure legends 1-3 carried over verbatim from v4", v4_fig == hr_fig.strip())
chk("T3", "Tables 1-6 and Figures 1-3 all cited in the text",
    all(f"Table {i}" in hr_text for i in range(1, 7) for hr_text in [hr_body]) and
    all(f"Figure {i}" in hr_body for i in range(1, 4)))

# ---------------------------------------------------------------- references (U1 keeps v4 set; U2 rebuilds)
v4_refs = v4.split("## References", 1)[1].split("## Figure Legends", 1)[0].strip()
chk("R1", "reference list 1-19 carried over verbatim from v4 (AJIM format; U2 converts to Vancouver superscript and adds Health Reports self-citations)",
    v4_refs == hr_refs.strip())
ref_lines = [l.strip() for l in hr_refs.strip().splitlines() if l.strip()]
chk("R2", "19 numbered reference entries", len(ref_lines) == 19 and all(re.match(rf"^{i}\.\s", l) for i, l in enumerate(ref_lines, 1)),
    len(ref_lines))
seen = []
for m in re.finditer(r"\[(\d+(?:[\s,\-–]+\d+)*)\]", hr_body):
    for part in re.split(r",\s*", m.group(1)):
        if "-" in part or "–" in part:
            a, b = re.split(r"[-–]", part)
            nums = list(range(int(a), int(b) + 1))
        else:
            nums = [int(part)]
        for n in nums:
            if n not in seen:
                seen.append(n)
chk("R3", "all 19 references cited in main text and first-citation order is 1-19", seen == list(range(1, 20)), seen)
chk("R4", "no Health Reports self-citations yet (U2 adds Liu 2026, Antonipillai 2024, Christopher 2024)",
    "Health Rep" not in hr_refs)

# ---------------------------------------------------------------- blinding
forbidden_body = ["Chengxuan", "Weihua", "Xuzhou", "cumt.edu.cn", "China University of Mining", "ORCID",
                  "0009-0002-9609-2968", "0000-0002-2849-2786", "School of Safety Engineering",
                  "github", "wangchengxuanjunhui"]
hits = [w for w in forbidden_body if w.lower() in hr_body.lower()]
chk("B1", "no author name/affiliation/email/ORCID/repository URL in main text", not hits, hits)
chk("B2", "no Chinese characters in main text", not re.findall(r"[\u4e00-\u9fff]", hr_body))
das = hr.split("## Data Availability Statement", 1)[1].split("## Ethics Statement", 1)[0]
chk("B3", "Data availability statement has no repository URL and points to the separate title page",
    "http" not in das and "github" not in das.lower() and "public repository" in das and "separate title page" in das)

# ---------------------------------------------------------------- caveats and reporting
chk("C1", "count-ratio caveat and not-incidence boundary kept in main text",
    hr_body.count("not the same claims") >= 2 and "not incidence rates" in hr_body
    and "not a fatality probability" in hr_body)
chk("C2", "descriptive ecological boundary and STROBE citation kept",
    "descriptive ecological analysis" in main and "STROBE" in main and "[19]" in main)
chk("C3", "no full-width Chinese punctuation leftovers (writing_check style)",
    hr.count("；") == 0 and hr.count("——") == 0 and hr.count("……") <= 5)
chk("C4", "no TODO/TBD placeholders", not re.search(r"TODO|TBD|XXX|\[INSERT", hr))

# ---------------------------------------------------------------- frozen files
frozen_ok = {k: hashlib.sha256(Path(k).read_bytes()).hexdigest() == v for k, v in FROZEN.items()}
chk("F1", "v1-v4 AJIM manuscripts unchanged (SHA-256 frozen)", all(frozen_ok.values()), frozen_ok)

# ---------------------------------------------------------------- write result
passed = sum(1 for c in checks if c["status"] == "PASS")
failed = [c for c in checks if c["status"] == "FAIL"]
res = {
    "file": str(HR),
    "bytes": HR.stat().st_size,
    "sha256": hashlib.sha256(HR.read_bytes()).hexdigest(),
    "lines": len(hr.splitlines()),
    "abstract_words_without_labels": ab_nolab,
    "abstract_words_with_labels": ab_labels,
    "main_text_words": main_words,
    "section_words": sec_words,
    "passive_constructions": passive_n,
    "discussion_non_year_tokens": disc_non_year,
    "checks_total": len(checks),
    "checks_pass": passed,
    "checks_fail": len(failed),
    "verdict": "PASS" if not failed else "FAIL",
    "checks": checks,
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: res[k] for k in ["file", "bytes", "sha256", "lines", "abstract_words_without_labels",
                                       "abstract_words_with_labels", "main_text_words", "section_words",
                                       "passive_constructions", "discussion_non_year_tokens",
                                       "checks_total", "checks_pass", "checks_fail", "verdict"]},
                 ensure_ascii=False, indent=2))
if failed:
    for f in failed:
        print("FAIL", f["id"], f["claim"], f["detail"])
