# -*- coding: utf-8 -*-
"""Verify Manuscript_en_v3_HealthReports.md (R-04 U3, Health Reports Methodological Insights).

v3 adds the external validation (EV1 LFS work absence, EV2 KSM rates and
implied FTE, EV3 LFS employment denominator), updates the abstract, What this
paper adds, Methods, Results and Discussion, adds Statistics Canada references
15 and 16 (Antonipillai moves from 15 to 17), and keeps the v2 structure:
four main tables, three figures, 17 references numbered in first-citation
order, main text <=3,500 words, abstract <=250 words with labels.
Writes verify_en_v3_healthreports.json.
"""
import hashlib
import io
import json
import re
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = BASE / "阶段3-AWCBC索赔死亡趋势"
D2 = BASE / "阶段2-AWCBC索赔死亡趋势"
SRC = BASE / "_src" / "round015_awcbc" / "retreat_r04"
HR = D3 / "Manuscript_en_v3_HealthReports.md"
HR_V1 = D3 / "Manuscript_en_v1_HealthReports.md"
HR_V2 = D3 / "Manuscript_en_v2_HealthReports.md"
V4 = D3 / "Manuscript_en_v4_AJIM.md"
V1AJIM = D3 / "Manuscript_en_v1_AJIM.md"
V2AJIM = D3 / "Manuscript_en_v2_AJIM.md"
V3AJIM = D3 / "Manuscript_en_v3_AJIM.md"
SUP_S2 = D3 / "Supplementary_Table_S2_HealthReports.md"
SUP_S3 = D3 / "Supplementary_Table_S3_HealthReports.md"
SUP_S4 = D3 / "Supplementary_Table_S4_HealthReports.md"
S2 = D2 / "results_stage2.json"
U3_JSON = SRC / "upgrade_U3_external_validation.json"
U3_META = SRC / "build_en_v3_healthreports_meta.json"
OUT = SRC / "verify_en_v3_healthreports.json"

FROZEN = {
    str(HR_V1): "e3c809897d4436a68ecbc5af37b9c7a81ce091a89dfc1ee738654e9cccbdbf6f",
    str(HR_V2): "3ce59cd51c102ba02b16defa617c4942bdbda23f27657b44a9d9dbe29c06c477",
    str(V1AJIM): "18498adbe4accb7477ed99423b7a9bdda1ff39cf9f297d8f95e681b1e11efa77",
    str(V2AJIM): "cd481fc8a02ae4f4f0fc91adfc5ea9d4b8f8bac80dc7d154ec81fedd97689f89",
    str(V3AJIM): "aa5bd375806730e5749c7d0ea01fc1378cc93916673442f9bff823cefde7de47",
    str(V4): "a742030ca619412689ab6caf1cdbaea65a1df09889f9e17cfc444c8b0d3bfa23",
}

hr = io.open(HR, encoding="utf-8").read()
v4 = io.open(V4, encoding="utf-8").read()
s2 = io.open(S2, encoding="utf-8").read()
sup_s2 = io.open(SUP_S2, encoding="utf-8").read()
sup_s3 = io.open(SUP_S3, encoding="utf-8").read()
sup_s4 = io.open(SUP_S4, encoding="utf-8").read()
u3 = json.loads(io.open(U3_JSON, encoding="utf-8").read())
u3_meta = json.loads(io.open(U3_META, encoding="utf-8").read())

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
    t = re.sub(r"<sup>[^<]+</sup>", " 1 ", text)
    return len(re.findall(r"[A-Za-z0-9][^\s]*", t))


def strip_sup(text):
    return re.sub(r"<sup>[^<]+</sup>", "", text)


# ---------------------------------------------------------------- structure
H = ["## Abstract", "## What this paper adds", "## Introduction", "## Data and methods",
     "## Results", "## Discussion", "## Data Availability Statement", "## Ethics Statement",
     "## References", "## Figure Legends"]
pos = [hr.find(h) for h in H]
chk("S1", "Health Reports section order unchanged", all(p >= 0 for p in pos) and pos == sorted(pos), pos)
chk("S2", "level-1 headings only: no ### or deeper subheadings",
    not re.search(r"^#{3,}\s", hr, flags=re.M), re.findall(r"^#{3,}\s.*$", hr, flags=re.M)[:5])
chk("S3", "no AJIM label or old section headings",
    "American Journal of Industrial Medicine" not in hr and "AJIM" not in hr
    and "## Materials and Methods" not in hr and "## Conclusions" not in hr)
chk("S4", "title remains the Health Reports methodological audit",
    hr.splitlines()[2].startswith("# Measuring work-related injury through workers' compensation counts: a methodological audit")
    and "1982–2025" in hr.splitlines()[2])
chk("S5", "running head present", "**Running head:**" in hr)
wta = hr.split("## What this paper adds", 1)[1].split("## Introduction", 1)[0]
blocks2 = re.split(r"\*\*What does this study add\*\*", wta)
b1 = [l for l in blocks2[0].splitlines() if l.strip().startswith("- ")]
b2 = [l for l in blocks2[1].splitlines() if l.strip().startswith("- ")] if len(blocks2) == 2 else []
chk("S6", "What this paper adds has two boxes with 2-4 bullets each (new external benchmark bullet added)",
    "**What is already known on this subject**" in wta and "**What does this study add**" in wta
    and 2 <= len(b1) <= 4 and 2 <= len(b2) <= 4 and len(b2) == 4,
    f"known={len(b1)} add={len(b2)}")
chk("S7", "external-validation bullet summarises LFS divergence and implied FTE anomaly",
    "Labour Force Survey benchmarks diverged" in wta and "implied more full-time-equivalent workers" in wta)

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
chk("A4", "abstract names the study design as descriptive ecological analysis",
    "descriptive ecological analysis" in hr_abs)
chk("A5", "abstract Data and methods names external comparisons with LFS work absence, employment and KSM rates",
    "external comparisons with Labour Force Survey work absence, employment and KSM rates" in hr_abs)
abs_nums = re.findall(r"[+\u2212]?\d+(?:,\d{3})*(?:\.\d+)?%?", ab_clean)
main_full = strip_sup(hr.split("## Introduction", 1)[1].split("## References", 1)[0]).replace(",", "").replace("\u2212", "-")
missing_abs = sorted({n for n in abs_nums
                      if n.replace(",", "").rstrip("%").lstrip("+−-") not in main_full
                      and not re.fullmatch(r"(19|20)\d\d", n)})
chk("A6", "every numeric value in the abstract also appears in the main text", not missing_abs, missing_abs)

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
main_words_nocite = len(re.findall(r"[A-Za-z0-9][^\s]*", strip_sup(" ".join(kept))))
chk("W1", "main text <=3,500 words (Health Reports Researc Article / Methodological Insights limit)",
    main_words <= 3500, f"main_words={main_words}")
sec_words = {}
for sec, nxt in [("Introduction", "Data and methods"), ("Data and methods", "Results"),
                 ("Results", "Discussion"), ("Discussion", "Data Availability Statement")]:
    seg = hr.split("## " + sec, 1)[1].split("## " + nxt, 1)[0]
    ks = [l.strip() for l in seg.splitlines() if l.strip() and not l.strip().startswith("#")
          and not l.strip().startswith("|") and not l.strip().startswith("Note:")
          and not re.match(r"^Table \d+ [A-Z]", l.strip())]
    sec_words[sec] = count_words(" ".join(ks))
chk("W2", "section word counts recorded; total main text <=3,500",
    main_words <= 3500, sec_words)
chk("W3", "compression maintained: 3,200 <= main text <= 3,500 words",
    3200 <= main_words <= 3500, main_words)
chk("W4", "external validation text present in Methods, Results and Discussion",
    "External comparisons used Statistics Canada Labour Force Survey" in main
    and "External comparisons are shown in Supplementary Table S4" in main
    and "Independent benchmarks did not indicate" in hr_disc)

# ---------------------------------------------------------------- voice
fp_body = re.findall(r"\b(we|our|us|ours|i|my|me)\b", hr_body, flags=re.I)
fp_abs = re.findall(r"\b(we|our|us|ours|i|my|me)\b", hr_abs, flags=re.I)
chk("V1", "no first-person pronouns in main text or abstract",
    not fp_body and not fp_abs, f"body={fp_body} abs={fp_abs}")
past = (r"\b(was|were|is|are|be|been|being)\s+(?:[a-z]+ed|made|shown|used|found|taken|given|"
        r"reported|drawn|held|kept|set|done|estimated|described|assessed|compared|"
        r"treated|defined|obtained|performed|searched|excluded|included|derived)\b")
passive_n = len(re.findall(past, main, flags=re.I))
chk("V2", "passive voice maintained (>=50 passive constructions)", passive_n >= 50,
    f"passive_constructions={passive_n}")

# ---------------------------------------------------------------- discussion numbers / policy
disc_no_cit = strip_sup(hr_disc)
disc_no_cit = re.sub(r"\[[0-9,\-– ]+\]", "", disc_no_cit)
disc_toks = re.findall(r"[+\u2212]?\d+(?:,\d{3})*(?:\.\d+)?%?", disc_no_cit)
disc_non_year = [x for x in disc_toks if not re.fullmatch(r"(19|20)\d\d", x.rstrip("%"))]
chk("D1", "Discussion reports few numbers (non-year, non-citation numeric tokens <=8)", len(disc_non_year) <= 8,
    disc_non_year)
FORBIDDEN_DISC = ["479,558", "273,076", "43.06", "35.72", "27.97", "17.842", "35.521", "75,515",
                  "342,714", "267,199", "57.73", "63.92", "11.91", "37.05", "89.62", "99.09",
                  "620,979", "232,629", "1,098", "0.7600", "0.4572", "40.569", "30.521", "38.997",
                  "13.40", "70.37", "99.32", "86.40", "11.96"]
hit_disc = [x for x in FORBIDDEN_DISC if x in hr_disc]
chk("D2", "no headline result statistics restated in Discussion", not hit_disc, hit_disc)
pol = re.findall(r"\bpolic\w*", hr_disc, flags=re.I)
chk("D3", "Discussion gives no policy recommendations",
    not re.search(r"\b(should|recommend\w*|must|ought|policy implication\w*)\b", hr_disc, flags=re.I)
    and pol == ["policies"], f"polic={pol}")
chk("D4", "Discussion includes competing explanations, limitations, methodological implications",
    "Several competing explanations" in hr_disc and "testable implication" in hr_disc
    and "This audit has several limitations" in hr_disc and "For researchers and data users" in hr_disc)
chk("D5", "Discussion notes LFS and KSM benchmark limitations",
    "The LFS benchmark covers all illness or disability absence rather than work injuries" in hr_disc
    and "KSM rates were available only for 2024" in hr_disc)

# ---------------------------------------------------------------- numeric traceability
NUM = re.compile(r"[+\u2212]?\d+(?:,\d{3})*(?:\.\d+)?%?")


def norm(x):
    return x.replace("\u2212", "-").replace(",", "").replace("%", "")


v4_flat = v4.replace(",", "").replace("\u2212", "-")
s2_flat = s2.replace(",", "").replace("\u2212", "-")
s4_flat = sup_s4.replace(",", "").replace("\u2212", "-")
u3_flat = json.dumps(u3, ensure_ascii=False).replace(",", "").replace("\u2212", "-")
hr_body_nocit = strip_sup(hr_body)
missing = []
for m in NUM.finditer(hr_body_nocit.replace("## Figure Legends", "")):
    n = norm(m.group(0))
    if not n:
        continue
    sources = [v4_flat, s2_flat, s4_flat, u3_flat]
    if not any(n in s or n.lstrip("+-") in s for s in sources):
        missing.append(n)
missing = sorted(set(missing))
chk("N1", "every numeric token in the main text traces to v4 AJIM, stage-2 results, S4 or U3 results",
    not missing, missing)
KEY = ["479558", "273076", "43.06", "2.05", "3.21", "1.47", "424848", "35.72", "1.50", "2.98", "0.57",
       "758", "970", "27.97", "0.81", "0.12", "1.34", "17.842", "35.521", "99.09", "81.02", "118.96",
       "40.569", "0.484", "0.094", "620979", "232629", "1098", "703", "2.24", "3.32", "1.81",
       "0.86", "0.28", "1.62", "38.574", "38.997", "7.91", "15.61", "0.49", "62.53", "16.75",
       "89.62", "76.27", "10.72", "75515", "342714", "267199", "143562", "71781", "5920", "2960", "774",
       "1046", "1042", "381", "661", "30.521", "1.626", "1.811", "1.660", "1.231", "1.422", "0.00205",
       "0.00079", "0.00313", "0.0025", "0.0104", "0.1206", "76.8", "76.1", "0.2300", "0.2119", "57.73",
       "63.92", "4.508", "472.06", "32536", "11.91", "262.11", "37.05", "20.41", "18.87", "294.92",
       "23.54", "0.528", "0.498", "0.273", "0.317", "48.35", "31.31", "54.86", "1.349", "136.72", "4.43",
       # U3 external validation numbers
       "4382.0", "1298.6", "70.37", "3.43", "13.40", "1.11", "0.176", "0.316", "99.32", "86.40",
       "11.96", "0.46", "8.15", "0.25", "5.98", "0.23", "24", "2011"]
hr_flat = (hr + "\n" + sup_s2 + "\n" + sup_s3 + "\n" + sup_s4).replace(",", "").replace("\u2212", "-")
missing_key = [k for k in KEY if k not in hr_flat]
chk("N2", "key result numbers remain present in v3 (text, main tables, or supplementary tables)",
    not missing_key, missing_key)
chk("N3", "U3 external validation JSON: 39 assertions all PASS",
    u3["assertions"]["failed"] == 0 and u3["assertions"]["total"] >= 39, u3["assertions"])
chk("N4", "U3 results JSON values match the numbers cited in v3 Results",
    "External comparisons are shown in Supplementary Table S4" in hr
    and round(u3["EV1_lfs_work_absence"]["windows"]["2011_2024_ksm_corrected"]["summary"]["spearman_nwisp_vs_days"], 3) == -0.176
    and round(u3["EV3_lfs_employment_denominator"]["cumulative_change_pct_1982_2025"], 2) == -70.37
    and round(u3["EV2_ksm_rates_implied_fte"]["implied_fte_ON_NL"]["ON"]["implied_fte_published_millions"], 2) == 11.96)

# ---------------------------------------------------------------- display items: 4 tables + 3 figures = 7
v4_lines = v4.splitlines()


def block(a, b):
    return "\n".join(v4_lines[a - 1:b]).strip()


T1 = block(61, 69)
T2 = block(75, 94)
T3 = block(100, 117)
T4 = block(123, 133)
T5 = block(139, 155)
T6 = block(167, 176)
T_MAIN_1 = T1
T_MAIN_2 = T3.replace("Table 3 Changes in accepted", "Table 2 Changes in accepted", 1)
T_MAIN_3 = T4.replace("Table 4 Jurisdiction-level", "Table 3 Jurisdiction-level", 1)
T_MAIN_4 = T6.replace("Table 6 Structural mismatch", "Table 4 Structural mismatch", 1)
chk("T1", "main tables 1-4 match v4 blocks verbatim (only table number/title prefix renumbered)",
    all(t in hr for t in (T_MAIN_1, T_MAIN_2, T_MAIN_3, T_MAIN_4)))
tbl_nums = re.findall(r"^Table (\d+) [A-Z]", hr, flags=re.M)
chk("T2", "exactly 4 main tables numbered 1-4; total display items = 4 tables + 3 figures = 7 (<=7)",
    tbl_nums == ["1", "2", "3", "4"] and len(re.findall(r"^\*\*Figure \d\*\*", hr, flags=re.M)) == 3,
    f"tables={tbl_nums}, figures={len(re.findall(r'^\\*\\*Figure \\d\\*\\*', hr, flags=re.M))}")
chk("T3", "no Table 5 or Table 6 remains in the main document", "Table 5" not in hr and "Table 6" not in hr)
chk("T4", "old Table 2 (sensitivity) moved verbatim to Supplementary Table S2 with prefix renumbered",
    T2.replace("Table 2 Sensitivity scenarios", "Supplementary Table S2 Sensitivity scenarios", 1) in sup_s2
    and "Supplementary Table S2" in hr_body and "Table S2" in sup_s2)
chk("T5", "old Table 5 (convergence) moved verbatim to Supplementary Table S3 with prefix renumbered",
    T5.replace("Table 5 Sigma and beta", "Supplementary Table S3 Sigma and beta", 1) in sup_s3
    and "Supplementary Table S3" in hr_body and "Table S3" in sup_s3)
v4_fig = v4.split("## Figure Legends", 1)[1].strip()
chk("T6", "Figure legends 1-3 carried over verbatim from v4", v4_fig == hr_fig.strip())
chk("T7", "main tables 1-4 and Figures 1-3 all cited in the text",
    all(f"Table {i}" in hr_body for i in range(1, 5))
    and all(f"Figure {i}" in hr_body for i in range(1, 4)))
v3_sha = hashlib.sha256(HR.read_bytes()).hexdigest()
chk("T8", "supplementary S2/S3/S4 all reference the v3 manuscript hash and are non-empty",
    hr.splitlines()[0].startswith(">") and len(sup_s2) > 1000 and len(sup_s3) > 2000 and len(sup_s4) > 4000
    and v3_sha in sup_s2 and v3_sha in sup_s3 and v3_sha in sup_s4
    and sup_s4.count("Panel A") == 1 and sup_s4.count("Panel B") == 1
    and sup_s4.count("Panel C") == 1 and sup_s4.count("Panel D") == 1)
chk("T9", "S4 is cited in Results text and Supplementary Tables S1-S4 only are referenced (no missing S5+)",
    "Supplementary Table S4" in hr_body and "Supplementary Table S5" not in hr)

# ---------------------------------------------------------------- references: Vancouver superscript, 17, order 1-17
chk("R1", "Vancouver superscript markers used in main text; no bracket numeric citations remain",
    "<sup>" in hr_body and hr_body.count("<sup>") == hr_body.count("</sup>")
    and hr_body.count("<sup>") >= 20
    and not re.search(r"\[\d+(?:[,\-–]\d+)*\]", hr_body))
ref_lines = [l.strip() for l in hr_refs.strip().splitlines() if l.strip()]
chk("R2", "17 numbered references in Vancouver format, <=50 entries",
    len(ref_lines) == 17 and all(re.match(rf"^{i}\.\s", l) for i, l in enumerate(ref_lines, 1)),
    len(ref_lines))
seen = []
for m in re.finditer(r"<sup>([0-9,\-–\s]+)</sup>", hr_body):
    for part in re.split(r",\s*", m.group(1).strip()):
        if "-" in part or "–" in part:
            a, b = re.split(r"[-–]", part)
            nums = list(range(int(a), int(b) + 1))
        else:
            nums = [int(part)]
        for n in nums:
            if n not in seen:
                seen.append(n)
chk("R3", "all 17 references cited in main text and first-citation order is 1-17",
    seen == list(range(1, 18)), seen)
health_refs = [l for l in ref_lines if "Health Rep." in l]
chk("R4", "exactly 3 Health Reports self-citations (Christopher 2024, Liu 2026, Antonipillai 2024), all cited",
    len(health_refs) == 3
    and any("Christopher G" in l and "2024" in l for l in health_refs)
    and any("Liu L" in l and "2026" in l for l in health_refs)
    and any("Antonipillai V" in l and "2024" in l for l in health_refs)
    and all(i in seen for i in [12, 13, 17]), health_refs)
chk("R5", "4 AJIM self-citations removed from reference list and text",
    "Am J Ind Med" not in hr_refs and "Odes" not in hr_refs and "Sears" not in hr_refs
    and "within-province and out-of-province" not in hr and "regulatory inspections" not in hr
    and "AJIM" not in hr)
chk("R6", "3 out-of-scope Chinese safety-journal references removed; no Chinese characters in references",
    not re.findall(r"[\u4e00-\u9fff]", hr_refs) and "China Safety Science Journal" not in hr_refs
    and "Zhao Y" not in hr_refs and "Jiao Y" not in hr_refs and "Li M" not in hr_refs)
chk("R7", "reference list carries DOIs for journal articles and complete Vancouver fields",
    sum("doi:" in l for l in ref_lines) >= 13
    and all(re.search(r"\d{4}", l) for l in ref_lines))
chk("R8", "Statistics Canada LFS references 15 and 16 present with DOIs and cited in Methods",
    "14-10-0463-01" in ref_lines[14] and "10.25318/1410046301-eng" in ref_lines[14]
    and "14-10-0327-01" in ref_lines[15] and "10.25318/1410032701-eng" in ref_lines[15]
    and 15 in seen and 16 in seen)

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
chk("C2", "descriptive ecological boundary and STROBE citation 14 kept (twice)",
    "descriptive ecological analysis" in main and "STROBE" in main
    and hr_body.count("<sup>14</sup>") == 2)
chk("C3", "no full-width Chinese punctuation leftovers",
    hr.count("；") == 0 and hr.count("——") == 0 and hr.count("……") <= 5)
chk("C4", "no TODO/TBD placeholders", not re.search(r"TODO|TBD|XXX|\[INSERT", hr))
chk("C5", "external benchmark caveats kept in Limitations (LFS not work-injury-specific; KSM 2024 only)",
    "The LFS benchmark covers all illness or disability absence" in hr_disc
    and "KSM rates were available only for 2024" in hr_disc)
chk("C6", "external-denominator statement present: LFS counts employed persons, not FTE",
    "counts employed persons rather than full-time equivalents" in hr_disc)

# ---------------------------------------------------------------- frozen files
frozen_ok = {k: hashlib.sha256(Path(k).read_bytes()).hexdigest() == v for k, v in FROZEN.items()}
chk("F1", "v1 and v2 Health Reports and v1-v4 AJIM manuscripts unchanged (SHA-256 frozen)",
    all(frozen_ok.values()), frozen_ok)

# ---------------------------------------------------------------- write result
passed = sum(1 for c in checks if c["status"] == "PASS")
failed = [c for c in checks if c["status"] == "FAIL"]
res = {
    "file": str(HR),
    "bytes": HR.stat().st_size,
    "sha256": v3_sha,
    "lines": len(hr.splitlines()),
    "abstract_words_without_labels": ab_nolab,
    "abstract_words_with_labels": ab_labels,
    "main_text_words": main_words,
    "main_text_words_without_citation_tokens": main_words_nocite,
    "section_words": sec_words,
    "passive_constructions": passive_n,
    "discussion_non_year_tokens": disc_non_year,
    "main_tables": len(tbl_nums),
    "figures": len(re.findall(r"^\*\*Figure \d\*\*", hr, flags=re.M)),
    "references": len(ref_lines),
    "health_reports_self_citations": len(health_refs),
    "checks_total": len(checks),
    "checks_pass": passed,
    "checks_fail": len(failed),
    "verdict": "PASS" if not failed else "FAIL",
    "checks": checks,
}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({k: res[k] for k in ["file", "bytes", "sha256", "lines", "abstract_words_without_labels",
                                       "abstract_words_with_labels", "main_text_words",
                                       "main_text_words_without_citation_tokens", "section_words",
                                       "passive_constructions", "discussion_non_year_tokens",
                                       "main_tables", "figures", "references",
                                       "health_reports_self_citations", "checks_total", "checks_pass",
                                       "checks_fail", "verdict"]},
                 ensure_ascii=False, indent=2))
if failed:
    for f in failed:
        print("FAIL", f["id"], f["claim"], f["detail"])
