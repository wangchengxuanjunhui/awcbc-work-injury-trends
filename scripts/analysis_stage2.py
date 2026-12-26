# -*- coding: utf-8 -*-
"""round-015 候选 3（AWCBC NWISP）阶段 2 主分析：只读阶段 2 派生 CSV 与 build_meta.json，
输出 results_stage2.json 与 stdout 摘要。"""
import csv
import json
import math
import statistics as st
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = ROOT / "阶段2-AWCBC索赔死亡趋势"
JURS = ["NL", "PE", "NS", "NB", "QC", "ON", "MB", "SK", "AB", "BC", "NT/NU", "YT"]


def ols(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx
    a = my - b * mx
    ss_tot = sum((y - my) ** 2 for y in ys)
    ss_res = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
    r2 = 1 - ss_res / ss_tot if ss_tot > 0 else float("nan")
    return b, a, r2


def pct_change(a, b):
    return (b - a) / a * 100.0


def pearson(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / math.sqrt(sxx * syy) if sxx > 0 and syy > 0 else float("nan")


def rankdata(vals):
    """平均秩（ties 取平均，1 起始）。"""
    order = sorted(range(len(vals)), key=lambda i: vals[i])
    ranks = [0.0] * len(vals)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        avg = (i + j) / 2 + 1
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman(xs, ys):
    return pearson(rankdata(xs), rankdata(ys))


def trend_stats(series, y0, y1):
    """series: {year: value}，要求窗口内每年有值。"""
    ys = list(range(y0, y1 + 1))
    vals = [series[y] for y in ys]
    slope, a, r2 = ols(ys, [math.log(v) for v in vals])
    peak_y = max(ys, key=lambda y: series[y])
    trough_y = min(ys, key=lambda y: series[y])
    return {
        "first_year": y0, "first": series[y0],
        "last_year": y1, "last": series[y1],
        "change_pct": round(pct_change(series[y0], series[y1]), 2),
        "log_slope_per_year": round(slope, 5),
        "annual_pct": round((math.exp(slope) - 1) * 100, 2),
        "r2": round(r2, 4),
        "n_years": len(ys),
        "peak_year": peak_y, "peak": series[peak_y],
        "trough_year": trough_y, "trough": series[trough_y],
    }


def slopestat(xs, ys):
    slope, a, r2 = ols(xs, ys)
    return {
        "slope": round(slope, 5),
        "annual_pct": round((math.exp(slope) - 1) * 100, 2),
        "r2": round(r2, 4),
        "n": len(xs),
    }


def main():
    # ---------- 读入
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
    ksm = list(csv.DictReader(open(S2 / "ksm_2024_crosswalk.csv", encoding="utf-8")))
    struct = list(csv.DictReader(open(S2 / "structure_2025_long.csv", encoding="utf-8")))
    build_meta = json.loads((S2 / "build_meta.json").read_text(encoding="utf-8"))

    # 自洽：面板行和 = 全国序列
    for y in range(1982, 2026):
        assert sum(ltc[j][y] for j in JURS) == nat[y]["ltc_total"], y
    for y in range(1993, 2026):
        vis = sum(v for v in (fat[j][y] for j in JURS) if v is not None)
        total = nat[y]["fatalities_total"]
        nx = sum(1 for j in JURS if fat[j][y] is None)
        assert vis <= total <= vis + 3 * nx, (y, vis, total, nx)

    ltc_tot = {y: nat[y]["ltc_total"] for y in nat}
    fat_tot = {y: nat[y]["fatalities_total"] for y in nat if nat[y]["fatalities_total"] is not None}

    # ---------- 全国趋势
    ltc_st = trend_stats(ltc_tot, 1982, 2025)
    ltc_common = trend_stats(ltc_tot, 1993, 2025)
    fat_st = trend_stats(fat_tot, 1993, 2025)
    fat_to_2019 = trend_stats(fat_tot, 1993, 2019)
    fat_to_2023 = trend_stats(fat_tot, 1993, 2023)

    ratio_by_year = {y: round(fat_tot[y] / ltc_tot[y] * 10000, 3) for y in range(1993, 2026)}
    ratio_peak_y = max(ratio_by_year, key=lambda y: ratio_by_year[y])
    ratio_2024_pub = round(fat_tot[2024] / ltc_tot[2024] * 10000, 3)
    ratio_2024_ksm = round(1042 / 267199 * 10000, 3)
    corr_level = pearson(
        [math.log(ltc_tot[y]) for y in range(1993, 2026)],
        [math.log(fat_tot[y]) for y in range(1993, 2026)],
    )
    corr_yoy = pearson(
        [math.log(ltc_tot[y] / ltc_tot[y - 1]) for y in range(1994, 2026)],
        [math.log(fat_tot[y] / fat_tot[y - 1]) for y in range(1994, 2026)],
    )

    # ---------- 敏感性场景
    def adj_year(base, year, code):
        """把某辖区某年替换为相邻两年均值。"""
        out = dict(base)
        prev, cur, nxt = ltc[code][year - 1], ltc[code][year], ltc[code][year + 1]
        avg = (prev + nxt) / 2.0
        out[year] = int(round(base[year] - cur + avg))
        return out

    qc_adj = adj_year(ltc_tot, 2022, "QC")
    on_adj = adj_year(ltc_tot, 2024, "ON")
    breaks_adj = adj_year(qc_adj, 2024, "ON")
    ksm_base = dict(ltc_tot)
    ksm_base[2024] = 267199
    ksm_qc_adj = adj_year(ksm_base, 2022, "QC")

    def win_stats(series, y0, y1):
        return trend_stats(series, y0, y1)

    sens_ltc = {
        "published_1982_2025": win_stats(ltc_tot, 1982, 2025),
        "published_1982_2023": win_stats(ltc_tot, 1982, 2023),
        "published_1993_2025": win_stats(ltc_tot, 1993, 2025),
        "published_1993_2023": win_stats(ltc_tot, 1993, 2023),
        "ksm2024_1982_2025": win_stats(ksm_base, 1982, 2025),
        "qc2022_adj_1982_2025": win_stats(qc_adj, 1982, 2025),
        "on2024_adj_1982_2025": win_stats(on_adj, 1982, 2025),
        "breaks_adj_1982_2025": win_stats(breaks_adj, 1982, 2025),
        "ksm2024_qc2022_adj_1982_2025": win_stats(ksm_qc_adj, 1982, 2025),
        "qc2022_adj_1993_2025": win_stats(qc_adj, 1993, 2025),
    }
    sens_fat = {
        "published_1993_2025": fat_st,
        "published_1993_2019": fat_to_2019,
        "published_1993_2023": fat_to_2023,
        "ksm2024_1993_2025": trend_stats({**fat_tot, 2024: 1042}, 1993, 2025),
    }

    # ---------- 辖区
    jur = {}
    for code in JURS:
        l0, l1 = ltc[code][1982], ltc[code][2025]
        l93 = ltc[code][1993]
        item = {
            "ltc_1982": l0, "ltc_1993": l93, "ltc_2025": l1,
            "ltc_change_pct_1982_2025": None if l0 == 0 else round(pct_change(l0, l1), 2),
            "ltc_change_pct_1993_2025": round(pct_change(l93, l1), 2),
            "ltc_share_1982_pct": round(l0 / ltc_tot[1982] * 100, 2),
            "ltc_share_2025_pct": round(l1 / ltc_tot[2025] * 100, 2),
        }
        if all(ltc[code][y] > 0 for y in range(1982, 2026)):
            s = slopestat(list(range(1982, 2026)), [math.log(ltc[code][y]) for y in range(1982, 2026)])
            item["ltc_slope_1982_2025"] = s
        else:
            item["ltc_slope_1982_2025"] = None
        # 1982–2023 斜率（剔 2024/2025）
        if all(ltc[code][y] > 0 for y in range(1982, 2024)):
            item["ltc_slope_1982_2023"] = slopestat(
                list(range(1982, 2024)), [math.log(ltc[code][y]) for y in range(1982, 2024)]
            )
        else:
            item["ltc_slope_1982_2023"] = None
        # KSM 校正后的 2024 年辖区序列（ON 71,781、NL 2,960、YT 缺失）
        ksm_row = next(r for r in ksm if r["jurisdiction"] == code)
        item["nwisp_2024_ltc"] = ltc[code][2024]
        item["ksm_2024_ltc"] = int(ksm_row["ksm_2024_ltc"]) if ksm_row["ksm_2024_ltc"] else None
        item["ltc_2024_vs_2023_pct"] = round(pct_change(ltc[code][2023], ltc[code][2024]), 2)
        item["ltc_2024_vs_2025_pct"] = round(pct_change(ltc[code][2025], ltc[code][2024]), 2)
        item["ltc_2022_vs_2021_pct"] = round(pct_change(ltc[code][2021], ltc[code][2022]), 2)
        # 死亡
        f0, f1 = fat[code][1993], fat[code][2025]
        item["fat_1993"] = f0
        item["fat_2025"] = f1
        if f0 is not None and f1 is not None:
            item["fat_change_pct_1993_2025"] = round(pct_change(f0, f1), 2)
            item["fat_change_abs_1993_2025"] = f1 - f0
        else:
            item["fat_change_pct_1993_2025"] = None
            item["fat_change_abs_1993_2025"] = None
        item["fat_numeric_years_1993_2025"] = sum(1 for y in range(1993, 2026) if fat[code][y] is not None)
        item["fat_x_years_1993_2025"] = sum(1 for y in range(1993, 2026) if fat[code][y] is None)
        # 死亡对数线性斜率（用有数值年份，需 >=10 年）
        pts = [(y, fat[code][y]) for y in range(1993, 2026) if fat[code][y] is not None and fat[code][y] > 0]
        if len(pts) >= 10:
            item["fat_slope_1993_2025"] = slopestat(
                [p[0] for p in pts], [math.log(p[1]) for p in pts]
            )
        else:
            item["fat_slope_1993_2025"] = None
        item["fat_share_1993_pct"] = (
            round(f0 / fat_tot[1993] * 100, 2) if f0 is not None else None
        )
        item["fat_share_2025_pct"] = (
            round(f1 / fat_tot[2025] * 100, 2) if f1 is not None else None
        )
        item["fat_per_10000_ltc_1993"] = (
            round(f0 / ltc[code][1993] * 10000, 2) if f0 is not None and ltc[code][1993] > 0 else None
        )
        item["fat_per_10000_ltc_2025"] = (
            round(f1 / l1 * 10000, 2) if f1 is not None and l1 > 0 else None
        )
        # KSM 校正后 2024 年死亡率（仅对有 KSM 与死亡数值者）
        f24 = fat[code][2024]
        k24 = item["ksm_2024_ltc"]
        item["fat_per_10000_ltc_2024_published"] = (
            round(f24 / ltc[code][2024] * 10000, 2) if f24 is not None else None
        )
        item["fat_per_10000_ltc_2024_ksm"] = (
            round(f24 / k24 * 10000, 2) if (f24 is not None and k24) else None
        )
        jur[code] = item

    valid_ltc = [c for c in JURS if jur[c]["ltc_change_pct_1982_2025"] is not None]
    fat_pairs = [c for c in JURS if jur[c]["fat_change_pct_1993_2025"] is not None]
    rate_pairs = [(jur[c]["fat_per_10000_ltc_2025"], c) for c in JURS if jur[c]["fat_per_10000_ltc_2025"] is not None]
    rate_min = min(rate_pairs)
    rate_max = max(rate_pairs)
    jur_counts = {
        "n_ltc_change_defined": len(valid_ltc),
        "n_ltc_declined": sum(1 for c in valid_ltc if jur[c]["ltc_change_pct_1982_2025"] < 0),
        "n_fat_change_defined": len(fat_pairs),
        "fat_change_defined_codes": fat_pairs,
        "n_fat_up": sum(1 for c in fat_pairs if jur[c]["fat_change_pct_1993_2025"] > 0),
        "fat_up_codes": [c for c in fat_pairs if jur[c]["fat_change_pct_1993_2025"] > 0],
        "fat_down_codes": [c for c in fat_pairs if jur[c]["fat_change_pct_1993_2025"] < 0],
        "fat_per_10000_ltc_2025_min": {"jurisdiction": rate_min[1], "value": rate_min[0]},
        "fat_per_10000_ltc_2025_max": {"jurisdiction": rate_max[1], "value": rate_max[0]},
    }

    # ---------- 收敛
    sigma_rows = {}
    for y in range(1982, 2026):
        pos = [ltc[c][y] for c in JURS if ltc[c][y] > 0]
        sigma_rows[y] = round(st.stdev([math.log(v) for v in pos]), 3)
    early = round(st.mean([sigma_rows[y] for y in (1982, 1983, 1984)]), 3)
    late = round(st.mean([sigma_rows[y] for y in (2023, 2024, 2025)]), 3)
    # 剔除 YT（11 辖区全期可比）
    sig_ex = {}
    for y in range(1982, 2026):
        vals = [ltc[c][y] for c in JURS if c != "YT"]
        sig_ex[y] = round(st.stdev([math.log(v) for v in vals]), 3)
    early_ex = round(st.mean([sig_ex[y] for y in (1982, 1983, 1984)]), 3)
    late_ex = round(st.mean([sig_ex[y] for y in (2023, 2024, 2025)]), 3)
    # 剔除 YT 且 2024 用 KSM 校正（ON 71,781、NL 2,960）
    ksm_2024_vals = []
    for c in JURS:
        if c == "YT":
            continue
        if c == "ON":
            ksm_2024_vals.append(71781)
        elif c == "NL":
            ksm_2024_vals.append(2960)
        else:
            ksm_2024_vals.append(ltc[c][2024])
    sig_ex_ksm2024 = round(st.stdev([math.log(v) for v in ksm_2024_vals]), 3)
    late_ex_ksm = round((sig_ex[2023] + sig_ex_ksm2024 + sig_ex[2025]) / 3, 3)
    # σ 年度趋势
    yrs = list(range(1982, 2026))
    sig_slope = ols(yrs, [sigma_rows[y] for y in yrs])
    sig_ex_slope = ols(yrs, [sig_ex[y] for y in yrs])
    # 死亡 σ（有数值辖区）
    sig_fat = {}
    for y in range(1993, 2026):
        vals = [fat[c][y] for c in JURS if fat[c][y] is not None and fat[c][y] > 0]
        sig_fat[y] = round(st.stdev([math.log(v) for v in vals]), 3) if len(vals) > 1 else None
    sig_fat_early = round(st.mean([sig_fat[y] for y in (1993, 1994, 1995)]), 3)
    sig_fat_late = round(st.mean([sig_fat[y] for y in (2023, 2024, 2025)]), 3)
    # β 收敛
    def beta(y0, y1, series, cond):
        pts = []
        for c in JURS:
            a, b = series[c][y0], series[c][y1]
            if a is not None and b is not None and a > 0 and b > 0 and cond(c):
                pts.append((math.log(a), math.log(b / a)))
        b, a0, r2 = ols([p[0] for p in pts], [p[1] for p in pts])
        return {"slope": round(b, 4), "intercept": round(a0, 4), "r2": round(r2, 4), "n": len(pts)}
    beta_ltc_1982_2025 = beta(1982, 2025, ltc, lambda c: True)
    beta_ltc_1982_2023 = beta(1982, 2023, ltc, lambda c: True)
    beta_fat_1993_2025 = beta(1993, 2025, fat, lambda c: True)
    share_1982 = sorted([ltc[c][1982] / ltc_tot[1982] for c in JURS], reverse=True)
    share_2025 = sorted([ltc[c][2025] / ltc_tot[2025] for c in JURS], reverse=True)
    convergence = {
        "sigma_ln_ltc_by_year": {str(y): sigma_rows[y] for y in yrs},
        "sigma_ln_ltc_early_1982_84_mean": early,
        "sigma_ln_ltc_late_2023_25_mean": late,
        "sigma_ln_ltc_trend": {"slope": round(sig_slope[0], 5), "r2": round(sig_slope[2], 4)},
        "sigma_ln_ltc_excl_yt_by_year": {str(y): sig_ex[y] for y in yrs},
        "sigma_ln_ltc_excl_yt_early_mean": early_ex,
        "sigma_ln_ltc_excl_yt_late_mean": late_ex,
        "sigma_ln_ltc_excl_yt_trend": {"slope": round(sig_ex_slope[0], 5), "r2": round(sig_ex_slope[2], 4)},
        "sigma_2024_published": sigma_rows[2024],
        "sigma_2024_excl_yt_published": sig_ex[2024],
        "sigma_2024_excl_yt_ksm_corrected": sig_ex_ksm2024,
        "sigma_ln_ltc_excl_yt_late_mean_ksm2024": late_ex_ksm,
        "sigma_ln_fat_by_year": {str(y): sig_fat[y] for y in range(1993, 2026)},
        "sigma_ln_fat_early_1993_95_mean": sig_fat_early,
        "sigma_ln_fat_late_2023_25_mean": sig_fat_late,
        "beta_ltc_1982_2025": beta_ltc_1982_2025,
        "beta_ltc_1982_2023": beta_ltc_1982_2023,
        "beta_fat_1993_2025": beta_fat_1993_2025,
        "top3_share_ltc_1982_pct": round(sum(share_1982[:3]) * 100, 1),
        "top3_share_ltc_2025_pct": round(sum(share_2025[:3]) * 100, 1),
        "hhi_ltc_1982": round(sum(s * s for s in share_1982), 4),
        "hhi_ltc_2025": round(sum(s * s for s in share_2025), 4),
    }

    # ---------- 断点与异常
    yoy_ltc = {y: round(pct_change(ltc_tot[y - 1], ltc_tot[y]), 2) for y in range(1983, 2026)}
    yoy_fat = {y: round(pct_change(fat_tot[y - 1], fat_tot[y]), 2) for y in range(1994, 2026)}
    top_jumps_nat = sorted(yoy_ltc.items(), key=lambda kv: abs(kv[1]), reverse=True)[:8]
    jur_jumps_ltc = []
    for c in JURS:
        for y in range(1983, 2026):
            a, b = ltc[c][y - 1], ltc[c][y]
            if a > 0:
                ch = pct_change(a, b)
                if abs(ch) >= 20.0:
                    jur_jumps_ltc.append({
                        "jurisdiction": c, "year": y, "prev": a, "cur": b, "pct": round(ch, 2)
                    })
    jur_jumps_ltc.sort(key=lambda x: abs(x["pct"]), reverse=True)
    jur_jumps_fat = []
    for c in JURS:
        for y in range(1994, 2026):
            a, b = fat[c][y - 1], fat[c][y]
            if a is not None and b is not None and a > 0:
                ch = pct_change(a, b)
                if abs(ch) >= 30.0:
                    jur_jumps_fat.append({
                        "jurisdiction": c, "year": y, "prev": a, "cur": b, "pct": round(ch, 2)
                    })
    jur_jumps_fat.sort(key=lambda x: abs(x["pct"]), reverse=True)

    def anomaly(code, year):
        prev, cur, nxt = ltc[code][year - 1], ltc[code][year], ltc[code][year + 1]
        return {
            "jurisdiction": code, "year": year,
            "prev_year_value": prev, "value": cur, "next_year_value": nxt,
            "pct_vs_prev": round(pct_change(prev, cur), 2),
            "pct_vs_next": round(pct_change(nxt, cur), 2),
            "ratio_to_prev": round(cur / prev, 4),
            "ratio_to_next": round(cur / nxt, 4),
        }

    anomalies = [anomaly("QC", 2022), anomaly("ON", 2024), anomaly("NL", 2024), anomaly("YT", 2024)]
    ksm_summary = {
        "n_jurisdictions": 12,
        "n_jurisdictions_identical": sum(
            1 for r in ksm if r["ksm_2024_ltc"] and int(r["ksm_2024_ltc"]) == int(r["nwisp_2024_ltc"])
        ),
        "differing_with_ksm": [
            {
                "jurisdiction": r["jurisdiction"],
                "nwisp_2024": int(r["nwisp_2024_ltc"]),
                "ksm_2024": int(r["ksm_2024_ltc"]),
                "difference": int(r["ltc_difference_nwisp_minus_ksm"]),
                "ratio": float(r["ratio_nwisp_to_ksm"]),
            }
            for r in ksm
            if r["ksm_2024_ltc"] and r["ltc_difference_nwisp_minus_ksm"] not in ("", "0")
        ],
        "not_in_ksm": [
            {"jurisdiction": r["jurisdiction"], "nwisp_2024": int(r["nwisp_2024_ltc"])}
            for r in ksm
            if not r["ksm_2024_ltc"]
        ],
        "national_nwisp_2024": ltc_tot[2024],
        "national_ksm_2024": 267199,
        "national_difference": ltc_tot[2024] - 267199,
        "sum_of_differing_differences": (
            (ltc["ON"][2024] - 71781) + (ltc["NL"][2024] - 2960) + (ltc["YT"][2024] - 0)
        ),
        "fatalities_nwisp_2024": fat_tot[2024],
        "fatalities_ksm_2024_injury_plus_disease": 1042,
        "fatalities_difference": fat_tot[2024] - 1042,
        "yt_2024_fatalities": fat["YT"][2024],
        "ksm_injury_2024": 381,
        "ksm_disease_2024": 661,
    }
    breaks = {
        "national_yoy_ltc_top8": [{"year": k, "pct": v} for k, v in top_jumps_nat],
        "national_yoy_fat_top8": [
            {"year": k, "pct": v}
            for k, v in sorted(yoy_fat.items(), key=lambda kv: abs(kv[1]), reverse=True)[:8]
        ],
        "jur_ltc_jumps_ge20": jur_jumps_ltc,
        "jur_fat_jumps_ge30": jur_jumps_fat,
        "anomalies_2022_2024": {f"{a['jurisdiction']}_{a['year']}": a for a in anomalies},
        "ksm_cross_source": ksm_summary,
        "external_check": {
            "checked_date": "2026-12-26",
            "sources": [
                "AWCBC NWISP 2023-2025 报告附录 DATA CONSIDERATIONS（第 4-5 页，9 页）",
                "Tucker 与 Keefe 2026 报告（第 15-16 页 Table 2）",
                "web_search 三组（Ontario WSIB 2024 lost-time claims、Quebec CNESST 2022、AWCBC 2024 data）",
            ],
            "findings": [
                "NWISP 附录写明各辖区会更新编码结构，Past years' data may be restated；2024 年 ON 与 NL 恰为 KSM 2.000 倍，与重复计数一致，但报告未作解释",
                "Tucker 与 Keefe 2026 第 15 页注 Yukon Territories 2024 summary data 在 AWCBC 网站不可得，故 YT 2024 不在 KSM",
                "公开检索未找到 AWCBC 或省机构对 2022 年 QC 与 2024 年 ON/NL/YT 跳升原因的说明",
            ],
            "status": "未解释（列为口径断点，按双来源与断点敏感性处理）",
        },
    }

    # ---------- 2025 结构
    structure = {}
    for dim in ["age", "event", "industry", "occupation"]:
        rows = [r for r in struct if r["dimension"] == dim]
        total_l = ltc_tot[2025]
        total_f = fat_tot[2025]

        def num(r, k):
            return int(r[k]) if r[k] != "" else None

        def is_unclassified(lab):
            s = lab.upper()
            return s.startswith("NC") or s.startswith("NS") or "UNKNOWN" in s or "NOT CODED" in s or "NOT STATED" in s

        cats = []
        for r in rows:
            cats.append({
                "label": r["category"],
                "ltc": num(r, "lost_time_claims"),
                "fat": num(r, "fatalities"),
                "ltc_suppressed": r["ltc_suppressed"] == "1",
                "fat_suppressed": r["fat_suppressed"] == "1",
                "fat_present_in_sheet": r["fat_present_in_sheet"] == "1",
                "share_ltc_pct": float(r["share_ltc_pct"]) if r["share_ltc_pct"] != "" else None,
                "share_fat_pct": float(r["share_fatalities_pct"]) if r["share_fatalities_pct"] != "" else None,
                "fatality_share_pct": float(r["fatality_share_pct"]) if r["fatality_share_pct"] != "" else None,
                "fat_to_ltc_per_10000": float(r["fat_to_ltc_per_10000"]) if r["fat_to_ltc_per_10000"] != "" else None,
                "unclassified": is_unclassified(r["category"]),
            })
        both = [c for c in cats if c["ltc"] is not None and c["fat"] is not None]
        both_cls = [c for c in both if not c["unclassified"]]
        rank_ltc = {c["label"]: i + 1 for i, c in enumerate(sorted(both, key=lambda c: c["ltc"], reverse=True))}
        rank_fat = {c["label"]: i + 1 for i, c in enumerate(sorted(both, key=lambda c: c["fat"], reverse=True))}
        unclassified = [c for c in cats if c["unclassified"]]
        unc_f = sum(c["fat"] for c in unclassified if c["fat"] is not None)
        unc_l = sum(c["ltc"] for c in unclassified if c["ltc"] is not None)
        top5_f = sorted([c for c in cats if c["fat"] is not None], key=lambda c: c["fat"], reverse=True)[:5]
        top5_l = sorted([c for c in cats if c["ltc"] is not None], key=lambda c: c["ltc"], reverse=True)[:5]
        top5_fs = sorted([c for c in both if c["fatality_share_pct"] is not None], key=lambda c: c["fatality_share_pct"], reverse=True)[:5]
        top5_10k = sorted([c for c in both if c["fat_to_ltc_per_10000"] is not None], key=lambda c: c["fat_to_ltc_per_10000"], reverse=True)[:5]
        f_top = max(both, key=lambda c: c["fat"])
        l_top = max(both, key=lambda c: c["ltc"])
        top5_f_labels = [c["label"] for c in top5_f]
        top5_l_labels = [c["label"] for c in top5_l]
        structure[dim] = {
            "total_ltc": total_l,
            "total_fatalities": total_f,
            "n_categories": len(cats),
            "categories": cats,
            "suppressed_fat_categories": [c["label"] for c in cats if c["fat_suppressed"]],
            "suppressed_ltc_categories": [c["label"] for c in cats if c["ltc_suppressed"]],
            "not_listed_in_fatalities_sheet": [c["label"] for c in cats if not c["fat_present_in_sheet"]],
            "unclassified_fatalities": unc_f,
            "unclassified_fatalities_share_pct": round(unc_f / total_f * 100, 2),
            "unclassified_ltc": unc_l,
            "unclassified_ltc_share_pct": round(unc_l / total_l * 100, 2),
            "top5_fatal": [
                {"label": c["label"], "n": c["fat"], "share_pct": round(c["fat"] / total_f * 100, 2)}
                for c in top5_f
            ],
            "top5_ltc": [
                {"label": c["label"], "n": c["ltc"], "share_pct": round(c["ltc"] / total_l * 100, 2)}
                for c in top5_l
            ],
            "top5_fatality_share_pct": [
                {
                    "label": c["label"], "f": c["fat"], "l": c["ltc"],
                    "fatality_share_pct": c["fatality_share_pct"],
                }
                for c in top5_fs
            ],
            "top5_fat_to_ltc_per_10000": [
                {
                    "label": c["label"], "f": c["fat"], "l": c["ltc"],
                    "per_10000": c["fat_to_ltc_per_10000"],
                }
                for c in top5_10k
            ],
            "spearman_ltc_vs_fat_all": round(spearman([c["ltc"] for c in both], [c["fat"] for c in both]), 3),
            "spearman_ltc_vs_fat_classified": round(
                spearman([c["ltc"] for c in both_cls], [c["fat"] for c in both_cls]), 3
            ),
            "n_both_numeric": len(both),
            "n_both_classified": len(both_cls),
            "fatal_top_category": f_top["label"],
            "fatal_top_category_ltc_rank": rank_ltc[f_top["label"]],
            "ltc_top_category": l_top["label"],
            "ltc_top_category_fat_rank": rank_fat[l_top["label"]],
            "top5_overlap_n": len(set(top5_f_labels) & set(top5_l_labels)),
        }

    results = {
        "meta": {
            "stage": "阶段2-AWCBC索赔死亡趋势",
            "date": "2026-12-26",
            "n_jurisdictions": 12,
            "ltc_years": "1982-2025",
            "fatality_years": "1993-2025",
            "build_meta_sha256_sources": build_meta.get("sources_sha256"),
        },
        "national": {
            "ltc_1982_2025": ltc_st,
            "ltc_1993_2025": ltc_common,
            "fat_1993_2025": fat_st,
            "fat_1993_2019": fat_to_2019,
            "fat_1993_2023": fat_to_2023,
            "ratio_per_10000_ltc": {
                "1993": ratio_by_year[1993],
                "2025": ratio_by_year[2025],
                "peak": {"year": ratio_peak_y, "value": ratio_by_year[ratio_peak_y]},
                "by_year": {str(y): ratio_by_year[y] for y in range(1993, 2026)},
                "2024_published": ratio_2024_pub,
                "2024_ksm_corrected": ratio_2024_ksm,
            },
            "corr_log_levels_1993_2025": round(corr_level, 3),
            "corr_log_yoy_1994_2025": round(corr_yoy, 3),
            "sensitivity_ltc": sens_ltc,
            "sensitivity_fat": sens_fat,
        },
        "jurisdiction": jur,
        "jurisdiction_counts": jur_counts,
        "convergence": convergence,
        "breaks": breaks,
        "structure_2025": structure,
    }
    (S2 / "results_stage2.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8"
    )

    # ---------- stdout 摘要
    print("== NATIONAL ==")
    print("LTC 1982-2025", ltc_st)
    print("LTC 1993-2025", ltc_common)
    print("FAT 1993-2025", fat_st)
    print("ratio 1993/2025", ratio_by_year[1993], ratio_by_year[2025], "peak", ratio_peak_y, ratio_by_year[ratio_peak_y])
    print("ratio 2024 pub/ksm", ratio_2024_pub, ratio_2024_ksm)
    print("corr level/yoy", round(corr_level, 3), round(corr_yoy, 3))
    print("-- LTC sensitivity --")
    for k, v in sens_ltc.items():
        print(f"  {k}: annual {v['annual_pct']}% r2 {v['r2']} first {v['first']} last {v['last']} change {v['change_pct']}%")
    print("-- FAT sensitivity --")
    for k, v in sens_fat.items():
        print(f"  {k}: annual {v['annual_pct']}% r2 {v['r2']} change {v['change_pct']}%")
    print("== JURISDICTIONS ==")
    print("counts", jur_counts)
    print("== CONVERGENCE ==")
    print("sigma early/late", early, late, "exclYT", early_ex, late_ex, "late ksm", late_ex_ksm)
    print("sigma2024 pub/exclYT/ksm", sigma_rows[2024], sig_ex[2024], sig_ex_ksm2024)
    print("beta ltc 1982-2025", beta_ltc_1982_2025, "beta fat", beta_fat_1993_2025)
    print("top3", convergence["top3_share_ltc_1982_pct"], convergence["top3_share_ltc_2025_pct"], "hhi", convergence["hhi_ltc_1982"], convergence["hhi_ltc_2025"])
    print("== BREAKS ==")
    print("ksm", json.dumps(ksm_summary, ensure_ascii=False))
    print("anomalies", json.dumps(breaks["anomalies_2022_2024"], ensure_ascii=False))
    print("== STRUCTURE ==")
    for dim, s in structure.items():
        print(dim, "spearman all/classified", s["spearman_ltc_vs_fat_all"], s["spearman_ltc_vs_fat_classified"],
              "unclassified fat%", s["unclassified_fatalities_share_pct"])
        print("  top5 fatal", [(t["label"][:28], t["n"], t["share_pct"]) for t in s["top5_fatal"]])
        print("  top5 fshare", [(t["label"][:28], t["fatality_share_pct"]) for t in s["top5_fatality_share_pct"]])


if __name__ == "__main__":
    main()
