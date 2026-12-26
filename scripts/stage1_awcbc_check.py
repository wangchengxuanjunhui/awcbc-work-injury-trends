# -*- coding: utf-8 -*-
"""round-015 候选 3（加拿大 AWCBC NWISP 失时索赔与死亡 1982–2025 / 1993–2025）阶段 1 数据核对与初算。

只读 `阶段1-AWCBC索赔死亡趋势/_cache/` 下的官方文件：
  National-Work-Injury-Disease-and-Fatality-Statistics-2023-2025.pdf
  Lost-time-claims-2025.xlsx
  Lost-Time-Claims-and-Fatalities-2025-by-{Age,Event,Industry,Occupation}.xlsx
输出 stage1_awcbc_check.json 与 stdout 摘要。
"""
import json
import math
import re
import statistics as st
import sys
from pathlib import Path

import pymupdf
import openpyxl

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
STAGE = ROOT / "阶段1-AWCBC索赔死亡趋势"
CACHE = STAGE / "_cache"
PDF = CACHE / "National-Work-Injury-Disease-and-Fatality-Statistics-2023-2025.pdf"
OUT = STAGE / "stage1_awcbc_check.json"

JURS = ["NL", "PE", "NS", "NB", "QC", "ON", "MB", "SK", "AB", "BC", "NT/NU", "YT"]


def parse_num(s):
    s = s.strip().replace(",", "")
    if re.fullmatch(r"\d+", s):
        return int(s)
    return None


def parse_table(doc, pages, n_jur=12):
    """解析 AWCBC 双语表：year, total, n_jur values, total, year。"""
    rows = {}
    for pi in pages:
        toks = [t.strip() for t in doc[pi].get_text().split("\n") if t.strip()]
        i = 0
        while i + 15 < len(toks):
            if re.fullmatch(r"(19|20)\d{2}", toks[i]):
                total = parse_num(toks[i + 1])
                if total is not None:
                    parsed = []
                    ok = True
                    for v in toks[i + 2 : i + 2 + n_jur]:
                        if v == "X":
                            parsed.append("X")
                        else:
                            n = parse_num(v)
                            if n is None:
                                ok = False
                                break
                            parsed.append(n)
                    if ok and len(parsed) == n_jur:
                        tot2 = parse_num(toks[i + 2 + n_jur])
                        yr2 = toks[i + 3 + n_jur]
                        if tot2 == total and yr2 == toks[i]:
                            year = int(toks[i])
                            if year in rows:
                                raise SystemExit(f"duplicate year {year} page {pi+1}")
                            rows[year] = {"total": total, "vals": parsed}
                            i += 16
                            continue
            i += 1
    return rows


def ols_slope(xs, ys):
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


def corr(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / math.sqrt(sxx * syy) if sxx > 0 and syy > 0 else float("nan")


def pct_change(a, b):
    return (b - a) / a * 100.0


def main():
    doc = pymupdf.open(PDF)
    assert doc.page_count == 569, doc.page_count

    # ---------- Table 1: Accepted Lost Time Claims by Jurisdiction, 1982-2025 (pages 24-25)
    ltc = parse_table(doc, [23, 24])
    assert len(ltc) == 44, len(ltc)
    assert min(ltc) == 1982 and max(ltc) == 2025
    for y, r in ltc.items():
        assert all(isinstance(v, int) for v in r["vals"]), (y, r)
        assert sum(r["vals"]) == r["total"], (y, sum(r["vals"]), r["total"])

    # ---------- Table 22: Number of Fatalities by Jurisdiction, 1993-2025 (pages 295-296)
    fat = parse_table(doc, [294, 295])
    assert len(fat) == 33, len(fat)
    assert min(fat) == 1993 and max(fat) == 2025
    fat_x_cells = 0
    for y, r in fat.items():
        vis_sum = sum(v for v in r["vals"] if isinstance(v, int))
        nx = sum(1 for v in r["vals"] if v == "X")
        fat_x_cells += nx
        assert vis_sum <= r["total"] <= vis_sum + 3 * nx, (y, vis_sum, r["total"], nx)

    # ---------- Excel cross-check: 2025 totals + 2025 cross-section
    wb = openpyxl.load_workbook(CACHE / "Lost-time-claims-2025.xlsx", read_only=True, data_only=True)
    ws = wb["Gender and Age"]
    vals = [str(c[1]) for c in ws.iter_rows(min_row=1, max_row=8, values_only=True) if c[1] is not None]
    xlsx_ltc_2025 = int([v for v in vals if v.isdigit()][0])
    assert xlsx_ltc_2025 == ltc[2025]["total"], (xlsx_ltc_2025, ltc[2025]["total"])
    wb.close()

    # by-Age / by-Industry / by-Event / by-Occupation workbooks: totals + category table
    xlsx_cross = {}
    for dim, fn in [
        ("age", "Lost-Time-Claims-and-Fatalities-2025-by-Age.xlsx"),
        ("event", "Lost-Time-Claims-and-Fatalities-2025-by-Event.xlsx"),
        ("industry", "Lost-Time-Claims-and-Fatalities-2025-by-Industry.xlsx"),
        ("occupation", "Lost-Time-Claims-and-Fatalities-2025-by-Occupation.xlsx"),
    ]:
        wb = openpyxl.load_workbook(CACHE / fn, read_only=True, data_only=True)
        d = {}
        for sn in ["Accepted Fatalities", "Accepted Lost Time Claims"]:
            ws = wb[sn]
            rows = list(ws.iter_rows(values_only=True))
            total = None
            cats = []
            for r in rows:
                if r and len(r) > 2 and r[0] is not None and r[2] is not None:
                    label = str(r[0]).replace("\xa0", " ").strip()
                    tv = str(r[2]).replace(",", "").strip()
                    n = int(tv) if tv.isdigit() else None
                    if label == "Total":
                        total = n
                    elif label and n is not None and label not in ("Year", ""):
                        cats.append((label, n))
            d[sn] = {"total": total, "cats": cats}
        wb.close()
        assert d["Accepted Lost Time Claims"]["total"] == ltc[2025]["total"], (dim, d["Accepted Lost Time Claims"]["total"])
        assert d["Accepted Fatalities"]["total"] == fat[2025]["total"], (dim, d["Accepted Fatalities"]["total"])
        xlsx_cross[dim] = d

    # ---------- National trend metrics
    def trend_stats(d, first, last):
        ys = sorted(y for y in d if first <= y <= last)
        xs = list(range(first, last + 1))
        lv = [d[y]["total"] for y in ys]
        slope, a, r2 = ols_slope(xs, [math.log(v) for v in lv])
        peak_y = max(d, key=lambda y: d[y]["total"])
        trough_y = min(d, key=lambda y: d[y]["total"])
        return {
            "first_year": first, "first": d[first]["total"],
            "last_year": last, "last": d[last]["total"],
            "change_pct": round(pct_change(d[first]["total"], d[last]["total"]), 2),
            "log_slope_per_year": round(slope, 5),
            "annual_pct": round((math.exp(slope) - 1) * 100, 2),
            "r2": round(r2, 4),
            "peak_year": peak_y, "peak": d[peak_y]["total"],
            "trough_year": trough_y, "trough": d[trough_y]["total"],
        }

    ltc_st = trend_stats(ltc, 1982, 2025)
    fat_st = trend_stats(fat, 1993, 2025)
    # Common window 1993-2025
    ltc_common = trend_stats(ltc, 1993, 2025)

    # Fatal-to-LTC ratio (same-year, both accepted; LTC becoming fatality counted in both)
    ratio_by_year = {}
    for y in range(1993, 2026):
        ratio_by_year[y] = round(fat[y]["total"] / ltc[y]["total"] * 10000, 3)  # per 10,000 LTC
    corr_level = corr([math.log(ltc[y]["total"]) for y in range(1993, 2026)],
                      [math.log(fat[y]["total"]) for y in range(1993, 2026)])
    corr_yoy = corr([math.log(ltc[y]["total"] / ltc[y - 1]["total"]) for y in range(1994, 2026)],
                    [math.log(fat[y]["total"] / fat[y - 1]["total"]) for y in range(1994, 2026)])

    # ---------- Jurisdiction trends
    jur = {}
    for j, name in enumerate(JURS):
        l0, l1 = ltc[1982]["vals"][j], ltc[2025]["vals"][j]
        f0, f1 = fat[1993]["vals"][j], fat[2025]["vals"][j]
        item = {
            "ltc_1982": l0, "ltc_2025": l1,
            "ltc_change_pct": round(pct_change(l0, l1), 2) if l0 > 0 else None,
            "ltc_share_1982_pct": round(l0 / ltc[1982]["total"] * 100, 2),
            "ltc_share_2025_pct": round(l1 / ltc[2025]["total"] * 100, 2),
            "fat_1993": f0 if isinstance(f0, int) else "X",
            "fat_2025": f1 if isinstance(f1, int) else "X",
        }
        if isinstance(f0, int) and isinstance(f1, int):
            item["fat_change_pct"] = round(pct_change(f0, f1), 2)
            item["fat_change_abs"] = f1 - f0
        item["fat_to_ltc_per_10000_2025"] = round(f1 / l1 * 10000, 2) if isinstance(f1, int) else None
        if isinstance(f0, int):
            item["fat_to_ltc_per_10000_1993"] = round(f0 / l0 * 10000, 2) if l0 > 0 else None
        jur[name] = item
    n_ltc_down = sum(1 for n in JURS if jur[n]["ltc_change_pct"] is not None and jur[n]["ltc_change_pct"] < 0)
    n_ltc_valid = sum(1 for n in JURS if jur[n]["ltc_change_pct"] is not None)
    fat_pairs = [n for n in JURS if "fat_change_pct" in jur[n]]
    n_fat_up = sum(1 for n in fat_pairs if jur[n]["fat_change_pct"] > 0)

    # ---------- Year-over-year jumps & break points
    yoy = {}
    for y in range(1983, 2026):
        yoy[y] = round(pct_change(ltc[y - 1]["total"], ltc[y]["total"]), 2)
    top_jumps = sorted(yoy.items(), key=lambda kv: abs(kv[1]), reverse=True)[:8]

    def find_jur_jumps(d, first, last, threshold=20.0):
        out = []
        for j, name in enumerate(JURS):
            for y in range(first + 1, last + 1):
                a, b = d[y - 1]["vals"][j], d[y]["vals"][j]
                if isinstance(a, int) and isinstance(b, int) and a > 0:
                    ch = pct_change(a, b)
                    if abs(ch) >= threshold:
                        out.append({"jur": name, "year": y, "prev": a, "cur": b, "pct": round(ch, 2)})
        return sorted(out, key=lambda x: abs(x["pct"]), reverse=True)

    jur_jumps = find_jur_jumps(ltc, 1982, 2025, 20.0)
    jur_jumps_fat = find_jur_jumps(fat, 1993, 2025, 30.0)

    # Trend sensitivity to break points (national log-linear):
    # A) 1982-2025 full; B) 1982-2023 (exclude 2024-25); C) 1982-2025 with dummies ON2024 and QC2022 in jurisdiction totals
    xs = list(range(1982, 2026))
    ys = [math.log(ltc[y]["total"]) for y in xs]
    slope_full = ols_slope(xs, ys)[0]
    xs2 = list(range(1982, 2024))
    ys2 = [math.log(ltc[y]["total"]) for y in xs2]
    slope_to2023 = ols_slope(xs2, ys2)[0]
    # jurisdiction-adjusted impact: recompute total replacing ON2024 with average of ON2023 and ON2025 and QC2022 similarly
    def adj_total(y):
        tot = ltc[y]["total"]
        if y == 2024:
            on_i = JURS.index("ON")
            on_avg = (ltc[2023]["vals"][on_i] + ltc[2025]["vals"][on_i]) / 2
            tot = int(round(tot - ltc[2024]["vals"][on_i] + on_avg))
        if y == 2022:
            qc_i = JURS.index("QC")
            qc_avg = (ltc[2021]["vals"][qc_i] + ltc[2023]["vals"][qc_i]) / 2
            tot = int(round(tot - ltc[2022]["vals"][qc_i] + qc_avg))
        return tot
    adj_totals = {y: adj_total(y) for y in range(1982, 2026)}
    slope_adj = ols_slope(xs, [math.log(adj_totals[y]) for y in xs])[0]
    # sensitivity for fatalities: no obvious break; compare 1993-2019 vs 1993-2025
    fslope_full = ols_slope(list(range(1993, 2026)), [math.log(fat[y]["total"]) for y in range(1993, 2026)])[0]
    fslope_to2019 = ols_slope(list(range(1993, 2020)), [math.log(fat[y]["total"]) for y in range(1993, 2020)])[0]

    # ---------- Convergence across 12 jurisdictions
    sigma_by_year = {}
    pos_by_year = {}
    for y in range(1982, 2026):
        pos = [v for v in ltc[y]["vals"] if v > 0]
        pos_by_year[y] = len(pos)
        sigma_by_year[y] = round(st.stdev([math.log(v) for v in pos]), 3)
    sigma_early = round(st.mean([sigma_by_year[y] for y in (1982, 1983, 1984)]), 3)
    sigma_late = round(st.mean([sigma_by_year[y] for y in (2023, 2024, 2025)]), 3)
    zero_years = {str(y): [JURS[j] for j in range(12) if ltc[y]["vals"][j] == 0] for y in range(1982, 2026) if pos_by_year[y] < 12}
    beta_pts = [(math.log(ltc[1982]["vals"][j]), math.log(ltc[2025]["vals"][j] / ltc[1982]["vals"][j]))
                for j in range(12) if ltc[1982]["vals"][j] > 0]
    b_slope, b_a, b_r2 = ols_slope([p[0] for p in beta_pts], [p[1] for p in beta_pts])
    # fatalities beta: jurisdictions with numeric both ends
    fb_pts = [(math.log(fat[1993]["vals"][j]), math.log(fat[2025]["vals"][j] / fat[1993]["vals"][j]))
              for j in range(12) if isinstance(fat[1993]["vals"][j], int) and isinstance(fat[2025]["vals"][j], int)]
    fb_slope, fb_a, fb_r2 = ols_slope([p[0] for p in fb_pts], [p[1] for p in fb_pts])

    # Jurisdiction share dispersion (max share - min share, top3 concentration)
    share_1982 = sorted([v / ltc[1982]["total"] * 100 for v in ltc[1982]["vals"]], reverse=True)
    share_2025 = sorted([v / ltc[2025]["total"] * 100 for v in ltc[2025]["vals"]], reverse=True)
    top3_1982 = round(sum(share_1982[:3]), 1)
    top3_2025 = round(sum(share_2025[:3]), 1)

    # ---------- Fatalities X suppression
    x_by_jur = {}
    for j, name in enumerate(JURS):
        x_by_jur[name] = sum(1 for y in range(1993, 2026) if fat[y]["vals"][j] == "X")
    x_by_year = {y: sum(1 for v in fat[y]["vals"] if v == "X") for y in range(1993, 2026)}

    # ---------- Cross-source check: Tucker & Keefe 2026 Report Table 2 (2024, KSM-based) vs NWISP 2024 row
    tucker = CACHE / "2026ReportonWorkplaceFatalitiesandInjuriesApril27.pdf"
    tucker_diff = {}
    if tucker.exists():
        td = pymupdf.open(tucker)
        tt = td[15].get_text()
        assert "Table 2" in tt and "267,199" in tt
        # 读取 Tucker 表 2 的 13 行（10 省 + 2 地区 + Total），列取第一列失时伤害数
        tucker_pairs = {
            "Alberta": "AB", "British Columbia": "BC", "Manitoba": "MB", "New Brunswick": "NB",
            "Newfoundland and Labrador": "NL", "Nova Scotia": "NS", "NWT/Nunavut": "NT/NU",
            "Ontario": "ON", "Prince Edward Island": "PE", "Quebec": "QC", "Saskatchewan": "SK",
            "Yukon*": "YT",
        }
        lines = [l.strip() for l in tt.split("\n") if l.strip()]
        tucker_ltc = {}
        for k, name in enumerate(lines):
            if name in tucker_pairs:
                nxt = lines[k + 1].replace(",", "")
                if nxt.isdigit():
                    tucker_ltc[tucker_pairs[name]] = int(nxt)
                elif nxt == "-":
                    tucker_ltc[tucker_pairs[name]] = None
        assert len(tucker_ltc) == 12, tucker_ltc
        for j, jn in enumerate(JURS):
            tv = tucker_ltc.get(jn)
            nv = ltc[2024]["vals"][j]
            if tv != nv:
                tucker_diff[jn] = {"tucker_ksm_2024": tv, "nwisp_2024": nv,
                                   "ratio": round(nv / tv, 4) if tv else None}
        tucker_total = 267199
        nwisp_total = ltc[2024]["total"]
        tucker_diff["_total"] = {"tucker_ksm_2024": tucker_total, "nwisp_2024": nwisp_total,
                                 "difference": nwisp_total - tucker_total}
        # 死亡：Tucker 2024 injury 381 + disease 661 = 1,042，NWISP 2024 = 1,046，差 4 = YT 4
        fat2024 = fat[2024]["vals"]
        fat2024_exyt = sum(v for v in fat2024 if isinstance(v, int)) - (
            fat2024[JURS.index("YT")] if isinstance(fat2024[JURS.index("YT")], int) else 0)
        tucker_diff["_fat_2024"] = {
            "tucker_injury_plus_disease": 1042, "nwisp_2024": fat[2024]["total"],
            "nwisp_2024_excluding_YT": fat2024_exyt, "YT_2024": fat2024[JURS.index("YT")],
            "note": "Tucker 表 2 的 12 个辖区死亡合计与 KSM 2024 一致，差 4 例恰为 NWISP 单列的 YT 2024=4",
        }
        td.close()

    # ---------- 2025 cross-section summary (from Excel)
    cross_summary = {}
    for dim, d in xlsx_cross.items():
        f = d["Accepted Fatalities"]["cats"]
        l = d["Accepted Lost Time Claims"]["cats"]
        ftotal = d["Accepted Fatalities"]["total"]
        ltotal = d["Accepted Lost Time Claims"]["total"]
        top_f = sorted(f, key=lambda kv: kv[1], reverse=True)[:5]
        top_l = sorted(l, key=lambda kv: kv[1], reverse=True)[:5]
        merged = {}
        for name, n in f:
            merged.setdefault(name, {"f": 0, "l": 0})["f"] = n
        for name, n in l:
            merged.setdefault(name, {"f": 0, "l": 0})["l"] = n
        # categories present in both lists (match by exact label; labels are from same naming for event/industry but age has different spacing)
        pairs = []
        for name, v in merged.items():
            if v["f"] > 0 and v["l"] > 0:
                pairs.append((name, v["f"], v["l"], round(v["f"] / (v["f"] + v["l"]) * 100, 3)))
        pairs.sort(key=lambda t: t[3], reverse=True)
        cross_summary[dim] = {
            "fat_total": ftotal, "ltc_total": ltotal,
            "top5_fatal": [{"label": k, "n": n, "share_pct": round(n / ftotal * 100, 2)} for k, n in top_f],
            "top5_ltc": [{"label": k, "n": n, "share_pct": round(n / ltotal * 100, 2)} for k, n in top_l],
            "top5_fatality_share_both": [{"label": k, "f": a, "l": b, "pct": p} for k, a, b, p in pairs[:5]],
        }

    out = {
        "meta": {
            "source_pdf": "National-Work-Injury-Disease-and-Fatality-Statistics-2023-2025.pdf",
            "pdf_pages": doc.page_count,
            "table1_pages": [24, 25], "table22_pages": [295, 296],
            "jurisdictions": JURS,
            "ltc_years": "1982-2025", "fat_years": "1993-2025",
            "ltc_x_cells": 0, "fat_x_cells": fat_x_cells,
            "x_by_jur": x_by_jur, "x_by_year": x_by_year,
        },
        "ltc": {str(y): ltc[y] for y in sorted(ltc)},
        "fat": {str(y): fat[y] for y in sorted(fat)},
        "national": {
            "ltc_1982_2025": ltc_st, "ltc_1993_2025": ltc_common, "fat_1993_2025": fat_st,
            "fat_to_ltc_per_10000_1993": ratio_by_year[1993],
            "fat_to_ltc_per_10000_2025": ratio_by_year[2025],
            "fat_to_ltc_per_10000_peak": max(ratio_by_year.items(), key=lambda kv: kv[1]),
            "corr_log_levels_1993_2025": round(corr_level, 3),
            "corr_log_yoy_1994_2025": round(corr_yoy, 3),
        },
        "jurisdiction": jur,
        "n_ltc_down_1982_2025": n_ltc_down,
        "n_ltc_valid_1982_2025": n_ltc_valid,
        "n_fat_up_numeric_pairs": n_fat_up,
        "fat_numeric_pairs": fat_pairs,
        "yoy_national": {str(k): v for k, v in yoy.items()},
        "top_jumps_national": [{"year": k, "pct": v} for k, v in top_jumps],
        "jur_jumps_ltc_20pct": jur_jumps,
        "jur_jumps_fat_30pct": jur_jumps_fat,
        "break_sensitivity": {
            "on2024": {"prev": ltc[2023]["vals"][JURS.index("ON")], "cur": ltc[2024]["vals"][JURS.index("ON")],
                       "pct": round(pct_change(ltc[2023]["vals"][JURS.index("ON")], ltc[2024]["vals"][JURS.index("ON")]), 2)},
            "qc2022": {"prev": ltc[2021]["vals"][JURS.index("QC")], "cur": ltc[2022]["vals"][JURS.index("QC")],
                       "pct": round(pct_change(ltc[2021]["vals"][JURS.index("QC")], ltc[2022]["vals"][JURS.index("QC")]), 2)},
            "ltc_slope_full": round(slope_full, 5),
            "ltc_slope_to2023": round(slope_to2023, 5),
            "ltc_slope_adj_breaks": round(slope_adj, 5),
            "ltc_annual_pct_full": round((math.exp(slope_full) - 1) * 100, 2),
            "ltc_annual_pct_to2023": round((math.exp(slope_to2023) - 1) * 100, 2),
            "ltc_annual_pct_adj": round((math.exp(slope_adj) - 1) * 100, 2),
            "adj_total_2022": adj_totals[2022], "adj_total_2024": adj_totals[2024],
            "fat_slope_full": round(fslope_full, 5),
            "fat_slope_to2019": round(fslope_to2019, 5),
            "fat_annual_pct_full": round((math.exp(fslope_full) - 1) * 100, 2),
            "fat_annual_pct_to2019": round((math.exp(fslope_to2019) - 1) * 100, 2),
        },
        "convergence": {
            "sigma_ln_ltc_1982_84_mean": sigma_early,
            "sigma_ln_ltc_2023_25_mean": sigma_late,
            "zero_ltc_years": zero_years,
            "beta_slope": round(b_slope, 4), "beta_r2": round(b_r2, 4), "beta_n": len(beta_pts),
            "fat_beta_slope": round(fb_slope, 4), "fat_beta_r2": round(fb_r2, 4),
            "fat_beta_n": len(fb_pts),
            "ltc_top3_share_1982": top3_1982, "ltc_top3_share_2025": top3_2025,
        },
        "cross_2025": cross_summary,
        "cross_source_tucker_2026": tucker_diff,
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---------- stdout summary
    print("LTC parsed years", len(ltc), ltc[1982]["total"], ltc[2025]["total"], "sumcheck OK")
    print("FAT parsed years", len(fat), fat[1993]["total"], fat[2025]["total"], "X cells", fat_x_cells)
    print("National LTC:", ltc_st)
    print("National LTC 1993-2025:", ltc_common)
    print("National FAT:", fat_st)
    print("ratio per 10k LTC 1993/2025:", ratio_by_year[1993], ratio_by_year[2025], "peak", max(ratio_by_year.items(), key=lambda kv: kv[1]))
    print("corr levels", round(corr_level, 3), "corr yoy", round(corr_yoy, 3))
    print("LTC down jurisdictions", n_ltc_down, "/", n_ltc_valid, "valid of 12; FAT up (numeric pairs)", n_fat_up, "/", len(fat_pairs))
    for n in JURS:
        print("  ", n, jur[n])
    print("top national jumps", top_jumps)
    print("jur jumps LTC>=20%:", jur_jumps[:10])
    print("break sens:", out["break_sensitivity"])
    print("convergence:", out["convergence"])
    for dim, s in cross_summary.items():
        print("CROSS", dim, "F top", [(x['label'][:32], x['n'], x['share_pct']) for x in s['top5_fatal']])
        print("           L top", [(x['label'][:32], x['n'], x['share_pct']) for x in s['top5_ltc']])
        print("           ratio top", [(x['label'][:40], x['pct']) for x in s['top5_fatality_share_both']])
    print("WROTE", OUT, OUT.stat().st_size)


if __name__ == "__main__":
    main()
