# -*- coding: utf-8 -*-
"""round-015 候选 3（AWCBC NWISP）v3 补充分析：区间估计与 2025 端点稳健性。

只读阶段 2 派生面板，输出 阶段3-AWCBC索赔死亡趋势/bootstrap_v3_results.json。
包含：
1) 全国对数线性趋势斜率的移动块 bootstrap（block=4，B=10000，seed=20261226）
   与 Newey-West（lag=3）HAC 95% 区间；
2) 1993 与 2025 年每万例受理失时索赔对应受理死亡的 Poisson 对数区间，
   以及 2025 对 1993 比值变化的区间；
3) sigma 年度趋势斜率的移动块 bootstrap 区间；
4) beta 收敛斜率的辖区重抽样 bootstrap 区间；
5) 2025 端点相对 2024 年断点的独立性核对（2025 对 2023 基线）；
6) 数据筛选流程计数（STROBE 13c 结构化筛选表）。
"""
import csv
import json
import math
import random
import statistics as st
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = ROOT / "阶段2-AWCBC索赔死亡趋势"
S3 = ROOT / "阶段3-AWCBC索赔死亡趋势"
JURS = ["NL", "PE", "NS", "NB", "QC", "ON", "MB", "SK", "AB", "BC", "NT/NU", "YT"]
SEED = 20261226
B = 10000
BLOCK = 4
NW_LAG = 3


def ols(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    if sxx <= 0:
        return None
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx
    a = my - b * mx
    ss_tot = sum((y - my) ** 2 for y in ys)
    ss_res = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
    r2 = 1 - ss_res / ss_tot if ss_tot > 0 else float("nan")
    return b, a, r2, ss_res


def pctile(sorted_vals, p):
    n = len(sorted_vals)
    if n == 1:
        return sorted_vals[0]
    pos = (n - 1) * p
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return sorted_vals[lo]
    frac = pos - lo
    return sorted_vals[lo] * (1 - frac) + sorted_vals[hi] * frac


def mbb_slope_ci(xs, ys, block=BLOCK, reps=B, seed=SEED):
    """成对移动块 bootstrap（非循环，块长固定），返回斜率 2.5/97.5 百分位。"""
    n = len(xs)
    rng = random.Random(seed)
    n_blocks = int(math.ceil(n / block))
    max_start = n - block
    slopes = []
    for _ in range(reps):
        sx, sy = [], []
        for _ in range(n_blocks):
            s = rng.randint(0, max_start)
            for k in range(block):
                sx.append(xs[s + k])
                sy.append(ys[s + k])
        sx, sy = sx[:n], sy[:n]
        out = ols(sx, sy)
        if out is not None:
            slopes.append(out[0])
    slopes.sort()
    return {
        "low": pctile(slopes, 0.025),
        "high": pctile(slopes, 0.975),
        "n_reps": len(slopes),
    }


def newey_west_se(xs, ys, lag=NW_LAG):
    n = len(xs)
    out = ols(xs, ys)
    if out is None:
        return None
    b, a, r2, ss_res = out
    res = [y - (a + b * x) for x, y in zip(xs, ys)]
    mx = sum(xs) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    w = [(x - mx) / sxx for x in xs]
    u = [w[t] * res[t] for t in range(n)]
    var = sum(v * v for v in u)
    for l in range(1, lag + 1):
        weight = 1 - l / (lag + 1)
        s = sum(u[t] * u[t + l] for t in range(n - l))
        var += 2 * weight * s
    return math.sqrt(max(var, 0.0))


def summarize_slope(name, xs, ys):
    b, a, r2, _ = ols(xs, ys)
    mbb = mbb_slope_ci(xs, ys)
    se = newey_west_se(xs, ys)
    annual = (math.exp(b) - 1) * 100
    lo = (math.exp(mbb["low"]) - 1) * 100
    hi = (math.exp(mbb["high"]) - 1) * 100
    nw_lo = (math.exp(b - 1.96 * se) - 1) * 100 if se is not None else None
    nw_hi = (math.exp(b + 1.96 * se) - 1) * 100 if se is not None else None
    return {
        "name": name,
        "n_years": len(xs),
        "log_slope_per_year": round(b, 5),
        "annual_pct": round(annual, 2),
        "r2": round(r2, 4),
        "mbb95_annual_pct": [round(lo, 2), round(hi, 2)],
        "mbb95_log_slope": [round(mbb["low"], 5), round(mbb["high"], 5)],
        "nw_lag": NW_LAG,
        "nw95_annual_pct": [round(nw_lo, 2), round(nw_hi, 2)] if se is not None else None,
        "nw_se_log_slope": round(se, 6) if se is not None else None,
    }


def poisson_ratio_ci(f, ltc, z=1.959963984540054):
    """每万例受理失时索赔死亡比的 Poisson 对数正态区间。"""
    r = f / ltc * 10000
    se = math.sqrt(1.0 / f + 1.0 / ltc)
    lo = r * math.exp(-z * se)
    hi = r * math.exp(z * se)
    return {"point": round(r, 3), "se_log": round(se, 6),
            "low": round(lo, 3), "high": round(hi, 3)}


def main():
    ltc = {j: {} for j in JURS}
    for r in csv.DictReader(open(S2 / "ltc_jurisdiction_year_panel.csv", encoding="utf-8")):
        ltc[r["jurisdiction"]][int(r["year"])] = int(r["lost_time_claims"])
    fat = {j: {} for j in JURS}
    for r in csv.DictReader(open(S2 / "fatality_jurisdiction_year_panel.csv", encoding="utf-8")):
        fat[r["jurisdiction"]][int(r["year"])] = (
            None if r["fatalities"] == "" else int(r["fatalities"])
        )
    nat_rows = list(csv.DictReader(open(S2 / "national_series_1982_2025.csv", encoding="utf-8")))
    nat = {}
    for r in nat_rows:
        y = int(r["year"])
        nat[y] = {
            "ltc_total": int(r["ltc_total"]),
            "ltc_ksm_adj_total": int(r["ltc_ksm_adj_total"]),
            "fatalities_total": int(r["fatalities_total"]) if r["fatalities_total"] else None,
            "fatalities_ksm_adj_total": int(r["fatalities_ksm_adj_total"]) if r["fatalities_ksm_adj_total"] else None,
        }
    ltc_tot = {y: nat[y]["ltc_total"] for y in nat}
    fat_tot = {y: nat[y]["fatalities_total"] for y in nat if nat[y]["fatalities_total"] is not None}

    # ---------- 1) 趋势斜率区间
    def log_series(series, y0, y1):
        return list(range(y0, y1 + 1)), [math.log(series[y]) for y in range(y0, y1 + 1)]

    trend_ci = {}
    for tag, series, y0, y1 in [
        ("ltc_1982_2025", ltc_tot, 1982, 2025),
        ("ltc_1993_2025", ltc_tot, 1993, 2025),
        ("ltc_1982_2023", ltc_tot, 1982, 2023),
        ("fat_1993_2025", fat_tot, 1993, 2025),
        ("fat_1993_2023", fat_tot, 1993, 2023),
    ]:
        xs, ys = log_series(series, y0, y1)
        trend_ci[tag] = summarize_slope(tag, xs, ys)

    # ---------- 2) 死时比 Poisson 区间
    ratio_ci = {
        "1993": poisson_ratio_ci(fat_tot[1993], ltc_tot[1993]),
        "2025": poisson_ratio_ci(fat_tot[2025], ltc_tot[2025]),
        "2023": poisson_ratio_ci(fat_tot[2023], ltc_tot[2023]),
        "2021": poisson_ratio_ci(fat_tot[2021], ltc_tot[2021]),
    }
    r93 = fat_tot[1993] / ltc_tot[1993]
    r25 = fat_tot[2025] / ltc_tot[2025]
    se_ror = math.sqrt(1.0 / fat_tot[1993] + 1.0 / ltc_tot[1993]
                       + 1.0 / fat_tot[2025] + 1.0 / ltc_tot[2025])
    z = 1.959963984540054
    ror = r25 / r93
    ratio_ci["ratio_of_ratios_2025_vs_1993"] = {
        "point": round(ror, 4),
        "low": round(ror * math.exp(-z * se_ror), 4),
        "high": round(ror * math.exp(z * se_ror), 4),
        "pct_change_point": round((ror - 1) * 100, 2),
        "pct_change_low": round((ror * math.exp(-z * se_ror) - 1) * 100, 2),
        "pct_change_high": round((ror * math.exp(z * se_ror) - 1) * 100, 2),
        "se_log": round(se_ror, 6),
    }
    # 2025 对 2023 变化
    r23 = fat_tot[2023] / ltc_tot[2023]
    se_25_23 = math.sqrt(1.0 / fat_tot[2023] + 1.0 / ltc_tot[2023]
                         + 1.0 / fat_tot[2025] + 1.0 / ltc_tot[2025])
    ch = r25 / r23 - 1
    ratio_ci["ratio_change_2025_vs_2023_pct"] = {
        "point": round(ch * 100, 2),
        "low": round((math.exp(math.log(r25 / r23) - z * se_25_23) - 1) * 100, 2),
        "high": round((math.exp(math.log(r25 / r23) + z * se_25_23) - 1) * 100, 2),
    }

    # ---------- 3) sigma 趋势区间
    # 与阶段 2 保持一致：年度 sigma 先四舍五入到 3 位小数再计算均值与趋势
    sigma_rows = {}
    for y in range(1982, 2026):
        pos = [ltc[c][y] for c in JURS if ltc[c][y] > 0]
        sigma_rows[y] = round(st.stdev([math.log(v) for v in pos]), 3)
    sig_ex = {}
    for y in range(1982, 2026):
        vals = [ltc[c][y] for c in JURS if c != "YT"]
        sig_ex[y] = round(st.stdev([math.log(v) for v in vals]), 3)
    sig_fat = {}
    for y in range(1993, 2026):
        vals = [fat[c][y] for c in JURS if fat[c][y] is not None and fat[c][y] > 0]
        sig_fat[y] = round(st.stdev([math.log(v) for v in vals]), 3)
    sigma_ci = {}
    for tag, series, y0, y1 in [
        ("sigma_ltc_all_1982_2025", sigma_rows, 1982, 2025),
        ("sigma_ltc_excl_yt_1982_2025", sig_ex, 1982, 2025),
        ("sigma_fat_1993_2025", sig_fat, 1993, 2025),
    ]:
        xs = list(range(y0, y1 + 1))
        ys = [series[y] for y in xs]
        b, a, r2, _ = ols(xs, ys)
        mbb = mbb_slope_ci(xs, ys)
        sigma_ci[tag] = {
            "n_years": len(xs),
            "slope_per_year": round(b, 5),
            "r2": round(r2, 4),
            "mbb95_slope": [round(mbb["low"], 5), round(mbb["high"], 5)],
        }
    sigma_ci["sigma_ltc_all_early_1982_84"] = round(st.mean([sigma_rows[y] for y in (1982, 1983, 1984)]), 3)
    sigma_ci["sigma_ltc_all_late_2023_25"] = round(st.mean([sigma_rows[y] for y in (2023, 2024, 2025)]), 3)
    sigma_ci["sigma_ltc_excl_yt_early_1982_84"] = round(st.mean([sig_ex[y] for y in (1982, 1983, 1984)]), 3)
    sigma_ci["sigma_ltc_excl_yt_late_2023_25"] = round(st.mean([sig_ex[y] for y in (2023, 2024, 2025)]), 3)

    # ---------- 4) beta 收敛斜率 bootstrap
    def beta_points(y0, y1, series):
        pts = []
        for c in JURS:
            a, b = series[c][y0], series[c][y1]
            if a is not None and b is not None and a > 0 and b > 0:
                pts.append((c, math.log(a), math.log(b / a)))
        return pts

    def beta_boot(pts):
        xs = [p[1] for p in pts]
        ys = [p[2] for p in pts]
        b, a, r2, _ = ols(xs, ys)
        rng = random.Random(SEED)
        n = len(pts)
        vals = []
        for _ in range(B):
            idx = [rng.randrange(n) for _ in range(n)]
            bx = [xs[i] for i in idx]
            by = [ys[i] for i in idx]
            out = ols(bx, by)
            if out is not None:
                vals.append(out[0])
        vals.sort()
        return {
            "n_jurisdictions": n,
            "slope": round(b, 4),
            "intercept": round(a, 4),
            "r2": round(r2, 4),
            "boot95_slope": [round(pctile(vals, 0.025), 4), round(pctile(vals, 0.975), 4)],
            "n_reps": len(vals),
        }

    beta_ci = {
        "ltc_1982_2025": beta_boot(beta_points(1982, 2025, ltc)),
        "ltc_1982_2023": beta_boot(beta_points(1982, 2023, ltc)),
        "fat_1993_2025": beta_boot(beta_points(1993, 2025, fat)),
    }

    # ---------- 5) 2025 对 2023 基线核对
    def pct(a, b):
        return round((b - a) / a * 100, 2)

    endpoint_2025 = {
        "national_ltc": {
            "2023": ltc_tot[2023], "2024": ltc_tot[2024], "2025": ltc_tot[2025],
            "pct_2025_vs_2023": pct(ltc_tot[2023], ltc_tot[2025]),
            "pct_2024_vs_2023": pct(ltc_tot[2023], ltc_tot[2024]),
        },
        "jurisdiction_ltc_2023_2024_2025": {
            c: {
                "2023": ltc[c][2023], "2024": ltc[c][2024], "2025": ltc[c][2025],
                "pct_2025_vs_2023": pct(ltc[c][2023], ltc[c][2025]),
            }
            for c in ["ON", "NL", "YT", "QC"]
        },
        "ratio_2021_2023_2024pub_2024ksm_2025": {
            "2021": ratio_ci["2021"]["point"], "2023": ratio_ci["2023"]["point"],
            "2024_published": round(fat_tot[2024] / ltc_tot[2024] * 10000, 3),
            "2024_ksm_corrected": round(1042 / 267199 * 10000, 3),
            "2025": ratio_ci["2025"]["point"],
            "pct_2025_vs_2023": round((r25 / r23 - 1) * 100, 2),
        },
    }

    # ---------- 6) 数据筛选流程计数
    x_by_jur = {c: sum(1 for y in range(1993, 2026) if fat[c][y] is None) for c in JURS}
    num_fat = {c: sum(1 for y in range(1993, 2026) if fat[c][y] is not None) for c in JURS}
    zero_ltc = sum(1 for c in JURS for y in range(1982, 2026) if ltc[c][y] == 0)
    flow = {
        "table1_ltc_cells": 12 * 44,
        "table1_ltc_suppressed_x": 0,
        "table1_ltc_numeric": 528,
        "table1_ltc_zero_cells": zero_ltc,
        "table1_ltc_zero_years": "YT 1982-1990 (9 cells)",
        "table1_ltc_national_years_complete": 44,
        "table22_fat_cells": 12 * 33,
        "table22_fat_suppressed_x": sum(x_by_jur.values()),
        "table22_fat_numeric": sum(num_fat.values()),
        "table22_fat_x_by_jur": x_by_jur,
        "table22_fat_numeric_by_jur": num_fat,
        "table22_fat_national_years_complete": 33,
        "ltc_change_defined_jurisdictions": 11,
        "fat_change_defined_jurisdictions": 10,
        "ksm_2024_crosswalk_jurisdictions": 12,
        "ksm_identical": 9,
        "ksm_differing": 2,
        "ksm_not_in_ksm": 1,
        "structure_2025_categories": 54,
        "structure_by_dim": {
            "age": {"categories": 12, "both_numeric": 11},
            "event": {"categories": 9, "both_numeric": 9},
            "industry": {"categories": 21, "both_numeric": 18},
            "occupation": {"categories": 12, "both_numeric": 10},
        },
    }

    result = {
        "meta": {
            "seed": SEED,
            "bootstrap_resamples": B,
            "block_length_years": BLOCK,
            "newey_west_lag": NW_LAG,
            "method_note": "成对移动块 bootstrap（非循环，块长 4 年，B=10000，seed=20261226）"
                           "与 Newey-West HAC（lag=3）用于时间序列斜率；辖区重抽样用于 beta 斜率；"
                           "计数比采用 Poisson 对数区间",
        },
        "trend_slope_ci": trend_ci,
        "ratio_poisson_ci": ratio_ci,
        "sigma_ci": sigma_ci,
        "beta_boot_ci": beta_ci,
        "endpoint_2025": endpoint_2025,
        "flow_counts": flow,
    }
    out_path = S3 / "bootstrap_v3_results.json"
    out_path.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
