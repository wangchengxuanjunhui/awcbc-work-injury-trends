# -*- coding: utf-8 -*-
"""R-04 U3: external validation and robustness for Manuscript_en_v3_HealthReports.md.

Three external comparisons that use sources outside the AWCBC NWISP report:
  EV1  Statistics Canada Labour Force Survey (LFS) work absence of full-time
       employees by province, annual 2011-2025 (Table 14-10-0463-01).
  EV2  KSM lost-time injury rates per 100 full-time-equivalent employees,
       2024 and 2021-2023 average, from the Tucker and Keefe 2026 report
       (Table 10, page 24), with implied-FTE plausibility bounds against LFS
       annual employment 2024 (Table 14-10-0327-01).
  EV3  LFS annual national employment 1982-2025 as an external denominator
       for accepted lost-time claims per 100,000 employed persons.

Reads only frozen inputs; writes
  - upgrade_U3_external_validation.json (all results and assertions)
  - 阶段3-AWCBC索赔死亡趋势/Supplementary_Table_S4_HealthReports.md
Exits nonzero if any assertion fails.
"""
import csv
import hashlib
import io
import json
import math
import re
import statistics
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D1 = BASE / "阶段1-AWCBC索赔死亡趋势"
D2 = BASE / "阶段2-AWCBC索赔死亡趋势"
D3 = BASE / "阶段3-AWCBC索赔死亡趋势"
SRC = BASE / "_src" / "round015_awcbc" / "retreat_r04"
LFS_DIR = SRC / "external_lfs"
OUT_JSON = SRC / "upgrade_U3_external_validation.json"
OUT_S4 = D3 / "Supplementary_Table_S4_HealthReports.md"

TUCKER_PDF = D1 / "_cache" / "2026ReportonWorkplaceFatalitiesandInjuriesApril27.pdf"
LFS_ABSENCE_CSV = LFS_DIR / "14100463.csv"
LFS_EMPLOY_CSV = LFS_DIR / "14100327.csv"
ZIP_ABSENCE = LFS_DIR / "14100463-eng.zip"
ZIP_EMPLOY = LFS_DIR / "14100327-eng.zip"
TUCKER_SHA = "df2c876e2659e643a1e50bbdfd0d4426a2b71256a3456fa50166f829338cc3af"
ZIP_ABSENCE_SHA = "1960c0cdd8fe6aad29ca7cc72a46e2f06130abee21a98395c3ed39462b84e5d4"
ZIP_EMPLOY_SHA = "6c13ce1dd34c507ad84c37dbea52dabb38c72f2db893260e0966e4b789b4445f"

V3_META = SRC / "build_en_v3_healthreports_meta.json"

PROVINCES = {
    "Newfoundland and Labrador": "NL",
    "Prince Edward Island": "PE",
    "Nova Scotia": "NS",
    "New Brunswick": "NB",
    "Quebec": "QC",
    "Ontario": "ON",
    "Manitoba": "MB",
    "Saskatchewan": "SK",
    "Alberta": "AB",
    "British Columbia": "BC",
}
CODES = ["NL", "PE", "NS", "NB", "QC", "ON", "MB", "SK", "AB", "BC"]
ALL_JUR = CODES + ["NT/NU", "YT"]
DAYS_CAT = "Days lost per worker in a year, illness or disability"
INACT_CAT = "Inactivity rate, illness or disability"

# KSM 2024 lost-time injury rate per 100 FTE employees (Tucker & Keefe 2026,
# Table 10, page 24): (2021-2023 average rate, 2024 rate, printed change %)
KSM_RATES_2024 = {
    "NL": (1.5, 1.3, -14),
    "PE": (1.3, 1.2, -6),
    "NS": (1.6, 1.4, -8),
    "NB": (1.1, 1.1, -1),
    "QC": (2.3, 1.8, -24),
    "ON": (1.3, 1.2, -12),
    "MB": (2.6, 2.6, -1),
    "SK": (2.0, 1.8, -11),
    "AB": (1.7, 1.4, -22),
    "BC": (2.2, 2.0, -10),
    "NT/NU": (1.8, 1.5, -20),
}
PDF_T10_ROWS = {
    "NL": "Newfoundland and Labrador 1.5 1.3 -14%",
    "PE": "Prince Edward Island* 1.3 1.2 -6%",
    "NS": "Nova Scotia 1.6 1.4 -8%",
    "NB": "New Brunswick 1.1 1.1 -1%",
    "QC": "Quebec 2.3 1.8 -24%",
    "ON": "Ontario 1.3 1.2 -12%",
    "MB": "Manitoba 2.6 2.6 -1%",
    "SK": "Saskatchewan 2.0 1.8 -11%",
    "AB": "Alberta 1.7 1.4 -22%",
    "BC": "British Columbia 2.2 2.0 -10%",
    "NT/NU": "NWT/Nunavut* 1.8 1.5 -20%",
}

checks = []


def rh(x, nd):
    return float(Decimal(repr(float(x))).quantize(Decimal("1." + "0" * nd), rounding=ROUND_HALF_UP))


def chk(cid, claim, ok, detail=""):
    checks.append({"id": cid, "claim": claim, "status": "PASS" if ok else "FAIL", "detail": detail})
    if not ok:
        print("FAIL", cid, claim, detail)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pct(a, b):
    return (b - a) / a * 100.0


def rank(v):
    s = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and v[s[j + 1]] == v[s[i]]:
            j += 1
        for k in range(i, j + 1):
            r[s[k]] = (i + j) / 2.0 + 1
        i = j + 1
    return r


def spearman(x, y):
    rx, ry = rank(x), rank(y)
    n = len(x)
    mx, my = sum(rx) / n, sum(ry) / n
    cov = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    return cov / math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    cov = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return cov / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))


def loglin_annual(years, values):
    xs = [math.log(v) for v in values]
    n = len(years)
    mx = sum(years) / n
    my = sum(xs) / n
    b = sum((x - mx) * (v - my) for x, v in zip(years, xs)) / sum((x - mx) ** 2 for x in years)
    return (math.exp(b) - 1) * 100.0, b


# ---------------------------------------------------------------- inputs
chk("H1", "Tucker & Keefe 2026 PDF matches stage-2 recorded SHA-256",
    sha256(TUCKER_PDF) == TUCKER_SHA, sha256(TUCKER_PDF))
chk("H2", "StatCan table 14-10-0463-01 zip matches recorded SHA-256",
    sha256(ZIP_ABSENCE) == ZIP_ABSENCE_SHA, sha256(ZIP_ABSENCE))
chk("H3", "StatCan table 14-10-0327-01 zip matches recorded SHA-256",
    sha256(ZIP_EMPLOY) == ZIP_EMPLOY_SHA, sha256(ZIP_EMPLOY))
chk("H4", "LFS absence CSV SHA-256 recorded",
    sha256(LFS_ABSENCE_CSV) != "", sha256(LFS_ABSENCE_CSV))
chk("H5", "LFS employment CSV SHA-256 recorded",
    sha256(LFS_EMPLOY_CSV) != "", sha256(LFS_EMPLOY_CSV))

# Table 10 verification against the PDF text (page 24, 1-based)
try:
    import pymupdf
    _doc = pymupdf.open(str(TUCKER_PDF))
    p24 = re.sub(r"\s+", " ", _doc[23].get_text())
    for code, row in PDF_T10_ROWS.items():
        chk("PDF10-" + code, "Table 10 row present on page 24: " + code,
            row in p24, row)
except Exception as exc:  # pragma: no cover
    chk("PDF10", "Tucker PDF page 24 text could be read", False, repr(exc))

# LFS absence
lfs = {}
with io.open(LFS_ABSENCE_CSV, encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        if r["GEO"] in PROVINCES and r["Gender"] == "Total - Gender":
            lfs[(PROVINCES[r["GEO"]], r["REF_DATE"], r["Work absence statistics"])] = (
                float(r["VALUE"]) if r["VALUE"] not in ("", "..") else None)

# LFS employment
emp_ca = {}
emp_prov_2024 = {}
with io.open(LFS_EMPLOY_CSV, encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        if (r["Labour force characteristics"] == "Employment"
                and r["Gender"] == "Total - Gender"
                and r["Age group"] == "15 years and over"):
            if r["GEO"] == "Canada" and r["REF_DATE"].isdigit() and 1982 <= int(r["REF_DATE"]) <= 2025:
                emp_ca[int(r["REF_DATE"])] = float(r["VALUE"])
            elif r["GEO"] in PROVINCES and r["REF_DATE"] == "2024":
                emp_prov_2024[PROVINCES[r["GEO"]]] = float(r["VALUE"])

chk("H6", "LFS employment series covers 44 years 1982-2025 with no gaps",
    len(emp_ca) == 44 and all(y in emp_ca for y in range(1982, 2026)), len(emp_ca))
chk("H7", "LFS employment 2024 available for all 10 provinces",
    set(emp_prov_2024) == set(CODES), sorted(emp_prov_2024))

# NWISP panels
ltc = {}
with io.open(D2 / "ltc_jurisdiction_year_panel.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        ltc[(r["jurisdiction"], int(r["year"]))] = int(r["lost_time_claims"])
national = {}
with io.open(D2 / "national_series_1982_2025.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["year"].isdigit():
            national[int(r["year"])] = r

ksm = {}
with io.open(D2 / "ksm_2024_crosswalk.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        ksm[r["jurisdiction"]] = r

KSM_CORR = {"ON": 71781, "NL": 2960}
chk("H8", "KSM 2024 crosswalk gives ON 71,781 and NL 2,960 (exact 2.000-fold of NWISP)",
    int(ksm["ON"]["ksm_2024_ltc"]) == 71781 and int(ksm["NL"]["ksm_2024_ltc"]) == 2960
    and ksm["ON"]["ratio_nwisp_to_ksm"] == "2.0" and ksm["NL"]["ratio_nwisp_to_ksm"] == "2.0",
    (ksm["ON"]["ksm_2024_ltc"], ksm["NL"]["ksm_2024_ltc"]))
chk("H9", "NWISP 2024 national = 342,714; KSM-corrected 2024 = 267,199",
    int(national[2024]["ltc_total"]) == 342714 and int(national[2024]["ltc_ksm_adj_total"]) == 267199,
    (national[2024]["ltc_total"], national[2024]["ltc_ksm_adj_total"]))


def nwisp(j, y, ksm_corr=False):
    if ksm_corr and y == 2024 and j in KSM_CORR:
        return KSM_CORR[j]
    return ltc[(j, y)]


# ---------------------------------------------------------------- EV1: LFS work absence
def window_summary(end_year, ksm_corr):
    rows = {}
    for j in CODES:
        n_chg = pct(nwisp(j, 2011), nwisp(j, end_year, ksm_corr))
        d_chg = pct(lfs[(j, "2011", DAYS_CAT)], lfs[(j, str(end_year), DAYS_CAT)])
        i_chg = pct(lfs[(j, "2011", INACT_CAT)], lfs[(j, str(end_year), INACT_CAT)])
        rows[j] = {"nwisp_change_pct": n_chg, "days_change_pct": d_chg, "inactivity_change_pct": i_chg}
    nj = [rows[j]["nwisp_change_pct"] for j in CODES]
    dj = [rows[j]["days_change_pct"] for j in CODES]
    ij = [rows[j]["inactivity_change_pct"] for j in CODES]
    summary = {
        "nwisp_falling_provinces": sum(1 for v in nj if v < 0),
        "nwisp_median_change_pct": statistics.median(nj),
        "nwisp_min_change_pct": min(nj), "nwisp_max_change_pct": max(nj),
        "lfs_days_rising_provinces": sum(1 for v in dj if v > 0),
        "lfs_days_median_change_pct": statistics.median(dj),
        "lfs_days_min_change_pct": min(dj), "lfs_days_max_change_pct": max(dj),
        "lfs_inactivity_rising_provinces": sum(1 for v in ij if v > 0),
        "lfs_inactivity_median_change_pct": statistics.median(ij),
        "spearman_nwisp_vs_days": spearman(nj, dj),
        "pearson_nwisp_vs_days": pearson(nj, dj),
    }
    return rows, summary


ev1 = {}
for key, end, corr in [("2011_2023", 2023, False), ("2011_2024_published", 2024, False),
                       ("2011_2024_ksm_corrected", 2024, True), ("2011_2025", 2025, False)]:
    rows, summary = window_summary(end, corr)
    ev1[key] = {"rows": rows, "summary": summary}

prim = ev1["2011_2024_ksm_corrected"]["rows"]
prim_s = ev1["2011_2024_ksm_corrected"]["summary"]
chk("EV1-1", "2011-2024 KSM-corrected: NWISP claims fell in 5 of 10 provinces (median -1.11%)",
    prim_s["nwisp_falling_provinces"] == 5 and round(prim_s["nwisp_median_change_pct"], 2) == -1.11,
    prim_s)
chk("EV1-2", "2011-2024 LFS days lost for illness/disability rose in 9 of 10 provinces (median +13.40%)",
    prim_s["lfs_days_rising_provinces"] == 9 and round(prim_s["lfs_days_median_change_pct"], 2) == 13.40,
    prim_s)
chk("EV1-3", "2011-2024 provincial changes not positively correlated (Spearman -0.176; Pearson -0.316)",
    round(prim_s["spearman_nwisp_vs_days"], 3) == -0.176 and round(prim_s["pearson_nwisp_vs_days"], 3) == -0.316,
    prim_s)
chk("EV1-4", "2011-2023 sensitivity: LFS days rose in 10 of 10 provinces; Spearman -0.200",
    ev1["2011_2023"]["summary"]["lfs_days_rising_provinces"] == 10
    and round(ev1["2011_2023"]["summary"]["spearman_nwisp_vs_days"], 3) == -0.200,
    ev1["2011_2023"]["summary"])
chk("EV1-5", "2011-2024 published sensitivity: NWISP median +5.04%; Spearman +0.152",
    round(ev1["2011_2024_published"]["summary"]["nwisp_median_change_pct"], 2) == 5.04
    and round(ev1["2011_2024_published"]["summary"]["spearman_nwisp_vs_days"], 3) == 0.152,
    ev1["2011_2024_published"]["summary"])
chk("EV1-6", "2011-2025 sensitivity: LFS days rose in 10 of 10 provinces; Spearman +0.115",
    ev1["2011_2025"]["summary"]["lfs_days_rising_provinces"] == 10
    and round(ev1["2011_2025"]["summary"]["spearman_nwisp_vs_days"], 3) == 0.115,
    ev1["2011_2025"]["summary"])
# count ranges and inactivity
chk("EV1-7", "primary range of provincial changes: NWISP -32.39% to +26.66%; LFS days -2.41% to +30.77%",
    round(prim_s["nwisp_min_change_pct"], 2) == -32.39 and round(prim_s["nwisp_max_change_pct"], 2) == 26.66
    and round(prim_s["lfs_days_min_change_pct"], 2) == -2.41 and round(prim_s["lfs_days_max_change_pct"], 2) == 30.77,
    prim_s)
chk("EV1-8", "LFS inactivity rate for illness/disability rose in 9 of 10 provinces 2011-2024 (median +13.99%)",
    prim_s["lfs_inactivity_rising_provinces"] == 9
    and round(prim_s["lfs_inactivity_median_change_pct"], 2) == 13.99, prim_s)

# Canada national row
can_nw_2011 = int(national[2011]["ltc_total"])
can_nw_2024 = int(national[2024]["ltc_ksm_adj_total"])
can_nw_2025 = int(national[2025]["ltc_total"])
can_days_2011 = lfs[("ON", "2011", DAYS_CAT)]  # Canada equals ON? no: read Canada below
# read Canada row directly
can_lfs = {}
with io.open(LFS_ABSENCE_CSV, encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        if r["GEO"] == "Canada" and r["Gender"] == "Total - Gender":
            can_lfs[(r["REF_DATE"], r["Work absence statistics"])] = float(r["VALUE"])
canada_row = {
    "nwisp_2011": can_nw_2011,
    "nwisp_2024_ksm_corrected": can_nw_2024,
    "nwisp_change_pct": pct(can_nw_2011, can_nw_2024),
    "lfs_days_2011": can_lfs[("2011", DAYS_CAT)],
    "lfs_days_2024": can_lfs[("2024", DAYS_CAT)],
    "lfs_days_change_pct": pct(can_lfs[("2011", DAYS_CAT)], can_lfs[("2024", DAYS_CAT)]),
    "lfs_inactivity_2011": can_lfs[("2011", INACT_CAT)],
    "lfs_inactivity_2024": can_lfs[("2024", INACT_CAT)],
    "lfs_inactivity_change_pct": pct(can_lfs[("2011", INACT_CAT)], can_lfs[("2024", INACT_CAT)]),
}
chk("EV1-9", "Canada: NWISP claims +7.09% 2011-2024 (KSM-corrected) while LFS days lost rose +15.38%",
    round(canada_row["nwisp_change_pct"], 2) == 7.09
    and round(canada_row["lfs_days_change_pct"], 2) == 15.38, canada_row)

# ---------------------------------------------------------------- EV2: KSM rates and implied FTE
rate_changes = {j: v[2] for j, v in KSM_RATES_2024.items()}
chk("EV2-1", "KSM lost-time injury rate 2024 vs 2021-2023 average fell in 11 of 11 jurisdictions with data",
    sum(1 for v in rate_changes.values() if v < 0) == 11 and max(rate_changes.values()) < 0,
    rate_changes)
chk("EV2-2", "KSM rate change ON -12% and NL -14% (2024 vs 2021-2023 average)",
    rate_changes["ON"] == -12 and rate_changes["NL"] == -14, rate_changes)
chg = {}
for j in ALL_JUR:
    chg[j] = pct(ltc[(j, 2023)], ltc[(j, 2024)])
chk("EV2-3", "Published NWISP 2024 count changes vs 2023: ON +99.32%, NL +86.40%, YT +110.90%",
    round(chg["ON"], 2) == 99.32 and round(chg["NL"], 2) == 86.40 and round(chg["YT"], 2) == 110.90, chg)

implied = {}
for j in ("ON", "NL"):
    rate = KSM_RATES_2024[j][1]
    lo, hi = rate - 0.05, rate + 0.05  # rounding interval of one-decimal rate
    pub = ltc[(j, 2024)]
    cor = KSM_CORR[j]
    e = emp_prov_2024[j]  # thousands of employed persons
    implied[j] = {
        "rate_2024": rate,
        "rate_rounding_bounds": [round(lo, 2), round(hi, 2)],
        "nwisp_published_2024": pub,
        "ksm_corrected_2024": cor,
        "implied_fte_published_millions": pub / rate * 100 / 1e6,
        "implied_fte_published_bounds_millions": [pub / hi * 100 / 1e6, pub / lo * 100 / 1e6],
        "implied_fte_ksm_millions": cor / rate * 100 / 1e6,
        "implied_fte_ksm_bounds_millions": [cor / hi * 100 / 1e6, cor / lo * 100 / 1e6],
        "lfs_employment_2024_millions": e / 1000.0,
        "ratio_published_to_employment": (pub / rate * 100 / 1e6) / (e / 1000.0),
        "ratio_ksm_to_employment": (cor / rate * 100 / 1e6) / (e / 1000.0),
    }
chk("EV2-4", "ON published 2024 value implies 11.96 million FTE (11.48-12.48) > LFS employment 8.15 million (47% above)",
    round(implied["ON"]["implied_fte_published_millions"], 2) == 11.96
    and round(implied["ON"]["lfs_employment_2024_millions"], 2) == 8.15
    and round(implied["ON"]["ratio_published_to_employment"], 2) == 1.47
    and implied["ON"]["implied_fte_published_bounds_millions"][0] > implied["ON"]["lfs_employment_2024_millions"],
    implied["ON"])
chk("EV2-5", "NL published 2024 value implies 0.46 million FTE (0.44-0.47) > LFS employment 0.25 million (86% above)",
    rh(implied["NL"]["implied_fte_published_millions"], 2) == 0.46
    and rh(implied["NL"]["lfs_employment_2024_millions"], 2) == 0.25
    and rh(implied["NL"]["ratio_published_to_employment"], 2) == 1.86
    and implied["NL"]["implied_fte_published_bounds_millions"][0] > implied["NL"]["lfs_employment_2024_millions"],
    implied["NL"])
chk("EV2-6", "KSM-corrected counts imply 5.98 million (ON, 0.73 of employment) and 0.23 million (NL, 0.93)",
    round(implied["ON"]["implied_fte_ksm_millions"], 2) == 5.98
    and round(implied["ON"]["ratio_ksm_to_employment"], 2) == 0.73
    and round(implied["NL"]["implied_fte_ksm_millions"], 2) == 0.23
    and round(implied["NL"]["ratio_ksm_to_employment"], 2) == 0.93, implied)

# all other provinces: implied FTE below or equal to LFS employment
others = {}
for j in CODES:
    if j in ("ON", "NL"):
        continue
    rate = KSM_RATES_2024[j][1]
    others[j] = (ltc[(j, 2024)] / rate * 100 / 1e6) / (emp_prov_2024[j] / 1000.0)
chk("EV2-7", "For the other 8 provinces the published 2024 counts imply FTE at or below LFS employment (ratio <= 1.00)",
    all(v <= 1.0 for v in others.values()), others)

# ---------------------------------------------------------------- EV3: external employment denominator
rate_series = {}
for y in (1982, 1993, 2023, 2024, 2025):
    ltc_val = int(national[y]["ltc_total"])
    if y == 2024:
        ltc_ksm = int(national[y]["ltc_ksm_adj_total"])
        rate_series[y] = {
            "ltc_published": ltc_val, "ltc_ksm_corrected": ltc_ksm,
            "employment_millions": emp_ca[y] / 1000.0,
            "claims_per_100k_published": ltc_val / emp_ca[y] * 100,
            "claims_per_100k_ksm": ltc_ksm / emp_ca[y] * 100,
        }
    else:
        rate_series[y] = {
            "ltc_published": ltc_val, "employment_millions": emp_ca[y] / 1000.0,
            "claims_per_100k": ltc_val / emp_ca[y] * 100,
        }
years = list(range(1982, 2026))
rates_all = [int(national[y]["ltc_total"]) / emp_ca[y] * 100 for y in years]
ann_rate, _ = loglin_annual(years, rates_all)
cum_rate = pct(rates_all[0], rates_all[-1])
ev3 = {
    "points": rate_series,
    "rate_1982": rates_all[0],
    "rate_2025": rates_all[-1],
    "cumulative_change_pct_1982_2025": cum_rate,
    "log_linear_annual_change_pct_1982_2025": ann_rate,
    "employment_1982_millions": emp_ca[1982] / 1000.0,
    "employment_2025_millions": emp_ca[2025] / 1000.0,
}
chk("EV3-1", "Claims per 100,000 employed: 4,382.0 in 1982 and 1,298.6 in 2025 (round 1 dp)",
    round(rates_all[0], 1) == 4382.0 and round(rates_all[-1], 1) == 1298.6,
    (round(rates_all[0], 1), round(rates_all[-1], 1)))
chk("EV3-2", "External-denominator cumulative change -70.37% and annual -3.43% (1982-2025)",
    round(cum_rate, 2) == -70.37 and round(ann_rate, 2) == -3.43,
    (round(cum_rate, 2), round(ann_rate, 2)))
chk("EV3-3", "LFS employment rose from 10.94 million (1982) to 21.03 million (2025), so the count decline is not explained by employment",
    round(emp_ca[1982] / 1000.0, 2) == 10.94 and round(emp_ca[2025] / 1000.0, 2) == 21.03,
    (emp_ca[1982] / 1000.0, emp_ca[2025] / 1000.0))

# ---------------------------------------------------------------- write JSON
out = {
    "meta": {
        "stage": "R-04 U3 external validation",
        "date": "2026-12-30",
        "inputs": {
            "lfs_absence_zip_sha256": ZIP_ABSENCE_SHA,
            "lfs_abs_absence_csv_sha256": sha256(LFS_ABSENCE_CSV),
            "lfs_absence_source_url": "https://www150.statcan.gc.ca/n1/tbl/csv/14100463-eng.zip",
            "lfs_absence_table": "Statistics Canada Table 14-10-0463-01 (Work absence of full-time employees by geography, annual), DOI 10.25318/1410046301-eng, 2011-2025",
            "lfs_employ_zip_sha256": ZIP_EMPLOY_SHA,
            "lfs_employ_csv_sha256": sha256(LFS_EMPLOY_CSV),
            "lfs_employ_source_url": "https://www150.statcan.gc.ca/n1/tbl/csv/14100327-eng.zip",
            "lfs_employ_table": "Statistics Canada Table 14-10-0327-01 (Labour force characteristics by sex and detailed age group, annual), DOI 10.25318/1410032701-eng, 1976-2025",
            "tucker_pdf_sha256": TUCKER_SHA,
            "tucker_table10": "2026 Report on Work Fatality and Injury Rates in Canada, Table 10, page 24",
            "download_date": "2026-12-30",
            "nwisp_ltc_panel": str(D2 / "ltc_jurisdiction_year_panel.csv"),
            "nwisp_national": str(D2 / "national_series_1982_2025.csv"),
            "ksm_crosswalk": str(D2 / "ksm_2024_crosswalk.csv"),
        },
    },
    "EV1_lfs_work_absence": {
        "windows": ev1,
        "canada_2011_2024": canada_row,
    },
    "EV2_ksm_rates_implied_fte": {
        "ksm_table10": {j: {"rate_2021_2023": v[0], "rate_2024": v[1], "rate_change_pct": v[2]}
                        for j, v in KSM_RATES_2024.items()},
        "nwisp_2023_2024_pct_change": chg,
        "implied_fte_ON_NL": implied,
        "implied_fte_ratio_other_provinces": others,
    },
    "EV3_lfs_employment_denominator": ev3,
    "assertions": {"total": len(checks), "passed": sum(1 for c in checks if c["status"] == "PASS"),
                   "failed": sum(1 for c in checks if c["status"] == "FAIL")},
    "checks": checks,
}
OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
print("assertions:", out["assertions"])
assert out["assertions"]["failed"] == 0

# ---------------------------------------------------------------- write Supplementary Table S4
v3_sha = json.loads(V3_META.read_text(encoding="utf-8"))["output_sha256"]

lines = []
lines.append("# Supplementary Material · Health Reports · Table S4")
lines.append("")
lines.append("**Companion manuscript:** `Manuscript_en_v3_HealthReports.md` (Health Reports, Methodological Insights; R-04 U3; SHA-256 `%s`)." % v3_sha)
lines.append("")
lines.append("Supplementary Table S4 External validation: Labour Force Survey work absence, employment denominator, and Key Statistical Measures lost-time injury rates")
lines.append("")
lines.append("**Panel A. Provincial comparison, 2011 to 2024**")
lines.append("")
lines.append("| Province | NWISP lost-time claims, 2011 | NWISP lost-time claims, 2024 (KSM-corrected) | NWISP change, % | LFS days lost per worker, illness or disability, 2011 | 2024 | Change, % | LFS inactivity rate, illness or disability, 2011 | 2024 | Change, % |")
lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for j in CODES:
    r = prim[j]
    lines.append("| %s | %d | %d | %+.2f | %.1f | %.1f | %+.2f | %.1f | %.1f | %+.2f |" % (
        j, nwisp(j, 2011), nwisp(j, 2024, True), r["nwisp_change_pct"],
        lfs[(j, "2011", DAYS_CAT)], lfs[(j, "2024", DAYS_CAT)], r["days_change_pct"],
        lfs[(j, "2011", INACT_CAT)], lfs[(j, "2024", INACT_CAT)], r["inactivity_change_pct"]))
lines.append("| Canada | %d | %d | %+.2f | %.1f | %.1f | %+.2f | %.1f | %.1f | %+.2f |" % (
    canada_row["nwisp_2011"], canada_row["nwisp_2024_ksm_corrected"], canada_row["nwisp_change_pct"],
    canada_row["lfs_days_2011"], canada_row["lfs_days_2024"], canada_row["lfs_days_change_pct"],
    canada_row["lfs_inactivity_2011"], canada_row["lfs_inactivity_2024"], canada_row["lfs_inactivity_change_pct"]))
lines.append("")
lines.append("Note: NWISP lost-time claims are the published AWCBC values for 2011 and the KSM-corrected 2024 values (Ontario 71,781 and Newfoundland and Labrador 2,960 in place of the published 143,562 and 5,920). LFS values are Statistics Canada Table 14-10-0463-01 (full-time employees, total gender; 10 provinces, territories not covered). The Canada row for NWISP is the national series (2011 = 249,511; 2024 KSM-corrected = 267,199). Provincial changes are calculated within jurisdiction from unrounded published values; medians and ranges are across the 10 provinces.")
lines.append("")
lines.append("**Panel B. Sensitivity across comparison windows**")
lines.append("")
lines.append("| Window | NWISP provinces falling | NWISP median change, % | NWISP range, % | LFS days rising (provinces) | LFS days median change, % | LFS days range, % | Spearman r | Pearson r |")
lines.append("|---|---:|---:|---|---:|---:|---|---:|---:|")
label_map = [
    ("2011_2023", "2011 to 2023"),
    ("2011_2024_published", "2011 to 2024, published 2024"),
    ("2011_2024_ksm_corrected", "2011 to 2024, KSM-corrected 2024 (primary)"),
    ("2011_2025", "2011 to 2025"),
]
for key, label in label_map:
    s = ev1[key]["summary"]
    lines.append("| %s | %d/10 | %+.2f | %+.2f to %+.2f | %d/10 | %+.2f | %+.2f to %+.2f | %+.3f | %+.3f |" % (
        label, s["nwisp_falling_provinces"], s["nwisp_median_change_pct"],
        s["nwisp_min_change_pct"], s["nwisp_max_change_pct"], s["lfs_days_rising_provinces"],
        s["lfs_days_median_change_pct"], s["lfs_days_min_change_pct"], s["lfs_days_max_change_pct"],
        s["spearman_nwisp_vs_days"], s["pearson_nwisp_vs_days"]))
lines.append("")
lines.append("Note: Spearman and Pearson correlations are across the 10 provinces between the provincial percentage change in NWISP accepted lost-time claims and the provincial percentage change in LFS days lost per worker for illness or disability. In the primary window the LFS inactivity rate for illness or disability rose in 9 of 10 provinces (median +13.99%).")
lines.append("")
lines.append("**Panel C. KSM lost-time injury rate, published and KSM-corrected 2024 counts, and implied full-time-equivalent employment**")
lines.append("")
lines.append("| Jurisdiction | KSM rate 2021-2023 average (per 100 FTE) | KSM rate 2024 | Rate change, % | NWISP 2023 | NWISP 2024 published | Change, % | NWISP 2024 KSM-corrected | Change, % | Implied FTE from published 2024 (million) | Implied FTE from KSM-corrected 2024 (million) | LFS employment 2024 (million) |")
lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for j in ALL_JUR:
    if j in KSM_RATES_2024:
        r3, r24, rc = KSM_RATES_2024[j]
        rate_txt = "%.1f" % r3
        r24_txt = "%.1f" % r24
        rc_txt = "%+d" % rc
        cor = KSM_CORR.get(j, ltc[(j, 2024)])
        fte_pub = ltc[(j, 2024)] / r24 * 100 / 1e6
        fte_ksm = cor / r24 * 100 / 1e6
        emp_txt = ("%.2f" % rh(emp_prov_2024[j] / 1000.0, 2)) if j in emp_prov_2024 else "Not covered by LFS"
        fte_pub_txt = "%.2f" % rh(fte_pub, 2)
        fte_ksm_txt = "%.2f" % rh(fte_ksm, 2)
    else:
        rate_txt = "Not available"; r24_txt = "Not available"; rc_txt = "Not available"
        cor = None
        fte_pub_txt = "Not computable"; fte_ksm_txt = "Not computable"
        emp_txt = "Not covered by LFS"
    cor_txt = str(cor) if cor is not None else "Not available"
    cor_chg = "%+.2f" % pct(ltc[(j, 2023)], cor) if cor is not None else "Not comparable"
    lines.append("| %s | %s | %s | %s | %d | %d | %+.2f | %s | %s | %s | %s | %s |" % (
        j, rate_txt, r24_txt, rc_txt, ltc[(j, 2023)], ltc[(j, 2024)], chg[j],
        cor_txt, cor_chg, fte_pub_txt, fte_ksm_txt, emp_txt))
lines.append("")
lines.append("Note: KSM lost-time injury rates per 100 full-time-equivalent (FTE) employees are from Table 10 (page 24) of the 2026 report by Tucker and Keefe: the 2021-2023 average rate, the 2024 rate and the printed percentage change. Rates are rounded to one decimal place; implied FTE is the count divided by the rounded rate and multiplied by 100, so it has about 4% relative rounding uncertainty. For Ontario the published count implies 11.48 to 12.48 million FTE (LFS employment 8.15 million), whereas the KSM-corrected count implies 5.74 to 6.24 million; for Newfoundland and Labrador the published count implies 0.44 to 0.47 million FTE (LFS employment 0.25 million), whereas the KSM-corrected count implies 0.22 to 0.24 million. LFS employment is annual employment of persons aged 15 years and over, total gender (Table 14-10-0327-01).")
lines.append("")
lines.append("**Panel D. External employment denominator, national series, 1982 to 2025**")
lines.append("")
lines.append("| Year | NWISP national lost-time claims | LFS employment (million) | Claims per 100,000 employed persons |")
lines.append("|---|---:|---:|---:|")
lines.append("| 1982 | %d | %.2f | %s |" % (rate_series[1982]["ltc_published"], rate_series[1982]["employment_millions"], "{:,.1f}".format(rate_series[1982]["claims_per_100k"])))
lines.append("| 1993 | %d | %.2f | %s |" % (rate_series[1993]["ltc_published"], rate_series[1993]["employment_millions"], "{:,.1f}".format(rate_series[1993]["claims_per_100k"])))
lines.append("| 2023 | %d | %.2f | %s |" % (rate_series[2023]["ltc_published"], rate_series[2023]["employment_millions"], "{:,.1f}".format(rate_series[2023]["claims_per_100k"])))
lines.append("| 2024, published | %d | %.2f | %s |" % (rate_series[2024]["ltc_published"], rate_series[2024]["employment_millions"], "{:,.1f}".format(rate_series[2024]["claims_per_100k_published"])))
lines.append("| 2024, KSM-corrected | %d | %.2f | %s |" % (rate_series[2024]["ltc_ksm_corrected"], rate_series[2024]["employment_millions"], "{:,.1f}".format(rate_series[2024]["claims_per_100k_ksm"])))
lines.append("| 2025 | %d | %.2f | %s |" % (rate_series[2025]["ltc_published"], rate_series[2025]["employment_millions"], "{:,.1f}".format(rate_series[2025]["claims_per_100k"])))
lines.append("")
lines.append("Note: Claims per 100,000 employed persons are NWISP national accepted lost-time claims divided by LFS annual employment of persons aged 15 years and over, total gender, multiplied by 100,000 (Table 14-10-0327-01). LFS employment rose from 10.94 million in 1982 to 21.03 million in 2025. Across 1982-2025 the rate fell from 4,382.0 to 1,298.6 per 100,000 (-70.37%, log-linear annual change -3.43%). Employment is a person count and not a full-time-equivalent count, so this rate is an external-denominator comparison rather than a KSM-equivalent incidence rate.")
lines.append("")
# typographic minus for negative numbers (leave hyphenated year ranges untouched)
lines = [re.sub(r"(?<![0-9A-Za-z])-(?=[0-9])", "\u2212", l) for l in lines]
OUT_S4.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("wrote", OUT_S4, OUT_S4.stat().st_size)
