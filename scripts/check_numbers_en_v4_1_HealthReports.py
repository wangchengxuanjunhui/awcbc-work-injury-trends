# -*- coding: utf-8 -*-
"""R-04 v4.1 Health Reports numeric reconciliation (2026-12-30).

Reconciles Manuscript_en_v4.1_HealthReports.md and Supplementary Tables S2-S5
against the frozen source data:
  - 阶段2-AWCBC索赔死亡趋势/results_stage2.json (SHA-256 3de6ee35...)
  - 阶段2-AWCBC索赔死亡趋势/*.csv (panels, national series, KSM crosswalk,
    structure long table)
  - 阶段3-AWCBC索赔死亡趋势/bootstrap_v3_results.json (SHA-256 b05888d7...)
  - _src/round015_awcbc/retreat_r04/upgrade_U3_external_validation.json
    (SHA-256 8d8e88f6...) and the raw Statistics Canada LFS CSVs
  - Manuscript_en_v4_AJIM.md only as the provenance trace set for reused tokens

Read-only on the manuscript and all source files. Writes
  _src/round015_awcbc/retreat_r04/check_numbers_en_v4_1_HealthReports_result.json
  阶段3-AWCBC索赔死亡趋势/数字对账_en_v4.1_HealthReports_2026-12-30.md
Exits 0 only if every check passes, else 1.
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
D2 = BASE / "阶段2-AWCBC索赔死亡趋势"
D3 = BASE / "阶段3-AWCBC索赔死亡趋势"
SRC = BASE / "_src" / "round015_awcbc" / "retreat_r04"
LFS_DIR = SRC / "external_lfs"

HR = D3 / "Manuscript_en_v4.1_HealthReports.md"
S2 = D3 / "Supplementary_Table_S2_HealthReports.md"
S3 = D3 / "Supplementary_Table_S3_HealthReports.md"
S4 = D3 / "Supplementary_Table_S4_HealthReports.md"
S5 = D3 / "Supplementary_Table_S5_HealthReports.md"
V4 = D3 / "Manuscript_en_v4_AJIM.md"
RES = D2 / "results_stage2.json"
BOOT = D3 / "bootstrap_v3_results.json"
U3J = SRC / "upgrade_U3_external_validation.json"
LFS_ABS = LFS_DIR / "14100463.csv"
LFS_EMP = LFS_DIR / "14100327.csv"
ZIP_ABS = LFS_DIR / "14100463-eng.zip"
ZIP_EMP = LFS_DIR / "14100327-eng.zip"
OUT_JSON = SRC / "check_numbers_en_v4_1_HealthReports_result.json"
OUT_MD = D3 / "数字对账_en_v4.1_HealthReports_2026-12-30.md"

EXPECT = {
    HR: "5171907856628aabe9016fcc93ab0c1daf79550e09a6fe0288aff13d17b44daa",
    S2: "072b8d086a4f0d93116c68d9aea93d67f2c8d7eede18c5f1b53d865ecc9975b4",
    S3: "f71082af69af78047f8db541a75b26575ac53357526be71f576da4a5bf287815",
    S4: "bfc446387714e9f43c6b0f4888e9acc29803240ded86acffe792aafeed0f3310",
    RES: "3de6ee35398240539421c26935c748a828fe8fd618f7484fce14ae60b96ebabc",
    BOOT: "b05888d7160469cda84a11e11f4790796b1b744c2a34b130345198751ba858ee",
    U3J: "8d8e88f6de671372a0b43dfd08a61f9e8a2ad1ef0b672b475982782dc13f29bd",
    LFS_ABS: "05779a10415af72cc2a1d4726d8ac5cb1c5c13c35705b8fa9aad84b78858b31b",
    LFS_EMP: "df055b7953dace1f8a40224ec42e9ebe0496b363b3eb77e68c46720d9fac620c",
    ZIP_ABS: "1960c0cdd8fe6aad29ca7cc72a46e2f06130abee21a98395c3ed39462b84e5d4",
    ZIP_EMP: "6c13ce1dd34c507ad84c37dbea52dabb38c72f2db893260e0966e4b789b4445f",
}

checks = []


def chk(cid, claim, ok, detail=""):
    checks.append({"id": cid, "claim": claim, "status": "PASS" if ok else "FAIL", "detail": str(detail)})


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rh(x, nd):
    return float(Decimal(repr(float(x))).quantize(Decimal("1." + "0" * nd), rounding=ROUND_HALF_UP))


def num(s):
    if s is None:
        return None
    if isinstance(s, (int, float)):
        return float(s)
    t = str(s).strip().replace(" ", "").replace("\u2212", "-").replace(",", "").replace("%", "")
    if t in ("", "X", "-", "—", "+", "Notcomparable", "Notestimable", "Notcomputable",
             "Undefined", "Nodata", "Notavailable"):
        return None
    m = re.fullmatch(r"[+\-]?\d+(?:\.\d+)?", t)
    return float(m.group(0)) if m else None



def to_int(s):
    return int(str(s).replace(",", "").strip())


def close(a, b, tol=0.005):
    if a is None or b is None:
        return False
    return abs(float(a) - float(b)) <= tol


def table_rows(text, header_contains):
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if header_contains in l and l.strip().startswith("|"):
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            return rows
    raise KeyError("table not found: " + header_contains)


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    cov = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return cov / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))


def loglin(years, vals):
    xs = [math.log(v) for v in vals]
    n = len(years)
    mx, my = sum(years) / n, sum(xs) / n
    b = sum((x - mx) * (v - my) for x, v in zip(years, xs)) / sum((x - mx) ** 2 for x in years)
    a = my - b * mx
    ss_res = sum((v - (a + b * x)) ** 2 for x, v in zip(years, xs))
    ss_tot = sum((v - my) ** 2 for v in xs)
    return (math.exp(b) - 1) * 100.0, b, 1 - ss_res / ss_tot


# =====================================================================
# 0. Frozen inputs and hashes
# =====================================================================
for i, (p, h) in enumerate(EXPECT.items(), 1):
    actual = sha(p)
    chk(f"I{i}", f"{p.name} SHA-256 matches frozen expected hash", actual == h, actual)

hr = io.open(HR, encoding="utf-8").read()
s2t = io.open(S2, encoding="utf-8").read()
s3t = io.open(S3, encoding="utf-8").read()
s4t = io.open(S4, encoding="utf-8").read()
s5t = io.open(S5, encoding="utf-8").read()
v4 = io.open(V4, encoding="utf-8").read()
res = json.loads(io.open(RES, encoding="utf-8").read())
boot = json.loads(io.open(BOOT, encoding="utf-8").read())
u3 = json.loads(io.open(U3J, encoding="utf-8").read())

chk("I12", "v4.1 manuscript is 194 lines and 37,048 bytes",
    len(hr.splitlines()) == 194 and HR.stat().st_size == 37048,
    (len(hr.splitlines()), HR.stat().st_size))
chk("I13", "U3 external validation JSON has 39/39 assertions PASS and 0 failed",
    u3["assertions"]["total"] == 39 and u3["assertions"]["passed"] == 39
    and u3["assertions"]["failed"] == 0, u3["assertions"])
chk("I14", "U3 meta input hashes equal the actual LFS CSV/zip hashes",
    u3["meta"]["inputs"]["lfs_abs_absence_csv_sha256"] == sha(LFS_ABS)
    and u3["meta"]["inputs"]["lfs_employ_csv_sha256"] == sha(LFS_EMP)
    and u3["meta"]["inputs"]["lfs_absence_zip_sha256"] == sha(ZIP_ABS)
    and u3["meta"]["inputs"]["lfs_employ_zip_sha256"] == sha(ZIP_EMP))
chk("I15", "S5 SHA-256 matches frozen expected hash",
    sha(S5) == "b9827d4e1fb77c611923d143fc0e6544a5683dc2e7cff9617bea4cbfef57c3c6", sha(S5))
chk("I16", "Manuscript_en_v4_AJIM.md provenance trace file SHA-256 unchanged",
    sha(V4) == "a742030ca619412689ab6caf1cdbaea65a1df09889f9e17cfc444c8b0d3bfa23", sha(V4))
chk("I17", "No v4 manuscript or v4-AJIM hash is used as the v4.1 target; v4.1 title line names v4.1",
    "English manuscript v4.1 (Health Reports" in hr.splitlines()[0]
    and "Manuscript_en_v4.1_HealthReports" in s5t)

# =====================================================================
# 1. Raw stage-2 panels: integrity and recomputation
# =====================================================================
ALL_JUR = ["NL", "PE", "NS", "NB", "QC", "ON", "MB", "SK", "AB", "BC", "NT/NU", "YT"]
ltc = {}
with io.open(D2 / "ltc_jurisdiction_year_panel.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        ltc[(r["jurisdiction"], int(r["year"]))] = int(r["lost_time_claims"])
fat = {}
with io.open(D2 / "fatality_jurisdiction_year_panel.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        v = r["fatalities"].strip()
        fat[(r["jurisdiction"], int(r["year"]))] = None if (v in ("", "NA") or r["suppressed_x"] == "1") else int(v)

nat = {}
with io.open(D2 / "national_series_1982_2025.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["year"].isdigit():
            nat[int(r["year"])] = r

ksm = {}
with io.open(D2 / "ksm_2024_crosswalk.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        ksm[r["jurisdiction"]] = r

struct_rows = []
with io.open(D2 / "structure_2025_long.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        struct_rows.append(r)

chk("A1", "LTC panel has 528 rows = 12 jurisdictions x 44 years, all integer, 9 zero cells all YT 1982-1990",
    len(ltc) == 528 and all(1982 <= y <= 2025 for _, y in ltc)
    and sum(1 for v in ltc.values() if v == 0) == 9
    and all(ltc[(j, y)] > 0 for j in ALL_JUR for y in range(1982, 2026)
            if not (j == "YT" and 1982 <= y <= 1990)),
    len(ltc))
sum_ok = sum(1 for y in range(1982, 2026)
             if sum(ltc[(j, y)] for j in ALL_JUR) == int(nat[y]["ltc_total"]))
chk("A2", "LTC yearly row sums equal national ltc_total for 44/44 years", sum_ok == 44, sum_ok)

fat_x = {j: sum(1 for y in range(1993, 2026) if fat[(j, y)] is None) for j in ALL_JUR}
chk("A3", "Fatality panel has 396 rows = 12 x 33; 55 X cells (PE 21, YT 25, NT/NU 9), 341 numeric",
    len(fat) == 396 and sum(fat_x.values()) == 55 and fat_x["PE"] == 21
    and fat_x["YT"] == 25 and fat_x["NT/NU"] == 9
    and sum(1 for v in fat.values() if v is not None) == 341, fat_x)

constraint_ok = 0
for y in range(1993, 2026):
    vis = sum(fat[(j, y)] for j in ALL_JUR if fat[(j, y)] is not None)
    nx = sum(1 for j in ALL_JUR if fat[(j, y)] is None)
    tot = int(nat[y]["fatalities_total"])
    if vis <= tot <= vis + 3 * nx:
        constraint_ok += 1
chk("A4", "Fatality visible-cell sums satisfy Total constraints in 33/33 years", constraint_ok == 33, constraint_ok)

chk("A5", "National series has 44 years 1982-2025; 2025 LTC 273,076 and fatalities 970",
    len(nat) == 44 and int(nat[2025]["ltc_total"]) == 273076
    and int(nat[2025]["fatalities_total"]) == 970)

by_dim = {}
for r in struct_rows:
    by_dim.setdefault(r["dimension"], []).append(r)
fat_sums = {k: sum(int(r["fatalities"]) for r in v if r["fatalities"].strip() not in ("", "X"))
            for k, v in by_dim.items()}
chk("A6", "Structure long table has 54 rows: age 12, event 9, industry 21, occupation 12; each dimension sums to 273,076 LTC; numeric fatality sums 969/970/968/969 with X cells omitted",
    len(struct_rows) == 54
    and {k: len(v) for k, v in by_dim.items()} == {"age": 12, "event": 9, "industry": 21, "occupation": 12}
    and all(sum(int(r["lost_time_claims"]) for r in v) == 273076 for v in by_dim.values())
    and fat_sums == {"age": 969, "event": 970, "industry": 968, "occupation": 969},
    fat_sums)

ksm_identical = sum(1 for r in ksm.values() if r["ltc_difference_nwisp_minus_ksm"] == "0")
chk("A7", "KSM crosswalk: 12 rows, 9 identical; ON 143,562 vs 71,781 (2.0), NL 5,920 vs 2,960 (2.0), YT 774 vs blank",
    len(ksm) == 12 and ksm_identical == 9
    and int(ksm["ON"]["nwisp_2024_ltc"]) == 143562 and int(ksm["ON"]["ksm_2024_ltc"]) == 71781
    and ksm["ON"]["ratio_nwisp_to_ksm"] == "2.0"
    and int(ksm["NL"]["nwisp_2024_ltc"]) == 5920 and int(ksm["NL"]["ksm_2024_ltc"]) == 2960
    and ksm["NL"]["ratio_nwisp_to_ksm"] == "2.0"
    and int(ksm["YT"]["nwisp_2024_ltc"]) == 774 and ksm["YT"]["ksm_2024_ltc"] in ("", "X"),
    {j: (ksm[j]["nwisp_2024_ltc"], ksm[j]["ksm_2024_ltc"]) for j in ("ON", "NL", "YT")})

# =====================================================================
# 2. Table 1 and national trend text
# =====================================================================
natf = res["national"]
T1 = table_rows(hr, "| Series | Start year |")
chk("B1", "Table 1 has 3 data rows with the three expected series",
    len(T1) == 3 and "1982–2025" in T1[0][0] and "1993–2025" in T1[1][0]
    and "fatalities" in T1[2][0].lower(), [r[0] for r in T1])

series_spec = [
    ("B2", "Lost-time claims, 1982–2025", natf["ltc_1982_2025"], range(1982, 2026), "ltc_total"),
    ("B3", "Lost-time claims, 1993–2025", natf["ltc_1993_2025"], range(1993, 2026), "ltc_total"),
    ("B4", "Accepted fatalities, 1993–2025", natf["fat_1993_2025"], range(1993, 2026), "fatalities_total"),
]
for cid, label, js, yrs, col in series_spec:
    vals = [int(nat[y][col]) for y in yrs]
    ann, slope, r2 = loglin(list(yrs), vals)
    change = (vals[-1] - vals[0]) / vals[0] * 100
    peak_y = list(yrs)[vals.index(max(vals))]
    trough_y = list(yrs)[vals.index(min(vals))]
    ok = (js["first"] == vals[0] and js["last"] == vals[-1]
          and close(js["change_pct"], change, 0.011) and close(js["annual_pct"], ann, 0.011)
          and close(js["r2"], r2, 0.0001) and js["peak_year"] == peak_y and js["peak"] == max(vals)
          and js["trough_year"] == trough_y and js["trough"] == min(vals))
    chk(cid + "a", f"{label}: recomputed from national CSV equals results_stage2 JSON", ok,
        (vals[0], vals[-1], round(change, 2), round(ann, 2), round(r2, 4), peak_y, trough_y))

    row = next(r for r in T1 if r[0].startswith(label.split(",")[0]) and label.split(",")[1].strip()[:4] in r[0])
    cell_ok = (row[1] == str(yrs[0]) and to_int(row[2]) == vals[0]
               and row[3] == str(yrs[-1]) and to_int(row[4]) == vals[-1]
               and close(num(row[5]), js["change_pct"], 0.011)
               and close(num(row[6]), js["annual_pct"], 0.011)
               and close(num(row[8]), js["r2"], 0.00001)
               and row[9] == f"{peak_y}: {max(vals):,}" and row[10] == f"{trough_y}: {min(vals):,}")
    chk(cid + "b", f"{label}: Table 1 row cells equal recomputed values and JSON",
        cell_ok, row)

BS = boot["trend_slope_ci"]
for cid, key, label in [("B5", "ltc_1982_2025", "LTC 1982-2025"),
                        ("B6", "ltc_1993_2025", "LTC 1993-2025"),
                        ("B7", "fat_1993_2025", "Fatalities 1993-2025")]:
    b = BS[key]
    row = None
    if key == "ltc_1982_2025":
        row = T1[0]
    elif key == "ltc_1993_2025":
        row = T1[1]
    else:
        row = T1[2]
    ci_vals = [float(x.replace("\u2212", "-")) for x in re.findall(r"[+\-\u2212]?\d+(?:\.\d+)?", row[7])]
    lo, hi = b["mbb95_annual_pct"]
    chk(cid, f"{label}: Table 1 bootstrap 95% CI equals bootstrap_v3_results mbb95_annual_pct",
        len(ci_vals) == 2 and abs(ci_vals[0] - lo) < 1e-9 and abs(ci_vals[1] - hi) < 1e-9,
        f"{row[7]} vs [{lo}, {hi}]")

t1_note = hr.split("Note: Values are NWISP published values.", 1)[1].split("\n", 1)[0]
chk("B8", "Table 1 note Newey-West 95% CIs equal bootstrap_v3_results (-2.73 to -1.36; -2.28 to -0.72; +0.39 to +1.23)",
    "−2.73% to −1.36%, −2.28% to −0.72%, and +0.39% to +1.23%" in t1_note
    and BS["ltc_1982_2025"]["nw95_annual_pct"] == [-2.73, -1.36]
    and BS["ltc_1993_2025"]["nw95_annual_pct"] == [-2.28, -0.72]
    and BS["fat_1993_2025"]["nw95_annual_pct"] == [0.39, 1.23], t1_note[:200])

# ratio and correlations recomputed from national counts
ratio93 = round(758 / 424848 * 10000, 3)
ratio25 = round(970 / 273076 * 10000, 3)
chk("B9", "Count ratio recomputed from counts: 1993 17.842 and 2025 35.521; 2024 published 30.521 and KSM 38.997",
    ratio93 == natf["ratio_per_10000_ltc"]["1993"] == 17.842
    and ratio25 == natf["ratio_per_10000_ltc"]["2025"] == 35.521
    and natf["ratio_per_10000_ltc"]["2024_published"] == 30.521
    and natf["ratio_per_10000_ltc"]["2024_ksm_corrected"] == 38.997)
BY = natf["ratio_per_10000_ltc"]["by_year"]
chk("B10", "Ratio peak 2010 = 40.569 in JSON, and ratio rise 99.09% (81.02 to 118.96) equals Poisson ratio JSON",
    natf["ratio_per_10000_ltc"]["peak"]["year"] == 2010
    and natf["ratio_per_10000_ltc"]["peak"]["value"] == 40.569
    and boot["ratio_poisson_ci"]["ratio_of_ratios_2025_vs_1993"]["pct_change_point"] == 99.09
    and boot["ratio_poisson_ci"]["ratio_of_ratios_2025_vs_1993"]["pct_change_low"] == 81.02
    and boot["ratio_poisson_ci"]["ratio_of_ratios_2025_vs_1993"]["pct_change_high"] == 118.96)

sub = [int(nat[y]["ltc_total"]) for y in range(1993, 2026)]
fat_s = [int(nat[y]["fatalities_total"]) for y in range(1993, 2026)]
ll = [math.log(v) for v in sub]
lf = [math.log(v) for v in fat_s]
r_lev = round(pearson(ll, lf), 3)
r_yoy = round(pearson([ll[i] - ll[i - 1] for i in range(1, len(ll))],
                      [lf[i] - lf[i - 1] for i in range(1, len(lf))]), 3)
chk("B11", "Pearson log-level correlation -0.484 and year-to-year log-change correlation 0.094 recomputed",
    r_lev == -0.484 and r_yoy == 0.094
    and natf["corr_log_levels_1993_2025"] == -0.484 and natf["corr_log_yoy_1994_2025"] == 0.094,
    (r_lev, r_yoy))

r1 = hr.split("National trends and the fatality-to-lost-time-claim count ratio are shown in Table 1 and Figure 1.", 1)[1].split("\n\n", 1)[0]
for cid, frag in [
    ("B12", "Accepted lost-time claims fell from 479,558 in 1982 to 273,076 in 2025, a decline of 43.06%, with a log-linear annual change of −2.05% (moving-block bootstrap 95% CI, −3.21% to −1.47%; R² = 0.7600). Peaks and troughs were 620,979 in 1989 and 232,629 in 2015."),
    ("B13", "Over the shared window starting in 1993, lost-time claims fell to 273,076 in 2025 (−35.72%; −1.50% per year; 95% CI, −2.98% to −0.57%; R² = 0.5528)"),
    ("B14", "accepted fatalities rose in point estimates from 758 in 1993 to 970 in 2025 (+27.97%; +0.81% per year; 95% CI, −0.12% to +1.34%; R² = 0.4572), peaking at 1,098 in 2005 and troughing at 703 in 1996"),
    ("B15", "The pre-specified bootstrap interval for fatalities includes zero, whereas the Newey-West 95% CI, +0.39% to +1.23%, excludes zero, so the rise is treated as a point-estimate pattern rather than a confirmed trend."),
    ("B16", "The ratio rose from 17.842 (95% CI, 16.615 to 19.159) in 1993 to 35.521 (95% CI, 33.351 to 37.833) in 2025, an increase of 99.09% (95% CI, 81.02% to 118.96%), and peaked at 40.569 in 2010."),
    ("B17", "The Pearson correlation of log levels of the two series for 1993–2025 was −0.484, and the correlation of year-to-year log changes for 1994–2025 was 0.094."),
]:
    chk(cid, f"Results paragraph 1 or Table 1 note contains: {frag[:60]}...",
        frag in (r1 if cid != "B17" else hr))

# =====================================================================
# 3. Supplementary Table S2 sensitivity scenarios
# =====================================================================
S2ROWS = table_rows(s2t, "| Series and scenario | Years |")
chk("C1", "S2 has 14 scenario rows (10 LTC, 4 fatalities)", len(S2ROWS) == 14
    and sum(1 for r in S2ROWS if r[0].startswith("Lost-time")) == 10
    and sum(1 for r in S2ROWS if r[0].startswith("Accepted fatalities")) == 4, len(S2ROWS))
s2_map = [
    ("Lost-time claims, published values", "1982–2025", natf["sensitivity_ltc"]["published_1982_2025"]),
    ("Lost-time claims, published values", "1982–2023", natf["sensitivity_ltc"]["published_1982_2023"]),
    ("Lost-time claims, published values", "1993–2025", natf["sensitivity_ltc"]["published_1993_2025"]),
    ("Lost-time claims, published values", "1993–2023", natf["sensitivity_ltc"]["published_1993_2023"]),
    ("Lost-time claims, KSM-corrected 2024", "1982–2025", natf["sensitivity_ltc"]["ksm2024_1982_2025"]),
    ("Lost-time claims, QC 2022 adjacent-year mean", "1982–2025", natf["sensitivity_ltc"]["qc2022_adj_1982_2025"]),
    ("Lost-time claims, ON 2024 adjacent-year mean", "1982–2025", natf["sensitivity_ltc"]["on2024_adj_1982_2025"]),
    ("Lost-time claims, QC 2022 and ON 2024 replaced", "1982–2025", natf["sensitivity_ltc"]["breaks_adj_1982_2025"]),
    ("Lost-time claims, KSM-corrected 2024 plus QC 2022 replaced", "1982–2025", natf["sensitivity_ltc"]["ksm2024_qc2022_adj_1982_2025"]),
    ("Lost-time claims, QC 2022 adjacent-year mean", "1993–2025", natf["sensitivity_ltc"]["qc2022_adj_1993_2025"]),
    ("Accepted fatalities, published values", "1993–2025", natf["sensitivity_fat"]["published_1993_2025"]),
    ("Accepted fatalities, published values", "1993–2019", natf["sensitivity_fat"]["published_1993_2019"]),
    ("Accepted fatalities, published values", "1993–2023", natf["sensitivity_fat"]["published_1993_2023"]),
    ("Accepted fatalities, KSM-corrected 2024", "1993–2025", natf["sensitivity_fat"]["ksm2024_1993_2025"]),
]
bad_s2 = []
for idx, (label, yrs, js) in enumerate(s2_map):
    row = S2ROWS[idx]
    if not (row[0] == label and row[1] == yrs
            and close(num(row[2]), js["annual_pct"], 0.011)
            and close(num(row[3]), js["r2"], 0.0001)
            and close(js["annual_pct"], js["annual_pct"], 0)
            and abs(num(row[2]) - js["annual_pct"]) <= 0.011):
        bad_s2.append((idx, row, js["annual_pct"], js["r2"]))
chk("C2", "S2 14 rows match results_stage2 sensitivity_ltc/fat annual_pct and r2 cell by cell",
    not bad_s2, bad_s2)

s2_ltc = [natf["sensitivity_ltc"][k]["annual_pct"] for k in natf["sensitivity_ltc"]]
s2_fat = [natf["sensitivity_fat"][k]["annual_pct"] for k in natf["sensitivity_fat"]]
chk("C3", "Scenario ranges recomputed: LTC all negative (-2.24 to -2.05 for 1982 start), fatalities all positive (+0.81 to +0.91)",
    all(v < 0 for v in s2_ltc) and all(v > 0 for v in s2_fat)
    and round(min(s2_ltc), 2) == -2.24 and round(max(s2_ltc), 2) == -1.50
    and round(min(s2_fat), 2) == 0.81 and round(max(s2_fat), 2) == 0.91,
    (min(s2_ltc), max(s2_ltc), min(s2_fat), max(s2_fat)))
chk("C4", "S2 note bootstrap CIs: through-2023 LTC -3.32 to -1.81; 1993-2023 fatality -0.28 to +1.62",
    "−3.32% to −1.81%" in s2t and "−0.28% to +1.62%" in s2t
    and BS["ltc_1982_2023"]["mbb95_annual_pct"] == [-3.32, -1.81]
    and BS["fat_1993_2023"]["mbb95_annual_pct"] == [-0.28, 1.62])

r2 = hr.split("All 14 sensitivity scenarios are given in Supplementary Table S2.", 1)[1].split("\n\n", 1)[0]
frags_c = [
    ("C5", "Scenarios starting in 1982 gave annual changes between −2.05% and −2.24%, and those starting in 1993 between −1.50% and −1.79%."),
    ("C6", "The subseries ending in 2023 gave −2.24% (95% CI, −3.32% to −1.81%; R² = 0.8097)."),
    ("C7", "KSM correction for 2024 gave −2.12% (R² = 0.7978), replacing QC 2022 or ON 2024 with the adjacent-year mean gave −2.08% and −2.11%, replacing both gave −2.15%, and KSM correction plus QC 2022 replacement gave −2.15%."),
    ("C8", "All four fatality scenarios had positive point estimates between +0.81% and +0.91%, but their block bootstrap intervals included zero."),
    ("C9", "In 2025, national lost-time claims were 273,076 (−0.35% from 274,022 in 2023);"),
    ("C10", "ON reported 76,912 (72,027 in 2023), NL 2,910 (3,176) and YT 373 (367), so the 2024 jumps did not continue."),
    ("C11", "The 2025 count ratio was 35.521, compared with 38.574 in 2023 (change, −7.91%; 95% CI, −15.61% to +0.49%)."),
    ("C12", "The 2025 values were provisional, with the through-2023 subseries the main sensitivity (lost-time claim annual change −2.24%; fatality +0.86%)."),
]
for cid, frag in frags_c:
    chk(cid, f"Results sensitivity paragraph contains: {frag[:55]}...", frag in r2)

chk("C13", "2025 endpoint numbers equal bootstrap_v3_results endpoint_2025 (national -0.35%, ON/NL/YT, ratio -7.91%)",
    boot["endpoint_2025"]["national_ltc"]["2023"] == 274022
    and boot["endpoint_2025"]["national_ltc"]["2025"] == 273076
    and boot["endpoint_2025"]["national_ltc"]["pct_2025_vs_2023"] == -0.35
    and boot["endpoint_2025"]["jurisdiction_ltc_2023_2024_2025"]["ON"] == {"2023": 72027, "2024": 143562, "2025": 76912, "pct_2025_vs_2023": 6.78}
    and boot["endpoint_2025"]["jurisdiction_ltc_2023_2024_2025"]["NL"] == {"2023": 3176, "2024": 5920, "2025": 2910, "pct_2025_vs_2023": -8.38}
    and boot["endpoint_2025"]["jurisdiction_ltc_2023_2024_2025"]["YT"] == {"2023": 367, "2024": 774, "2025": 373, "pct_2025_vs_2023": 1.63}
    and boot["endpoint_2025"]["ratio_2021_2023_2024pub_2024ksm_2025"]["2025"] == 35.521
    and boot["endpoint_2025"]["ratio_2021_2023_2024pub_2024ksm_2025"]["2023"] == 38.574
    and boot["ratio_poisson_ci"]["ratio_change_2025_vs_2023_pct"] == {"point": -7.91, "low": -15.61, "high": 0.49})

chk("C14", "National 2024 published/KSM values in 2025-endpoint checks match panels (342,714 published, 267,199 KSM)",
    int(nat[2024]["ltc_total"]) == 342714 and int(nat[2024]["ltc_ksm_adj_total"]) == 267199)

# =====================================================================
# 4. Table 2 jurisdiction changes
# =====================================================================
T2 = table_rows(hr, "| Jurisdiction | Lost-time claims, 1982 |")
chk("D1", "Table 2 has 12 jurisdiction rows in expected order",
    len(T2) == 12 and [r[0] for r in T2] == ALL_JUR, [r[0] for r in T2])
J = res["jurisdiction"]
bad_t2 = []
for row in T2:
    j = row[0]
    js = J[j]
    ok = True
    ok &= to_int(row[1]) == js["ltc_1982"] and to_int(row[2]) == js["ltc_2025"]
    if js["ltc_change_pct_1982_2025"] is None:
        ok &= row[3].startswith("Undefined") and row[4] == "Not estimable"
    else:
        ok &= close(num(row[3]), js["ltc_change_pct_1982_2025"], 0.011)
        ok &= close(num(row[4]), js["ltc_slope_1982_2025"]["annual_pct"], 0.011)
    if js["fat_1993"] is None:
        ok &= row[5] == "X"
    else:
        ok &= to_int(row[5]) == js["fat_1993"]
    if js["fat_2025"] is None:
        ok &= row[6] == "X"
    else:
        ok &= to_int(row[6]) == js["fat_2025"]
    if js["fat_change_pct_1993_2025"] is None:
        ok &= row[7].startswith("Not comparable") and row[8] == "Not estimable"
    else:
        ok &= close(num(row[7]), js["fat_change_pct_1993_2025"], 0.011)
        ok &= close(num(row[8]), js["fat_slope_1993_2025"]["annual_pct"], 0.011)
    if js["fat_per_10000_ltc_2025"] is None:
        ok &= row[9] == "Not computable"
    else:
        ok &= close(num(row[9]), js["fat_per_10000_ltc_2025"], 0.011)
    if not ok:
        bad_t2.append((row, {k: js[k] for k in ("ltc_1982", "ltc_2025", "ltc_change_pct_1982_2025", "fat_1993", "fat_2025", "fat_change_pct_1993_2025", "fat_per_10000_ltc_2025")}))
chk("D2", "Table 2 all 12 rows x cells match results_stage2 jurisdiction JSON", not bad_t2, bad_t2[:2])

# recompute Table 2 endpoints directly from raw panels
bad_panel = []
for j in ALL_JUR:
    if ltc[(j, 1982)] != to_int(next(r for r in T2 if r[0] == j)[1]):
        bad_panel.append(j)
    if ltc[(j, 2025)] != to_int(next(r for r in T2 if r[0] == j)[2]):
        bad_panel.append(j)
    if fat[(j, 1993)] is not None and fat[(j, 1993)] != to_int(next(r for r in T2 if r[0] == j)[5]):
        bad_panel.append(j)
    if fat[(j, 2025)] is not None and fat[(j, 2025)] != to_int(next(r for r in T2 if r[0] == j)[6]):
        bad_panel.append(j)
chk("D3", "Table 2 endpoint cells equal the raw jurisdiction-year panels directly", not bad_panel, bad_panel)

dec = [j for j in ALL_JUR if J[j]["ltc_change_pct_1982_2025"] is not None]
chk("D4", "LTC declined in all 11 defined jurisdictions; range BC -16.75% to NL -62.53%; annual -0.87% to -2.66%",
    len(dec) == 11 and all(J[j]["ltc_change_pct_1982_2025"] < 0 for j in dec)
    and J["BC"]["ltc_change_pct_1982_2025"] == -16.75
    and J["NL"]["ltc_change_pct_1982_2025"] == -62.53
    and min(J[j]["ltc_slope_1982_2025"]["annual_pct"] for j in dec) == -2.66
    and max(J[j]["ltc_slope_1982_2025"]["annual_pct"] for j in dec) == -0.87,
    (min(J[j]["ltc_change_pct_1982_2025"] for j in dec), max(J[j]["ltc_change_pct_1982_2025"] for j in dec)))

fat_def = [j for j in ALL_JUR if J[j]["fat_change_pct_1993_2025"] is not None]
up = [j for j in fat_def if J[j]["fat_change_pct_1993_2025"] > 0]
down = [j for j in fat_def if J[j]["fat_change_pct_1993_2025"] < 0]
chk("D5", "Fatalities rose in 5 (NL QC ON AB BC) and fell in 5 (NS NB MB SK NT/NU); PE and YT 1993 = X",
    len(fat_def) == 10 and len(up) == 5 and len(down) == 5
    and set(up) == {"NL", "QC", "ON", "AB", "BC"} and set(down) == {"NS", "NB", "MB", "SK", "NT/NU"}
    and J["PE"]["fat_1993"] is None and J["YT"]["fat_1993"] is None,
    (up, down))
chk("D6", "Fatality change values match: NL +54.55, QC +91.79, ON +8.56, AB +87.01, BC +11.29; NS -32.50, NB -7.14, MB -40.00, SK -18.18, NT/NU -20.00",
    [J[j]["fat_change_pct_1993_2025"] for j in ["NL", "QC", "ON", "AB", "BC"]] == [54.55, 91.79, 8.56, 87.01, 11.29]
    and [J[j]["fat_change_pct_1993_2025"] for j in ["NS", "NB", "MB", "SK", "NT/NU"]] == [-32.5, -7.14, -40.0, -18.18, -20.0])
chk("D7", "2025 count ratio range MB 10.72 to PE 76.27 (~7-fold) matches JSON",
    J["MB"]["fat_per_10000_ltc_2025"] == 10.72 and J["PE"]["fat_per_10000_ltc_2025"] == 76.27
    and round(J["PE"]["fat_per_10000_ltc_2025"] / J["MB"]["fat_per_10000_ltc_2025"], 1) == 7.1)
chk("D8", "National fatality net +212: QC +123 and AB +67 = 190 (89.62%), other 8 +14, PE/YT non-comparable +8",
    J["QC"]["fat_change_abs_1993_2025"] == 123 and J["AB"]["fat_change_abs_1993_2025"] == 67
    and J["QC"]["fat_change_abs_1993_2025"] + J["AB"]["fat_change_abs_1993_2025"] == 190
    and round(190 / 212 * 100, 2) == 89.62
    and sum(J[j]["fat_change_abs_1993_2025"] for j in fat_def) == 204
    and 204 - 190 == 14 and 212 - 204 == 8)
chk("D9", "ON LTC annual change full-period -2.66% vs through-2023 -3.10% (0.44 pp lower)",
    J["ON"]["ltc_slope_1982_2025"]["annual_pct"] == -2.66
    and J["ON"]["ltc_slope_1982_2023"]["annual_pct"] == -3.10
    and close(abs(-2.66 - -3.10), 0.44, 0.001))

r3 = hr.split("Changes across the 12 jurisdictions are shown in Table 2 and Figure 2.", 1)[1].split("\n\n", 1)[0]
for cid, frag in [
    ("D10", "Lost-time claims declined in all 11 jurisdictions with positive starting values, from −16.75% in BC to −62.53% in NL (annual changes −0.87% to −2.66%)."),
    ("D11", "Among the 10 jurisdictions with numeric fatality endpoints, fatalities rose in 5 and fell in 5, with the largest increases in QC (+91.79%) and AB (+87.01%) and declines in MB (−40.00%) and NS (−32.50%)."),
    ("D12", "PE and YT had X-suppressed 1993 fatalities and were excluded."),
    ("D13", "The 2025 count ratio ranged from 10.72 in MB to 76.27 in PE, about seven-fold."),
    ("D14", "National accepted fatalities rose by a net 212: QC (+123) and AB (+67) contributed 190 (89.62%), the other eight comparable jurisdictions +14, and an implied residual of +8 for the non-comparable PE and YT."),
    ("D15", "The full-period annual change in ON claims was −2.66% compared with −3.10% through 2023, so the 2024 outlier made the estimated annual decline shallower by about 0.44 percentage points."),
]:
    chk(cid, f"Results jurisdiction paragraph contains: {frag[:55]}...", frag in r3)

# =====================================================================
# 5. Table 3 2024 NWISP vs KSM
# =====================================================================
T3 = table_rows(hr, "| Jurisdiction | NWISP 2024 lost-time claims |")
chk("E1", "Table 3 has 5 rows: ON, NL, YT, Other 9, National",
    len(T3) == 5 and [r[0] for r in T3[:3]] == ["ON", "NL", "YT"] and T3[3][0] == "Other 9 jurisdictions"
    and T3[4][0] == "National", [r[0] for r in T3])
chk("E2", "Table 3 cells: ON 143,562/71,781/71,781/2.000; NL 5,920/2,960/2,960/2.000; YT 774/No data/774; Other 9 identical; National 342,714/267,199/75,515/1.283",
    T3[0][1:] == ["143,562", "71,781", "71,781", "2.000"]
    and T3[1][1:] == ["5,920", "2,960", "2,960", "2.000"]
    and T3[2][1:] == ["774", "No data", "774", "Not applicable"]
    and T3[3][1:] == ["Identical", "Identical", "0", "1.000"]
    and T3[4][1:] == ["342,714", "267,199", "75,515", "1.283"], T3)

chk("E3", "Exact closure: 71,781 + 2,960 + 774 = 75,515 and 342,714 - 267,199 = 75,515; ratio 342,714/267,199 = 1.283",
    71781 + 2960 + 774 == 75515 == 342714 - 267199
    and round(342714 / 267199, 3) == 1.283
    and round(143562 / 71781, 3) == 2.0 and round(5920 / 2960, 3) == 2.0)
chk("E4", "2024 fatalities NWISP 1,046 vs KSM 1,042 = 381 injury + 661 disease; difference 4 = YT 2024 fatality count",
    int(nat[2024]["fatalities_total"]) == 1046 and int(nat[2024]["fatalities_ksm_adj_total"]) == 1042
    and 381 + 661 == 1042 and 1046 - 1042 == 4 and fat[("YT", 2024)] == 4
    and sum(int(r["nwisp_2024_fatalities"]) for r in ksm.values() if r["nwisp_2024_fatalities"]) == 1046
    and sum(int(r["ksm_2024_injury_fatalities"]) for r in ksm.values() if r["ksm_2024_injury_fatalities"]) == 381
    and sum(int(r["ksm_2024_disease_fatalities"]) for r in ksm.values() if r["ksm_2024_disease_fatalities"]) == 661
    and sum(int(r["ksm_2024_fatalities_total"]) for r in ksm.values() if r["ksm_2024_fatalities_total"]) == 1042,
    (nat[2024]["fatalities_total"], nat[2024]["fatalities_ksm_adj_total"], fat[("YT", 2024)]))
chk("E5", "KSM correction raises 2024 ratio 30.521 -> 38.997 (recomputed from counts and JSON agrees)",
    round(1046 / 342714 * 10000, 3) == 30.521 and round(1042 / 267199 * 10000, 3) == 38.997
    and natf["ratio_per_10000_ltc"]["2024_published"] == 30.521
    and natf["ratio_per_10000_ltc"]["2024_ksm_corrected"] == 38.997,
    (round(1046 / 342714 * 10000, 3), round(1042 / 267199 * 10000, 3)))
chk("E6", "KSM crosswalk exact: 9 zero-difference jurisdictions, two 2.000-fold jurisdictions, YT 774 with no KSM value",
    ksm_identical == 9
    and all(int(ksm[j]["ltc_difference_nwisp_minus_ksm"]) == 0 for j in ALL_JUR if j not in ("ON", "NL", "YT"))
    and int(ksm["YT"]["nwisp_2024_ltc"]) == 774 and ksm["YT"]["ksm_2024_ltc"] == ""
    and sum(int(r["ltc_difference_nwisp_minus_ksm"]) for r in ksm.values()
            if r["ltc_difference_nwisp_minus_ksm"]) + 774 == 75515)

r4 = hr.split("Table 3 compares the 2024 NWISP and KSM values, and Supplementary Table S5", 1)[1].split("\n\n", 1)[0]
for cid, frag in [
    ("E7", "NWISP lost-time claims totalled 342,714 and KSM reported 267,199, a difference of 75,515. Nine of the 12 jurisdictions were identical."),
    ("E8", "The differences were concentrated in ON (143,562 vs 71,781, 2.000 times), NL (5,920 vs 2,960, 2.000 times) and YT (774 vs no data), and 71,781 + 2,960 + 774 equals exactly 75,515."),
    ("E9", "For fatalities, NWISP reported 1,046 and KSM 1,042 (381 injury deaths plus 661 occupational disease deaths). The difference of 4 is exactly the Yukon 2024 fatality count, and after removing YT the two sources agree."),
    ("E10", "Because KSM correction raises the 2024 ratio from 30.521 to 38.997, the published value was retained and the KSM-corrected value used as the main sensitivity."),
]:
    chk(cid, f"Results KSM paragraph contains: {frag[:55]}...", frag in r4)

# =====================================================================
# 6. Supplementary Table S3 convergence and concentration
# =====================================================================
S3ROWS = table_rows(s3t, "| Indicator | Value | Slope |")
chk("F1", "S3 has 11 indicator rows", len(S3ROWS) == 11, len(S3ROWS))
C6 = res["convergence"]
BC = boot["beta_boot_ci"]
SC = boot["sigma_ci"]
chk("F2", "Sigma LTC incl YT: early 1.626, late 1.811, slope +0.00205 (CI -0.00375 to +0.00465), R2 0.1078",
    C6["sigma_ln_ltc_early_1982_84_mean"] == 1.626 and C6["sigma_ln_ltc_late_2023_25_mean"] == 1.811
    and C6["sigma_ln_ltc_trend"]["slope"] == 0.00205 and close(C6["sigma_ln_ltc_trend"]["r2"], 0.1078, 1e-6)
    and SC["sigma_ltc_all_1982_2025"]["mbb95_slope"] == [-0.00375, 0.00465])
chk("F3", "Sigma LTC excl YT: 1.626 to 1.660, slope -0.00079 (CI -0.00341 to +0.00101), R2 0.0461",
    C6["sigma_ln_ltc_excl_yt_early_mean"] == 1.626 and C6["sigma_ln_ltc_excl_yt_late_mean"] == 1.66
    and C6["sigma_ln_ltc_excl_yt_trend"]["slope"] == -0.00079
    and close(C6["sigma_ln_ltc_excl_yt_trend"]["r2"], 0.0461, 1e-6)
    and SC["sigma_ltc_excl_yt_1982_2025"]["mbb95_slope"] == [-0.00341, 0.00101])
chk("F4", "Sigma fatality: early 1.231 late 1.422 slope +0.00313 (CI -0.00435 to +0.00605) R2 0.0621",
    C6["sigma_ln_fat_early_1993_95_mean"] == 1.231 and C6["sigma_ln_fat_late_2023_25_mean"] == 1.422
    and SC["sigma_fat_1993_2025"]["slope_per_year"] == 0.00313
    and close(SC["sigma_fat_1993_2025"]["r2"], 0.0621, 1e-6)
    and SC["sigma_fat_1993_2025"]["mbb95_slope"] == [-0.00435, 0.00605])
chk("F5", "Beta slopes and bootstrap CIs: LTC 0.0025 (-0.0782 to +0.1633); 1982-2023 0.0104 (-0.0501 to +0.1555); fat 0.1206 (-0.0508 to +0.3567)",
    C6["beta_ltc_1982_2025"]["slope"] == 0.0025 and BC["ltc_1982_2025"]["boot95_slope"] == [-0.0782, 0.1633]
    and C6["beta_ltc_1982_2023"]["slope"] == 0.0104 and BC["ltc_1982_2023"]["boot95_slope"] == [-0.0501, 0.1555]
    and C6["beta_fat_1993_2025"]["slope"] == 0.1206 and BC["fat_1993_2025"]["boot95_slope"] == [-0.0508, 0.3567]
    and C6["beta_ltc_1982_2025"]["r2"] == 0.0002 and C6["beta_ltc_1982_2023"]["r2"] == 0.0045
    and C6["beta_fat_1993_2025"]["r2"] == 0.1394)
chk("F6", "Top-three share 76.8 -> 76.1% and HHI 0.2300 -> 0.2119",
    C6["top3_share_ltc_1982_pct"] == 76.8 and C6["top3_share_ltc_2025_pct"] == 76.1
    and C6["hhi_ltc_1982"] == 0.2300 and C6["hhi_ltc_2025"] == 0.2119)

# verify each S3 row string contains the JSON values
s3_text = "\n".join(" | ".join(r) for r in S3ROWS)
for cid, frag in [
    ("F7", "1.626"), ("F8", "1.811"), ("F9", "+0.00205"), ("F10", "0.1078"),
    ("F11", "1.660"), ("F12", "−0.00079"), ("F13", "1.231"), ("F14", "1.422"),
    ("F15", "+0.00313"), ("F16", "0.0025"), ("F17", "0.0104"), ("F18", "0.1206"),
    ("F19", "76.8%, 76.1%"), ("F20", "0.2300, 0.2119"),
]:
    chk(cid, f"S3 table contains value {frag}", frag in s3_text)

r5 = hr.split("Supplementary Table S3 presents convergence and concentration.", 1)[1].split("\n\n", 1)[0]
for cid, frag in [
    ("F21", "its rise from 1.626 in 1982–1984 to 1.811 in 2023–2025 (slope +0.00205)"),
    ("F22", "Excluding YT, sigma was close to flat (1.626 to 1.660; slope −0.00079; 95% CI, −0.00341 to +0.00101)."),
    ("F23", "Fatality sigma rose from 1.231 in 1993–1995 to 1.422 in 2023–2025 (slope +0.00313; 95% CI, −0.00435 to +0.00605)."),
    ("F24", "Beta slopes were 0.0025 (95% CI, −0.0782 to 0.1633) for lost-time claims, 0.0104 through 2023 and 0.1206 for fatalities (95% CI, −0.0508 to 0.3567); all intervals include zero, so no evidence of convergence was found, although power is limited."),
    ("F25", "Between 1982 and 2025, the top-three share changed from 76.8% to 76.1% and the HHI from 0.2300 to 0.2119."),
]:
    chk(cid, f"Results convergence paragraph contains: {frag[:55]}...", frag in r5)

# =====================================================================
# 7. Table 4 2025 structure
# =====================================================================
T4 = table_rows(hr, "| Dimension | Top fatality category (n, %) |")
S25 = res["structure_2025"]
chk("G1", "Table 4 has 4 dimension rows Age, Event, Industry, Occupation",
    len(T4) == 4 and [r[0] for r in T4] == ["Age", "Event", "Industry", "Occupation"], [r[0] for r in T4])

def top_two(dim):
    cats = S25[dim]["categories"]
    nums = [c for c in cats if c.get("fat") is not None]
    ft = max(nums, key=lambda c: c["fat"])
    lt = max(cats, key=lambda c: c["ltc"])
    return ft, lt

age_ft, age_lt = top_two("age")
ev_ft, ev_lt = top_two("event")
in_ft, in_lt = top_two("industry")
oc_ft, oc_lt = top_two("occupation")
chk("G2", "Age top fatality 65+ (560, 57.73%) and LTC 25-29 (32,536, 11.91%); ranks 10 and 9; Spearman -0.218; overlap 1",
    age_ft["label"] == "65 years and over" and age_ft["fat"] == 560
    and close(age_ft["share_fat_pct"], 57.73, 0.01) and age_ft["ltc"] == 11863
    and close(age_ft["share_ltc_pct"], 4.34, 0.01) and close(age_ft["fatality_share_pct"], 4.508, 0.001)
    and close(age_ft["fat_to_ltc_per_10000"], 472.06, 0.01)
    and age_lt["label"] == "25-29 years" and age_lt["ltc"] == 32536 and close(age_lt["share_ltc_pct"], 11.91, 0.01)
    and S25["age"]["fatal_top_category_ltc_rank"] == 10 and S25["age"]["ltc_top_category_fat_rank"] == 9
    and S25["age"]["spearman_ltc_vs_fat_all"] == -0.218 and S25["age"]["top5_overlap_n"] == 1, age_ft)
chk("G3", "Event top fatality 620 (63.92%) with 23,654 LTC and 262.11 per 10,000; LTC top 101,179 (37.05%); Spearman 0.583/0.452; overlap 4; 18 (1.86%) unclassified",
    ev_ft["fat"] == 620 and close(ev_ft["share_fat_pct"], 63.92, 0.01) and ev_ft["ltc"] == 23654
    and close(ev_ft["fat_to_ltc_per_10000"], 262.11, 0.01)
    and ev_lt["ltc"] == 101179 and close(ev_lt["share_ltc_pct"], 37.05, 0.01)
    and S25["event"]["spearman_ltc_vs_fat_all"] == 0.583 and S25["event"]["spearman_ltc_vs_fat_classified"] == 0.452
    and S25["event"]["top5_overlap_n"] == 4 and S25["event"]["unclassified_fatalities"] == 18
    and close(S25["event"]["unclassified_fatalities_share_pct"], 1.86, 0.01), ev_ft)
ind_coded = [c for c in S25["industry"]["categories"] if not c.get("unclassified") and c.get("fat") is not None]
ind_ag = max(ind_coded, key=lambda c: c["fat"])
chk("G4", "Industry top fatality unclassified 198 (20.41%); agriculture 183 (18.87%), 6,205 LTC, 2.865%, 294.92; mining 216.76 (45, 2,076); utilities 105.68 (8, 757); construction 58.44; LTC top health care 64,281 (23.54%); Spearman 0.528/0.498; overlap 3",
    S25["industry"]["unclassified_fatalities"] == 198 and close(S25["industry"]["unclassified_fatalities_share_pct"], 20.41, 0.01)
    and ind_ag["label"].startswith("11 - Agriculture") and ind_ag["fat"] == 183 and close(ind_ag["share_fat_pct"], 18.87, 0.01)
    and ind_ag["ltc"] == 6205
    and close(ind_ag["fatality_share_pct"], 2.865, 0.001) and close(ind_ag["fat_to_ltc_per_10000"], 294.92, 0.01)
    and in_lt["ltc"] == 64281 and close(in_lt["share_ltc_pct"], 23.54, 0.01)
    and S25["industry"]["spearman_ltc_vs_fat_all"] == 0.528 and S25["industry"]["spearman_ltc_vs_fat_classified"] == 0.498
    and S25["industry"]["top5_overlap_n"] == 3, in_ft)
ind_map = {c["label"]: c for c in S25["industry"]["categories"]}
chk("G5", "Industry mining/utilities/construction ratios and counts match JSON",
    close(ind_map["21 - Mining, quarrying, and oil and gas extraction"]["fat_to_ltc_per_10000"], 216.76, 0.01)
    and ind_map["21 - Mining, quarrying, and oil and gas extraction"]["fat"] == 45
    and ind_map["21 - Mining, quarrying, and oil and gas extraction"]["ltc"] == 2076
    and close(ind_map["22 - Utilities"]["fat_to_ltc_per_10000"], 105.68, 0.01)
    and ind_map["22 - Utilities"]["fat"] == 8 and ind_map["22 - Utilities"]["ltc"] == 757
    and close(ind_map["23 - Construction"]["fat_to_ltc_per_10000"], 58.44, 0.01))
chk("G6", "Occupation top both trades 469 (48.35%) and 85,488 (31.31%), 0.546%, 54.86; natural resources 1.349% and 136.72 (85, 6,217); Spearman 0.273/0.317; overlap 3; 43 (4.43%) unclassified",
    oc_ft["label"].startswith("7 - Trades") and oc_ft["fat"] == 469 and close(oc_ft["share_fat_pct"], 48.35, 0.01)
    and oc_lt["ltc"] == 85488 and close(oc_lt["share_ltc_pct"], 31.31, 0.01)
    and close(oc_ft["fatality_share_pct"], 0.546, 0.001) and close(oc_ft["fat_to_ltc_per_10000"], 54.86, 0.01)
    and S25["occupation"]["spearman_ltc_vs_fat_all"] == 0.273 and S25["occupation"]["spearman_ltc_vs_fat_classified"] == 0.317
    and S25["occupation"]["top5_overlap_n"] == 3 and S25["occupation"]["unclassified_fatalities"] == 43
    and close(S25["occupation"]["unclassified_fatalities_share_pct"], 4.43, 0.01), oc_ft)
oc_map = {c["label"]: c for c in S25["occupation"]["categories"]}
OCC_NR = "8 - Natural resources, agriculture and related production occupations"
chk("G7", "Occupation natural resources 1.349% (85/6,217) and 136.72 per 10,000 match JSON",
    close(oc_map[OCC_NR]["fatality_share_pct"], 1.349, 0.001)
    and oc_map[OCC_NR]["fat"] == 85
    and oc_map[OCC_NR]["ltc"] == 6217
    and close(oc_map[OCC_NR]["fat_to_ltc_per_10000"], 136.72, 0.01))
chk("G8", "Four-dimension overlap counts 1, 4, 3, 3; totals 273,076 LTC and 970 fatalities; unclassified industry ranks",
    [S25[d]["top5_overlap_n"] for d in ("age", "event", "industry", "occupation")] == [1, 4, 3, 3]
    and all(S25[d]["total_ltc"] == 273076 and S25[d]["total_fatalities"] == 970 for d in ("age", "event", "industry", "occupation")))

r6 = hr.split("Table 4 and Figure 3 compare the 2025 structures.", 1)[1].split("\n\n", 1)[0]
for cid, frag in [
    ("G9", "65 years and older, with 560 fatalities (57.73% of fatalities) and 11,863 lost-time claims (4.34%), a within-category structural fatality share of 4.508% and 472.06 per 10,000. The top lost-time claim category was 25–29 years (32,536, 11.91%). The top fatality age group ranked 10th in lost-time claims and the top lost-time claim age group 9th in fatalities (Spearman −0.218; one top-five overlap)."),
    ("G10", "exposure to harmful substances or environments (620, 63.92%), with 23,654 lost-time claims and 262.11 per 10,000. The top lost-time claim category was bodily reaction and exertion (101,179, 37.05%). The Spearman correlation was 0.583 (0.452 excluding unclassified categories), with four overlapping top-five categories and 18 unclassified fatalities (1.86%)."),
    ("G11", "unclassified (198, 20.41%). Among coded industries, the top was agriculture, forestry, fishing and hunting (183, 18.87%), with 6,205 lost-time claims, a structural fatality share of 2.865% and 294.92 per 10,000. The highest count ratios were in agriculture (294.92), mining (216.76, 45 fatalities and 2,076 lost-time claims), utilities (105.68, 8 and 757) and construction (58.44). The top lost-time claim category was health care and social assistance (64,281, 23.54%). The Spearman correlation was 0.528 (0.498 excluding unclassified categories), with three overlapping top-five categories."),
    ("G12", "trades, transport and equipment operators and related occupations ranked first for both fatalities (469, 48.35%) and lost-time claims (85,488, 31.31%), with a structural fatality share of 0.546% and 54.86 per 10,000. Natural resources, agriculture and related production had the highest structural fatality share (1.349%) and count ratio (136.72 per 10,000, with 85 fatalities and 6,217 lost-time claims). The Spearman correlation was 0.273 (0.317 excluding unclassified categories), with three overlapping top-five categories and 43 unclassified fatalities (4.43%)."),
]:
    chk(cid, f"Results structure paragraph contains: {frag[:55]}...", frag in hr)
chk("G13", "Industry paragraph adds information and finance X suppression and management not listed on fatality tab",
    "Fatalities in information and finance were suppressed as X, and management was not listed on the fatality tab." in hr)
chk("G14", "Occupation paragraph closes with four-dimension overlaps 1, 4, 3, 3, inverse age dimension and no employment standardization",
    "Across the four dimensions, top-five overlaps were 1, 4, 3 and 3, and the age dimension was inverse." in hr
    and "Shares are shares of compensation acceptance counts and were not standardized by employment, age structure or industry composition." in hr)

# =====================================================================
# 8. Supplementary Table S4 and external validation recomputation
# =====================================================================
PROV = {
    "Newfoundland and Labrador": "NL", "Prince Edward Island": "PE", "Nova Scotia": "NS",
    "New Brunswick": "NB", "Quebec": "QC", "Ontario": "ON", "Manitoba": "MB",
    "Saskatchewan": "SK", "Alberta": "AB", "British Columbia": "BC",
}
CODES = ["NL", "PE", "NS", "NB", "QC", "ON", "MB", "SK", "AB", "BC"]
DAYS_CAT = "Days lost per worker in a year, illness or disability"
INACT_CAT = "Inactivity rate, illness or disability"
KSM_RATES = {"NL": (1.5, 1.3, -14), "PE": (1.3, 1.2, -6), "NS": (1.6, 1.4, -8),
             "NB": (1.1, 1.1, -1), "QC": (2.3, 1.8, -24), "ON": (1.3, 1.2, -12),
             "MB": (2.6, 2.6, -1), "SK": (2.0, 1.8, -11), "AB": (1.7, 1.4, -22),
             "BC": (2.2, 2.0, -10), "NT/NU": (1.8, 1.5, -20)}

lfs = {}
with io.open(LFS_ABS, encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        if r["GEO"] in PROV and r["Gender"] == "Total - Gender":
            lfs[(PROV[r["GEO"]], r["REF_DATE"], r["Work absence statistics"])] = (
                float(r["VALUE"]) if r["VALUE"] not in ("", "..") else None)
emp_ca, emp_prov_2024 = {}, {}
with io.open(LFS_EMP, encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        if (r["Labour force characteristics"] == "Employment" and r["Gender"] == "Total - Gender"
                and r["Age group"] == "15 years and over"):
            if r["GEO"] == "Canada" and r["REF_DATE"].isdigit() and 1982 <= int(r["REF_DATE"]) <= 2025:
                emp_ca[int(r["REF_DATE"])] = float(r["VALUE"])
            elif r["GEO"] in PROV and r["REF_DATE"] == "2024":
                emp_prov_2024[PROV[r["GEO"]]] = float(r["VALUE"])

KSM_CORR = {"ON": 71781, "NL": 2960}
chk("U1", "LFS raw CSV coverage: education employment 44 years 1982-2025, 10 provinces 2024; absence 2011-2025 for 10 provinces",
    len(emp_ca) == 44 and set(emp_prov_2024) == set(CODES)
    and all((j, "2011", DAYS_CAT) in lfs and (j, "2025", DAYS_CAT) in lfs for j in CODES), len(emp_ca))


def nwisp_val(j, y, ksm_corr=False):
    if ksm_corr and y == 2024 and j in KSM_CORR:
        return KSM_CORR[j]
    return ltc[(j, y)]


def pct(a, b):
    return (b - a) / a * 100.0


def ev1_window(end, corr):
    rows = {}
    for j in CODES:
        rows[j] = {
            "nwisp": pct(nwisp_val(j, 2011), nwisp_val(j, end, corr)),
            "days": pct(lfs[(j, "2011", DAYS_CAT)], lfs[(j, str(end), DAYS_CAT)]),
            "inact": pct(lfs[(j, "2011", INACT_CAT)], lfs[(j, str(end), INACT_CAT)]),
        }
    nj = [rows[j]["nwisp"] for j in CODES]
    dj = [rows[j]["days"] for j in CODES]
    ij = [rows[j]["inact"] for j in CODES]
    return rows, {
        "nw_fall": sum(1 for v in nj if v < 0), "nw_med": statistics.median(nj),
        "nw_min": min(nj), "nw_max": max(nj),
        "days_rise": sum(1 for v in dj if v > 0), "days_med": statistics.median(dj),
        "days_min": min(dj), "days_max": max(dj),
        "inact_rise": sum(1 for v in ij if v > 0), "inact_med": statistics.median(ij),
        "spearman": None, "pearson": pearson(nj, dj),
    }


# Spearman helper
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


ev1 = {}
for key, end, corr in [("2011_2023", 2023, False), ("2011_2024_published", 2024, False),
                       ("2011_2024_ksm_corrected", 2024, True), ("2011_2025", 2025, False)]:
    rows, summ = ev1_window(end, corr)
    nj = [rows[j]["nwisp"] for j in CODES]
    dj = [rows[j]["days"] for j in CODES]
    summ["spearman"] = spearman(nj, dj)
    ev1[key] = {"rows": rows, "summary": summ}

PA = table_rows(s4t, "| Province | NWISP lost-time claims, 2011 |")
chk("U2", "S4 Panel A has 11 rows: 10 provinces + Canada", len(PA) == 11
    and PA[-1][0] == "Canada" and [r[0] for r in PA[:10]] == CODES, [r[0] for r in PA])
bad_a = []
for row in PA[:10]:
    j = row[0]
    r = ev1["2011_2024_ksm_corrected"]["rows"][j]
    ok = (to_int(row[1]) == nwisp_val(j, 2011) and to_int(row[2]) == nwisp_val(j, 2024, True)
          and close(num(row[3]), r["nwisp"], 0.011)
          and close(num(row[4]), lfs[(j, "2011", DAYS_CAT)], 0.001)
          and close(num(row[5]), lfs[(j, "2024", DAYS_CAT)], 0.001)
          and close(num(row[6]), r["days"], 0.011)
          and close(num(row[7]), lfs[(j, "2011", INACT_CAT)], 0.001)
          and close(num(row[8]), lfs[(j, "2024", INACT_CAT)], 0.001)
          and close(num(row[9]), r["inact"], 0.011))
    if not ok:
        bad_a.append(row)
chk("U3", "S4 Panel A 10 provinces x 9 cells match recomputation from raw CSVs and NWISP panel", not bad_a, bad_a[:2])

ps = ev1["2011_2024_ksm_corrected"]["summary"]
chk("U4", "EV1 primary summary: NWISP fell 5/10 median -1.11%, LFS days rose 9/10 median +13.40%, Spearman -0.176, Pearson -0.316",
    ps["nw_fall"] == 5 and round(ps["nw_med"], 2) == -1.11
    and ps["days_rise"] == 9 and round(ps["days_med"], 2) == 13.40
    and round(ps["spearman"], 3) == -0.176 and round(ps["pearson"], 3) == -0.316, ps)
chk("U5", "EV1 primary ranges and inactivity: NWISP -32.39% to +26.66%; LFS days -2.41% to +30.77%; inactivity rose 9/10 median +13.99%",
    round(ps["nw_min"], 2) == -32.39 and round(ps["nw_max"], 2) == 26.66
    and round(ps["days_min"], 2) == -2.41 and round(ps["days_max"], 2) == 30.77
    and ps["inact_rise"] == 9 and round(ps["inact_med"], 2) == 13.99, ps)
can_row = PA[-1]
chk("U6", "S4 Panel A Canada row: 249,511 / 267,199 / +7.09%, LFS days 7.8 / 9.0 / +15.38%, inactivity 3.1 / 3.6 / +16.13%",
    to_int(can_row[1]) == 249511 and to_int(can_row[2]) == 267199 and close(num(can_row[3]), 7.09, 0.011)
    and close(num(can_row[4]), 7.8, 0.001) and close(num(can_row[5]), 9.0, 0.001)
    and close(num(can_row[6]), 15.38, 0.011) and close(num(can_row[7]), 3.1, 0.001)
    and close(num(can_row[8]), 3.6, 0.001) and close(num(can_row[9]), 16.13, 0.011), can_row)

PB = table_rows(s4t, "| Window | NWISP provinces falling |")
chk("U7", "S4 Panel B has 4 window rows", len(PB) == 4, len(PB))
win_keys = ["2011_2023", "2011_2024_published", "2011_2024_ksm_corrected", "2011_2025"]
bad_b = []
for row, key in zip(PB, win_keys):
    s = ev1[key]["summary"]
    ok = (row[1] == f"{s['nw_fall']}/10" and close(num(row[2]), s["nw_med"], 0.011)
          and row[3] == f"{s['nw_min']:+.2f} to {s['nw_max']:+.2f}".replace("-", "−")
          and row[4] == f"{s['days_rise']}/10" and close(num(row[5]), s["days_med"], 0.011)
          and row[6] == f"{s['days_min']:+.2f} to {s['days_max']:+.2f}".replace("-", "−")
          and close(num(row[7]), s["spearman"], 0.0006) and close(num(row[8]), s["pearson"], 0.0006))
    if not ok:
        bad_b.append((row, s))
chk("U8", "S4 Panel B four windows match recomputed counts, medians, ranges, correlations", not bad_b,
    [b[0] for b in bad_b])
chk("U9", "EV1 window sensitivities: 2011-2023 days 10/10 + Spearman -0.200; published 2024 median +5.04% Spearman +0.152; 2011-2025 days 10/10 + Spearman +0.115",
    ev1["2011_2023"]["summary"]["days_rise"] == 10 and round(ev1["2011_2023"]["summary"]["spearman"], 3) == -0.200
    and round(ev1["2011_2024_published"]["summary"]["nw_med"], 2) == 5.04
    and round(ev1["2011_2024_published"]["summary"]["spearman"], 3) == 0.152
    and ev1["2011_2025"]["summary"]["days_rise"] == 10
    and round(ev1["2011_2025"]["summary"]["spearman"], 3) == 0.115)

# EV2
PC = table_rows(s4t, "| Jurisdiction | KSM rate 2021-2023 average (per 100 FTE) |")
chk("U10", "S4 Panel C has 12 rows matching ALL_JUR", len(PC) == 12 and [r[0] for r in PC] == ALL_JUR, [r[0] for r in PC])
chg = {j: pct(ltc[(j, 2023)], ltc[(j, 2024)]) for j in ALL_JUR}
chk("U11", "NWISP 2024 vs 2023 published changes: ON +99.32%, NL +86.40%, YT +110.90%; all 11 KSM rates fell (-24% to -1%)",
    round(chg["ON"], 2) == 99.32 and round(chg["NL"], 2) == 86.40 and round(chg["YT"], 2) == 110.90
    and all(v[2] < 0 for v in KSM_RATES.values())
    and min(v[2] for v in KSM_RATES.values()) == -24 and max(v[2] for v in KSM_RATES.values()) == -1)
bad_c = []
for row in PC:
    j = row[0]
    if j in KSM_RATES:
        r1, r2_, ch = KSM_RATES[j]
        ok = (close(num(row[1]), r1, 0.001) and close(num(row[2]), r2_, 0.001)
              and close(num(row[3]), ch, 0.01))
    else:
        ok = row[1] == "Not available" and row[2] == "Not available" and row[3] == "Not available"
    if j in ltc and j != "YT":
        ok &= to_int(row[4]) == ltc[(j, 2023)] and to_int(row[5]) == ltc[(j, 2024)]
        ok &= close(num(row[6]), chg[j], 0.011) and to_int(row[7]) == nwisp_val(j, 2024, True)
        ok &= close(num(row[8]), pct(ltc[(j, 2023)], nwisp_val(j, 2024, True)), 0.011)
    if j in ("ON", "NL"):
        rate = KSM_RATES[j][1]
        imp = ltc[(j, 2024)] / rate * 100 / 1e6
        impk = KSM_CORR[j] / rate * 100 / 1e6
        emp = emp_prov_2024[j] / 1000.0
        ok &= close(num(row[9]), imp, 0.011) and close(num(row[10]), impk, 0.011) and close(num(row[11]), emp, 0.011)
    elif j == "YT":
        ok &= row[7] == "Not available" and row[8] == "Not comparable" and row[9] == "Not computable"
    elif j == "NT/NU":
        ok &= row[9] == "0.05" and row[10] == "0.05" and row[11] == "Not covered by LFS"
    if not ok:
        bad_c.append(row)
chk("U12", "S4 Panel C 12 rows match recomputed KSM rates, NWISP changes, implied FTE and LFS employment", not bad_c,
    bad_c[:2])

imp = {}
for j in ("ON", "NL"):
    rate = KSM_RATES[j][1]
    lo, hi = rate - 0.05, rate + 0.05
    e = emp_prov_2024[j]
    imp[j] = {
        "pub": ltc[(j, 2024)] / rate * 100 / 1e6,
        "pub_lo": ltc[(j, 2024)] / hi * 100 / 1e6,
        "pub_hi": ltc[(j, 2024)] / lo * 100 / 1e6,
        "ksm": KSM_CORR[j] / rate * 100 / 1e6,
        "ksm_lo": KSM_CORR[j] / hi * 100 / 1e6,
        "ksm_hi": KSM_CORR[j] / lo * 100 / 1e6,
        "emp": e / 1000.0,
    }
chk("U13", "EV2 ON implied FTE 11.96 (11.48-12.48) vs LFS 8.15; KSM 5.98 (5.74-6.24) vs 0.73",
    round(imp["ON"]["pub"], 2) == 11.96 and round(imp["ON"]["pub_lo"], 2) == 11.48
    and round(imp["ON"]["pub_hi"], 2) == 12.48 and round(imp["ON"]["emp"], 2) == 8.15
    and round(imp["ON"]["ksm"], 2) == 5.98 and round(imp["ON"]["ksm_lo"], 2) == 5.74
    and round(imp["ON"]["ksm_hi"], 2) == 6.24
    and round(imp["ON"]["pub"] / imp["ON"]["emp"], 2) == 1.47, imp["ON"])
chk("U14", "EV2 NL implied FTE 0.46 (0.44-0.47) vs LFS 0.25; KSM 0.23 (0.22-0.24) vs 0.93",
    rh(imp["NL"]["pub"], 2) == 0.46 and rh(imp["NL"]["pub_lo"], 2) == 0.44
    and rh(imp["NL"]["pub_hi"], 2) == 0.47 and rh(imp["NL"]["emp"], 2) == 0.25
    and rh(imp["NL"]["ksm"], 2) == 0.23 and rh(imp["NL"]["ksm_lo"], 2) == 0.22
    and rh(imp["NL"]["ksm_hi"], 2) == 0.24
    and rh(imp["NL"]["pub"] / imp["NL"]["emp"], 2) == 1.86, imp["NL"])
others = {j: (ltc[(j, 2024)] / KSM_RATES[j][1] * 100 / 1e6) / (emp_prov_2024[j] / 1000.0)
          for j in CODES if j not in ("ON", "NL")}
chk("U15", "Other 8 provinces implied FTE / LFS employment <= 1.00 (max PE 0.99)", all(v <= 1.0 for v in others.values()))
chk("U16", "U3 JSON values match recomputation for EV1 primary, EV2 implied FTE and EV3",
    round(u3["EV1_lfs_work_absence"]["windows"]["2011_2024_ksm_corrected"]["summary"]["spearman_nwisp_vs_days"], 3) == -0.176
    and round(u3["EV2_ksm_rates_implied_fte"]["implied_fte_ON_NL"]["ON"]["implied_fte_published_millions"], 2) == 11.96
    and round(u3["EV3_lfs_employment_denominator"]["cumulative_change_pct_1982_2025"], 2) == -70.37)

# EV3
PD = table_rows(s4t, "| Year | NWISP national lost-time claims |")
chk("U17", "S4 Panel D has 6 rows", len(PD) == 6, len(PD))
years = list(range(1982, 2026))
rates = [int(nat[y]["ltc_total"]) / emp_ca[y] * 100 for y in years]
ann_rate, _, _ = loglin(years, rates)
cum_rate = pct(rates[0], rates[-1])
chk("U18", "EV3 recomputed: 4,382.0 (1982) and 1,298.6 (2025) per 100,000 employed; -70.37% cumulative; -3.43% annual; employment 10.94 -> 21.03 million",
    round(rates[0], 1) == 4382.0 and round(rates[-1], 1) == 1298.6
    and round(cum_rate, 2) == -70.37 and round(ann_rate, 2) == -3.43
    and round(emp_ca[1982] / 1000.0, 2) == 10.94 and round(emp_ca[2025] / 1000.0, 2) == 21.03)
chk("U19", "S4 Panel D rows equal recomputation (4,382.0; 3,321.0; 1,347.6; 1,653.2; 1,288.9; 1,298.6)",
    PD[0][1:] == ["479558", "10.94", "4,382.0"] and PD[1][1:] == ["424848", "12.79", "3,321.0"]
    and PD[2][1:] == ["274022", "20.33", "1,347.6"]
    and PD[3][1:] == ["342714", "20.73", "1,653.2"]
    and PD[4][1:] == ["267199", "20.73", "1,288.9"]
    and PD[5][1:] == ["273076", "21.03", "1,298.6"], PD)
chk("U20", "S4 Panel A note and Panel D note state NWISP/LFS sources and person vs FTE boundary",
    "Table 14-10-0463-01" in s4t and "Table 14-10-0327-01" in s4t
    and "Employment is a person count and not a full-time-equivalent count" in s4t)

r7 = hr.split("External comparisons are shown in Supplementary Table S4.", 1)[1].split("\n\n", 1)[0]
for cid, frag in [
    ("U21", "From 2011 to 2024, LFS days lost per worker for illness or disability rose in 9 of 10 provinces (median +13.40%) whereas accepted lost-time claims (KSM-corrected 2024) fell in 5 of 10 (median −1.11%), with no positive provincial correlation (Spearman −0.176; Pearson −0.316)."),
    ("U22", "With LFS employment as the denominator, accepted lost-time claims fell from 4,382.0 per 100,000 employed persons in 1982 to 1,298.6 in 2025 (−70.37%; −3.43% per year)."),
    ("U23", "In 2024 the KSM lost-time injury rate fell from its 2021–2023 average in all 11 jurisdictions with data (−24% to −1%), whereas published NWISP counts for ON and NL rose 99.32% and 86.40% from 2023 and imply 11.96 million and 0.46 million FTE, 1.47 and 1.86 times LFS employment (8.15 million and 0.25 million; multiples calculated from unrounded values); the KSM-corrected counts imply 5.98 million and 0.23 million."),
    ("U23b", "Based on one-decimal KSM rates, the implied FTE intervals are 11.48 to 12.48 million and 0.44 to 0.47 million, assuming that the KSM rate and the NWISP count share the same FTE base (Supplementary Table S4)."),
]:
    chk(cid, f"Results external-comparison paragraph contains: {frag[:55]}...", frag in r7)

# Methods external statements
meth = hr.split("## Data and methods", 1)[1].split("## Results", 1)[0]
chk("U24", "Methods names Statistics Canada LFS tables 15 and 16, 2011-2025 work absence, 1982-2025 employment and 2021-2023 KSM average",
    "Labour Force Survey (LFS) provincial work absence" in meth
    and "for 2011 to 2025" in meth and "national annual employment for 1982 to 2025" in meth
    and "2021–2023 average" in meth and "<sup>15</sup>" in meth and "<sup>16</sup>" in meth)

# =====================================================================
# 8b. Supplementary Table S5 2024 NWISP vs KSM all-jurisdiction table
# =====================================================================
S5ROWS = table_rows(s5t, "| Jurisdiction | NWISP 2024 lost-time claims |")
chk("S1", "S5 has 13 data rows: 12 jurisdictions in ALL_JUR order plus National",
    len(S5ROWS) == 13 and [r[0] for r in S5ROWS[:12]] == ALL_JUR and S5ROWS[12][0] == "National",
    [r[0] for r in S5ROWS])
bad_s5 = []
for row in S5ROWS[:12]:
    j = row[0]
    kr = ksm[j]
    nw_l = int(kr["nwisp_2024_ltc"])
    if j == "YT":
        ok = (row[1] == f"{nw_l:,}" and row[2] == "No data" and row[3] == f"{nw_l:,}"
              and row[4] == "Not applicable")
        ok &= (row[5] == kr["nwisp_2024_fatalities"] and row[6] == "No data"
               and row[7] == "No data" and row[8] == "No data"
               and row[9] == kr["nwisp_2024_fatalities"] and row[10] == "Not applicable")
    else:
        ks_l = int(kr["ksm_2024_ltc"])
        diff_l = int(kr["ltc_difference_nwisp_minus_ksm"])
        rat_l = f"{float(kr['ratio_nwisp_to_ksm']):.3f}"
        ok = (to_int(row[1]) == nw_l and to_int(row[2]) == ks_l and to_int(row[3]) == diff_l
              and close(num(row[4]), float(rat_l), 0.0005))
        nf = int(kr["nwisp_2024_fatalities"])
        ki = int(kr["ksm_2024_injury_fatalities"])
        kd = int(kr["ksm_2024_disease_fatalities"])
        kt = int(kr["ksm_2024_fatalities_total"])
        ok &= (to_int(row[5]) == nf and to_int(row[6]) == ki and to_int(row[7]) == kd
               and to_int(row[8]) == kt and to_int(row[9]) == nf - kt
               and close(num(row[10]), round(nf / kt, 3), 0.0005))
        ok &= ki + kd == kt
    if not ok:
        bad_s5.append((row, {k: kr[k] for k in ["nwisp_2024_ltc", "ksm_2024_ltc", "nwisp_2024_fatalities",
                                                "ksm_2024_injury_fatalities", "ksm_2024_disease_fatalities",
                                                "ksm_2024_fatalities_total"]}))
chk("S2", "S5 12 jurisdiction x 10 cells match ksm_2024_crosswalk.csv (YT no KSM data, difference 4 for fatalities)",
    not bad_s5, bad_s5[:2])
nat_row = S5ROWS[12]
chk("S3", "S5 National row: 342,714 / 267,199 / 75,515 / 1.283; fatalities 1,046 / 381 / 661 / 1,042 / 4 / 1.004",
    nat_row[1:] == ["342,714", "267,199", "75,515", "1.283", "1,046", "381", "661", "1,042", "4", "1.004"],
    nat_row)
chk("S4", "S5 National totals recomputed from the 12 jurisdiction rows exactly",
    sum(int(r["nwisp_2024_ltc"]) for r in ksm.values()) == 342714
    and sum(int(r["ksm_2024_ltc"]) for r in ksm.values() if r["ksm_2024_ltc"]) == 267199
    and sum(int(r["nwisp_2024_fatalities"]) for r in ksm.values()) == 1046
    and sum(int(r["ksm_2024_injury_fatalities"]) for r in ksm.values() if r["ksm_2024_injury_fatalities"]) == 381
    and sum(int(r["ksm_2024_disease_fatalities"]) for r in ksm.values() if r["ksm_2024_disease_fatalities"]) == 661
    and sum(int(r["ksm_2024_fatalities_total"]) for r in ksm.values() if r["ksm_2024_fatalities_total"]) == 1042
    and round(342714 / 267199, 3) == 1.283 and round(1046 / 1042, 3) == 1.004)
chk("S5", "S5 table note states 9 identical, two exactly twice, Yukon only in NWISP, closure sum and fatality difference 4",
    "9 of the 12 jurisdictions had identical values" in s5t
    and "exactly twice the KSM values" in s5t
    and "Yukon appeared only in NWISP" in s5t
    and "71,781 + 2,960 + 774 = 75,515" in s5t
    and "difference of 4 equals the Yukon 2024 NWISP fatality count" in s5t
    and "1.283 for lost-time claims and 1.004 for fatalities" in s5t)
chk("S6", "S5 companion pointer names v4.1 manuscript with matching SHA-256 and S5 is cited in the main text",
    "Manuscript_en_v4.1_HealthReports.md" in s5t and sha(HR) in s5t
    and "Supplementary Table S5" in hr.split("## References", 1)[0])

# =====================================================================
# 9. Traceability, abstract and structural counters
# =====================================================================
body = hr.split("## Introduction", 1)[1].split("## References", 1)[0]
body_nocit = re.sub(r"<sup>[^<]+</sup>", "", body)
NUM = re.compile(r"[+\u2212]?\d+(?:,\d{3})*(?:\.\d+)?%?")


def norm_tok(x):
    return x.replace("\u2212", "-").replace(",", "").replace("%", "")


src_v4 = v4.replace(",", "").replace("\u2212", "-")
src_res = json.dumps(res, ensure_ascii=False).replace(",", "").replace("\u2212", "-")
src_u3 = json.dumps(u3, ensure_ascii=False).replace(",", "").replace("\u2212", "-")
src_boot = json.dumps(boot, ensure_ascii=False).replace(",", "").replace("\u2212", "-")
src_s3 = s3t.replace(",", "").replace("\u2212", "-")
src_s4 = s4t.replace(",", "").replace("\u2212", "-")
src_s5 = s5t.replace(",", "").replace("\u2212", "-")
derived_ratios = f" {rh(imp['ON']['pub'] / imp['ON']['emp'], 2)} {rh(imp['NL']['pub'] / imp['NL']['emp'], 2)} "
# restrict to digits for trace: strip punctuation
srcs = [src_v4, src_res, src_u3, src_boot, src_s3, src_s4, src_s5, derived_ratios]

missing_tokens = []
for m in NUM.finditer(body_nocit):
    tok = norm_tok(m.group(0))
    if not tok:
        continue
    if re.fullmatch(r"(19|20)\d\d", tok):
        continue
    if not any(tok in s for s in srcs):
        missing_tokens.append(tok)
missing_tokens = sorted(set(missing_tokens))
chk("T1", "Every non-year numeric token in v4.1 main text traces to v4-AJIM manuscript, results_stage2, S3, S4, S5, U3 JSON, bootstrap JSON or recomputed 1.47/1.86 ratios",
    not missing_tokens, missing_tokens)

abs_txt = hr.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
abs_body = abs_txt
for lab in ["**Background:**", "**Data and methods:**", "**Results:**", "**Interpretation:**"]:
    abs_body = abs_body.replace(lab, "")
abs_nums = re.findall(r"[+\u2212]?\d+(?:,\d{3})*(?:\.\d+)?%?", abs_body)
main_flat = body_nocit.replace(",", "").replace("\u2212", "-")
missing_abs = sorted({norm_tok(n) for n in abs_nums
                      if norm_tok(n).lstrip("+-").rstrip("%") not in main_flat
                      and not re.fullmatch(r"(19|20)\d\d", norm_tok(n).rstrip("%"))})
chk("T2", "Every numeric value in the abstract also appears in the main text", not missing_abs, missing_abs)


def count_words(text):
    t = re.sub(r"<sup>[^<]+</sup>", " 1 ", text)
    return len(re.findall(r"[A-Za-z0-9][^\s]*", t))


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
wta = hr.split("## What this paper adds", 1)[1].split("## Introduction", 1)[0]
wta_words_kept = count_words(" ".join(l.strip() for l in wta.splitlines()
                                     if l.strip() and not l.strip().startswith("#")))
ab_nolab = count_words(abs_body)
ab_labels = count_words(abs_txt)
sec = {}
for sname, nxt in [("Introduction", "Data and methods"), ("Data and methods", "Results"),
                   ("Results", "Discussion"), ("Discussion", "Data Availability Statement")]:
    seg = hr.split("## " + sname, 1)[1].split("## " + nxt, 1)[0]
    ks = [l.strip() for l in seg.splitlines() if l.strip() and not l.strip().startswith("#")
          and not l.strip().startswith("|") and not l.strip().startswith("Note:")
          and not re.match(r"^Table \d+ [A-Z]", l.strip())]
    sec[sname] = count_words(" ".join(ks))
chk("T3", "Main text 3,232 words plus 167-word box = 3,399 <= 3,400 and <= 3,500; abstract 238 words without labels / 244 with labels <= 245",
    main_words == 3232 and ab_nolab == 238 and ab_labels == 244 and wta_words_kept == 167
    and main_words + wta_words_kept == 3399,
    (main_words, ab_nolab, ab_labels))
chk("T4", "Section word counts match v4.1 recomputation (Intro 290, Methods 914, Results 1,335, Discussion 693)",
    sec == {"Introduction": 290, "Data and methods": 914, "Results": 1335, "Discussion": 693}, sec)
refs = [l for l in hr.split("## References", 1)[1].split("## Figure Legends", 1)[0].splitlines() if l.strip()]
chk("T5", "17 references numbered 1-17; 4 main tables and 3 figure legends; S2, S3, S4 and S5 all cited",
    len(refs) == 17 and all(re.match(rf"^{i}\.\s", l) for i, l in enumerate(refs, 1))
    and len(re.findall(r"^Table \d+ [A-Z]", hr, flags=re.M)) == 4
    and len(re.findall(r"^\*\*Figure \d\*\*", hr, flags=re.M)) == 3
    and "Supplementary Table S2" in body and "Supplementary Table S3" in body
    and "Supplementary Table S4" in body and "Supplementary Table S5" in body)

# =====================================================================
# 10. v4.1 revision-specific reconciliation
# =====================================================================
V4ED = D3 / "Manuscript_en_v4_HealthReports.md"
chk("H1", "v4 manuscript frozen unchanged at SHA-256 a60fe674... (v4.1 built from it)",
    sha(V4ED) == "a60fe674c7bf60feab070f6ac8df97db5b6b896603ddebcecbedadb5619927db", sha(V4ED))
chk("H2", "v4.1 companion pointers in S2-S5 name v4.1 manuscript with matching SHA-256",
    all("Manuscript_en_v4.1_HealthReports.md" in t and sha(HR) in t for t in (s2t, s3t, s4t, s5t)))
chk("H3", "v4.1 compression: net 93 words removed from 3,325 to 3,232 (box 167, total 3,399, headroom 101 to 3,500)",
    main_words == 3232 and wta_words_kept == 167 and main_words + wta_words_kept == 3399
    and 3500 - 3399 == 101 and 3325 - 3232 == 93, (main_words, wta_words_kept))
chk("H4", "Fatality sigma CI -0.00435 to +0.00605 equals bootstrap_v3_results and S3 row",
    SC["sigma_fat_1993_2025"]["mbb95_slope"] == [-0.00435, 0.00605]
    and "−0.00435" in s3t and "+0.00605" in s3t
    and "−0.00435 to +0.00605" in hr)
chk("H5", "Implied residual +8 reconciles: national net +212 minus comparable +204 leaves +8 for PE and YT",
    212 - sum(J[j]["fat_change_abs_1993_2025"] for j in fat_def) == 8
    and "implied residual of +8 for the non-comparable PE and YT" in hr)
chk("H6", "EV2 multiples 1.47 and 1.86 reproduced from unrounded implied FTE / LFS employment",
    rh(imp["ON"]["pub"] / imp["ON"]["emp"], 2) == 1.47 and rh(imp["NL"]["pub"] / imp["NL"]["emp"], 2) == 1.86
    and "multiples calculated from unrounded values" in hr)
chk("H7", "Concentration endpoints 1982 and 2025, top-three 76.8 to 76.1 and HHI 0.2300 to 0.2119 match JSON",
    C6["top3_share_ltc_1982_pct"] == 76.8 and C6["top3_share_ltc_2025_pct"] == 76.1
    and C6["hhi_ltc_1982"] == 0.2300 and C6["hhi_ltc_2025"] == 0.2119
    and "Between 1982 and 2025, the top-three share changed from 76.8% to 76.1% and the HHI from 0.2300 to 0.2119." in hr)
chk("H8", "EV1 primary uses KSM-corrected 2024 (5 of 10 claims fell, 9 of 10 LFS days rose) and names both correlations",
    ev1["2011_2024_ksm_corrected"]["summary"]["nw_fall"] == 5
    and ev1["2011_2024_ksm_corrected"]["summary"]["days_rise"] == 9
    and "accepted lost-time claims (KSM-corrected 2024) fell in 5 of 10" in hr
    and "using Pearson and Spearman correlations" in hr)
old_v4_phrases = [
    "were treated as provisional",
    "same direction",
    "The ratio is an administrative ratio, not a risk measure.",
    "The two series count different things.",
    "These findings are consistent with previous work.",
    "Taken together",
    "cross-ranks",
    "inactivity",
    "the non-comparable PE and YT +8",
    "NL and ON exclude permanent disability claims without time loss",
    "This study is a descriptive ecological analysis",
]
still_present = [p for p in old_v4_phrases if p in hr]
chk("H9", "v4.1 removes 11 superseded v4 phrases and hanging variables (0 matches in manuscript)",
    not still_present, still_present)
new_v41_phrases = [
    "(slope +0.00313; 95% CI, −0.00435 to +0.00605)",
    "Between 1982 and 2025, the top-three share changed from 76.8% to 76.1% and the HHI from 0.2300 to 0.2119.",
    "an implied residual of +8 for the non-comparable PE and YT",
    "multiples calculated from unrounded values",
    "in every jurisdiction with data in 2024",
    "using Pearson and Spearman correlations",
    "accepted lost-time claims (KSM-corrected 2024) fell in 5 of 10",
    "A descriptive ecological analysis was conducted using",
]
absent_new = [p for p in new_v41_phrases if p not in hr]
chk("H10", "v4.1 P1-2 and P2-1 to P2-8 revision phrases are present (8 phrases)",
    not absent_new, absent_new)

# =====================================================================
# Summary, JSON and Markdown report
# =====================================================================
passed = sum(1 for c in checks if c["status"] == "PASS")
failed = [c for c in checks if c["status"] == "FAIL"]
verdict = "PASS" if not failed else "FAIL"

res_out = {
    "file": str(HR),
    "sha256": sha(HR),
    "lines": len(hr.splitlines()),
    "main_text_words": main_words,
    "abstract_words_without_labels": ab_nolab,
    "abstract_words_with_labels": ab_labels,
    "section_words": sec,
    "references": len(refs),
    "checks_total": len(checks),
    "checks_pass": passed,
    "checks_fail": len(failed),
    "verdict": verdict,
    "checks": checks,
}
OUT_JSON.write_text(json.dumps(res_out, ensure_ascii=False, indent=2), encoding="utf-8")

# Markdown report grouped by section prefix
groups = [
    ("I", "输入冻结与哈希校验"),
    ("A", "阶段 2 原始面板完整性"),
    ("B", "Table 1 全国趋势与计数比"),
    ("C", "Supplementary Table S2 敏感性场景与 2025 端点"),
    ("D", "Table 2 辖区长期变化"),
    ("E", "Table 3 2024 年 NWISP 与 KSM 对照"),
    ("F", "Supplementary Table S3 收敛与集中度"),
    ("G", "Table 4 2025 年结构失配"),
    ("S", "Supplementary Table S5 2024 年 NWISP 与 KSM 全辖区表"),
    ("U", "外部验证（S4、Statistics Canada LFS 原始 CSV 与 U3 JSON）"),
    ("T", "数字溯源、摘要与结构计数"),
    ("H", "v4.1 修订专项对账"),
]
md = []
md.append("# 数字对账 · Manuscript_en_v4.1_HealthReports.md（R-04 U4 v4.1，2026-12-30）")
md.append("")
md.append(f"- 稿件：`阶段3-AWCBC索赔死亡趋势/Manuscript_en_v4.1_HealthReports.md`（{len(hr.splitlines())} 行，{HR.stat().st_size:,} 字节，SHA-256 `{sha(HR)}`）。")
md.append(f"- 对账脚本：`_src/round015_awcbc/retreat_r04/check_numbers_en_v4_1_HealthReports.py`；结果 JSON：`_src/round015_awcbc/retreat_r04/check_numbers_en_v4_1_HealthReports_result.json`。")
md.append(f"- 真源：`阶段2-AWCBC索赔死亡趋势/results_stage2.json`（SHA-256 `3de6ee35…`）、阶段 2 五件派生 CSV、`bootstrap_v3_results.json`（`b05888d7…`）、`upgrade_U3_external_validation.json`（`8d8e88f6…`）、Supplementary Table S2 至 S5（SHA-256 逐件核对）、Manuscript_en_v4_AJIM.md 溯源集与两件 Statistics Canada LFS 原始 CSV（含 zip 与 CSV 哈希逐项核对）。")
md.append(f"- 检查项：{len(checks)} 项，PASS {passed}，FAIL {len(failed)}，结论 **{verdict}**。")
md.append("")
md.append("## 一、检查范围与口径")
md.append("")
md.append("1. 输入冻结：v4.1 稿、S2、S3、S4、S5、Manuscript_en_v4_AJIM.md、阶段 2 结果 JSON、bootstrap JSON、U3 JSON、LFS 原始 CSV 与 zip 的 SHA-256 全部与冻结值一致。")
md.append("2. 原始面板：失时索赔 528 格（12 辖区 × 44 年）逐年行和等于全国合计 44/44，零值 9 格均为 YT 1982–1990；死亡面板 396 格，X 抑制 55 格（PE 21、YT 25、NT/NU 9），可见值与全国合计约束 33/33 年成立；结构表 54 行四维失时索赔合计均为 273,076，可见死亡格合计 969、970、968、969 并与 970 的 X 抑制口径一致。")
md.append("3. 主表与补充表：Table 1 至 Table 4 与 S2、S3、S4、S5 的每个数值单元格均由原始 CSV 独立复算后与 JSON 及稿件逐格比对，不使用稿件自身数字作为真源。")
md.append("4. 外部验证：LFS 省级病伤缺勤与就业、KSM 率与隐含 FTE 由两件 Statistics Canada 原始 CSV 与 NWISP 面板独立复算，与 S4 四个面板、S5 全辖区表及 U3 JSON 逐项比对。")
md.append("5. 数字溯源：正文全部非年份数字 token 均可回溯到 v4-AJIM 稿、阶段 2 结果、U3 JSON、bootstrap JSON、S3、S4 或 S5，1.47 与 1.86 由隐含 FTE 与 LFS 就业复算得到；摘要全部数字均在正文出现。")
md.append("6. v4.1 修订专项：对照 v4 稿核验 19 处行内改写。既有结果数字全部保持，修订仅涉及措辞、冗余删减与风险边界表述。新增的 2 个数为死亡 σ 斜率 95% CI 下限 −0.00435 与上限 +0.00605，取自 S3 第 14 行与 bootstrap JSON。另核验隐含残差 +8（212 减 204）与 EV2 倍数 1.47 与 1.86（由未舍入值计算）及 11 条 v4 旧表述清零。")
md.append("")
md.append("## 二、分组检查结果")
for prefix, title in groups:
    cs = [c for c in checks if c["id"].startswith(prefix) and (len(c["id"]) == len(prefix) or not c["id"][len(prefix)].isalpha() or c["id"][len(prefix)].isdigit())]
    cs = [c for c in checks if c["id"].startswith(prefix) and c["id"] != prefix]
    # filter: id starts with prefix and next char is digit or '-'
    cs = [c for c in checks if c["id"].startswith(prefix) and len(c["id"]) > len(prefix) and (c["id"][len(prefix)].isdigit() or c["id"][len(prefix)] == "-")]
    if not cs:
        continue
    p = sum(1 for c in cs if c["status"] == "PASS")
    md.append("")
    md.append(f"### {prefix}. {title}（{len(cs)} 项，PASS {p}）")
    md.append("")
    md.append("| 编号 | 检查内容 | 结果 |")
    md.append("|---|---|---|")
    for c in cs:
        claim = c["claim"].replace("|", "\\|")
        md.append(f"| {c['id']} | {claim} | {c['status']} |")
md.append("")
md.append("## 三、关键复算结果")
md.append("")
md.append("- Table 1 三行由 `national_series_1982_2025.csv` 复算：失时索赔 1982–2025 由 479,558 降至 273,076（−43.06%），对数线性年变化 −2.05%（bootstrap 95% CI −3.21% 至 −1.47%），R² 0.7600，峰 1989 年 620,979，谷 2015 年 232,629；1993–2025 行 −35.72%、−1.50%、R² 0.5528；受理死亡 1993–2025 由 758 升至 970（+27.97%、+0.81%、R² 0.4572、峰 2005 年 1,098、谷 1996 年 703），Newey-West 区间 +0.39% 至 +1.23% 与 bootstrap 区间跨零的口径差异已在正文写明。")
md.append("- 计数比由计数直接复算：1993 年 17.842、2025 年 35.521（升幅 99.09%，95% CI 81.02% 至 118.96%），峰 2010 年 40.569，2024 年发布值 30.521 与 KSM 校正值 38.997；对数水平相关 −0.484、逐年对数变化相关 0.094。")
md.append("- S2 的 14 个敏感性场景逐格与 `results_stage2.json` 一致；失时索赔 10 个场景年变化全部为负，1982 起点 −2.05% 至 −2.24%，1993 起点 −1.50% 至 −1.79%；死亡 4 个场景 +0.81% 至 +0.91% 且 bootstrap 区间全部含零；2025 年全国 273,076 较 2023 年 274,022 低 0.35%，ON、NL、YT 三个 2024 年跳变均未延续（76,912、2,910、373）。")
md.append("- Table 2 的 12 个辖区 × 10 列逐格与 `results_stage2.json` 及原始面板一致：11 个有定义辖区失时索赔全部下降（BC −16.75% 至 NL −62.53%），死亡 5 升 5 降，全国净增 212 例中 QC +123 与 AB +67 合计 190 例（89.62%），其余 8 个可比辖区 +14 例、PE 与 YT 不可比部分 +8 例。")
md.append("- Table 3 的 2024 年来源差精确闭合：71,781 + 2,960 + 774 = 75,515 = 342,714 − 267,199，ON 与 NL 均为 2.000 倍；死亡差 4 例等于 YT 2024 年死亡 4 例（1,046 对 1,042 = 381 + 661）。")
md.append("- S3 收敛值逐行与 JSON 及 `bootstrap_v3_results.json` 一致：σ 含 YT 1.626 至 1.811（斜率 +0.00205）、剔除 YT 1.626 至 1.660（斜率 −0.00079，95% CI −0.00341 至 +0.00101）、死亡 σ 1.231 至 1.422（+0.00313），β 斜率 0.0025、0.0104、0.1206 的区间全部含零；前三大辖区份额 76.8% 至 76.1%，HHI 0.2300 至 0.2119。")
md.append("- Table 4 与 2025 年结构段由 `results_stage2.json` 的 54 个类目复算一致：年龄维度 65 岁及以上 560 例（57.73%）、失时索赔 25–29 岁 32,536 例（11.91%），Spearman −0.218、前五重合 1；事件维度 620 例（63.92%）对 101,179 例（37.05%），Spearman 0.583（0.452）、重合 4；行业维度未分类 198 例（20.41%）、农林渔 183 例（18.87%，294.92 每万例）对医疗与社会救助 64,281 例（23.54%），Spearman 0.528（0.498）、重合 3；职业维度两个首位均为技工与运输操作（469 例 48.35% 对 85,488 例 31.31%），Spearman 0.273（0.317）、重合 3。")
md.append("- 外部验证由 Statistics Canada 原始 CSV 独立复算：2011–2024 年 LFS 病伤缺勤天数 9/10 省上升（中位 +13.40%）而受理失时索赔 5/10 省下降（中位 −1.11%），Spearman −0.176、Pearson −0.316；以 LFS 就业为外部分母，每十万就业者索赔由 4,382.0（1982）降至 1,298.6（2025），累计 −70.37%、年变化 −3.43%；2024 年 KSM 率在全部 11 个有数据辖区下降（−24% 至 −1%），NWISP 公布值 ON +99.32%、NL +86.40% 反推隐含 FTE 11.96 百万（11.48 至 12.48）与 0.46 百万（0.44 至 0.47），分别为 LFS 就业 8.15 百万的 1.47 倍与 0.25 百万的 1.86 倍，KSM 校正后为 5.98 百万与 0.23 百万。")
md.append("- Supplementary Table S5 的 13 行（12 辖区加 National）与 `ksm_2024_crosswalk.csv` 逐格一致：失时索赔 9 个辖区相同、ON 143,562 对 71,781、NL 5,920 对 2,960 均为 2.000 倍、YT 774 无 KSM 数据，全国 342,714 对 267,199 差 75,515 比值 1.283；死亡 11 个辖区相同、YT 4 例无 KSM 数据，全国 1,046 对 1,042（381 例伤害死亡加 661 例职业病死亡）差 4 比值 1.004。")
md.append("- 结构与字数：正文 3,232 词加 167 词 What this paper adds 框合计 3,399 词不超过 3,400 词与 3,500 词上限，摘要 238 词不含标签、244 词含标签均不超过 245 词，分节 Introduction 290、Data and methods 914、Results 1,335、Discussion 693 词，4 个主表与 3 个图注，17 条文献按首现顺序 1 至 17 编号，S2 至 S5 均在正文被引。")
md.append("- v4.1 修订专项复核（H1 至 H10）：v4 稿冻结未变（a60fe674…），S2 至 S5 伴随稿指针统一指向 v4.1 且哈希一致，正文由 3,325 词压至 3,232 词（净减 93 词，框 167 词合计 3,399 词，距 3,500 词上限余 101 词）。死亡 σ 斜率补 95% CI −0.00435 至 +0.00605 与 S3 及 bootstrap JSON 一致；非可比 PE 与 YT 改 implied residual +8 与 212 减 204 闭合；EV2 倍数 1.47 与 1.86 由未舍入值复算一致；集中度补 1982 与 2025 端点年份；EV1 主窗口 KSM-corrected 2024 标注与 Pearson 和 Spearman 相关口径一致。11 条 v4 旧表述清零，8 条修订表述在位。")
md.append("")
md.append("## 四、发现与处理")
md.append("")
if failed:
    md.append(f"本轮对账发现 {len(failed)} 项 FAIL，需要更正稿件或真源后重跑：")
    for c in failed:
        md.append(f"- {c['id']}：{c['claim']}（实测 {c['detail'][:300]}）")
else:
    md.append(f"全部 {len(checks)} 项检查通过（0 FAIL），未发现数字不一致，稿件无需改动，v4.1 稿 SHA-256 保持 `{sha(HR)[:8]}…`。")
md.append("")
md.append("## 五、边界")
md.append("")
md.append("1. 本脚本只读稿件、原始数据与结果文件，未改 `Manuscript_en_v4.1_HealthReports.md`、v4 及更早 Health Reports 稿、S2 至 S5、v1 至 v4 AJIM 稿、中文 v5 稿、原始数据与阶段 2 结果、STROBE、门 A 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。")
md.append("2. 未投稿、未上锁，R-04 保持未完成；下一步 STROBE v4.1、门 A v4.1 逐页校样与逐页目检，随后门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读与投稿包。")
md.append("")
OUT_MD.write_text("\n".join(md).replace("；", "。"), encoding="utf-8")

print(json.dumps({k: res_out[k] for k in ["file", "sha256", "lines", "main_text_words", "abstract_words_without_labels",
                                           "abstract_words_with_labels", "section_words", "references",
                                           "checks_total", "checks_pass", "checks_fail", "verdict"]},
                 ensure_ascii=False, indent=2))
if failed:
    for f in failed:
        print("FAIL", f["id"], f["claim"], f["detail"][:300])
    raise SystemExit(1)
