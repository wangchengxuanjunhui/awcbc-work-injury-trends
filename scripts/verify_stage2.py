# -*- coding: utf-8 -*-
"""round-015 候选 3 阶段 2 独立核验：直接从阶段 1 _cache 原始 PDF/XLSX 重新解析并复算，
与 results_stage2.json 逐项断言比对，输出 verify_stage2_result.json。"""
import csv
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
S1 = ROOT / "阶段1-AWCBC索赔死亡趋势"
CACHE = S1 / "_cache"
S2 = ROOT / "阶段2-AWCBC索赔死亡趋势"
JURS = ["NL", "PE", "NS", "NB", "QC", "ON", "MB", "SK", "AB", "BC", "NT/NU", "YT"]
TUCKER_NAME = {
    "Alberta": "AB", "British Columbia": "BC", "Manitoba": "MB", "New Brunswick": "NB",
    "Newfoundland and Labrador": "NL", "Nova Scotia": "NS", "NWT/Nunavut": "NT/NU",
    "Ontario": "ON", "Prince Edward Island": "PE", "Quebec": "QC", "Saskatchewan": "SK",
    "Yukon*": "YT",
}

checks = []


def chk(name, got, expected, tol=0.0):
    ok = False
    if isinstance(expected, float) or isinstance(got, float):
        try:
            ok = abs(float(got) - float(expected)) <= (tol if tol else 1e-9)
        except Exception:
            ok = False
    else:
        ok = got == expected
    checks.append({"name": name, "got": got, "expected": expected, "pass": bool(ok)})
    return ok


def ols(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    b = sxy / sxx
    a = my - b * mx
    sst = sum((y - my) ** 2 for y in ys)
    ssr = sum((y - (a + b * x)) ** 2 for x, y in zip(xs, ys))
    return b, a, (1 - ssr / sst if sst > 0 else float("nan"))


def pearson(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den > 0 else float("nan")


def parse_pdf_table(doc, pages):
    """独立解析 AWCBC 双语表：year total v1..v12 total year。"""
    out = {}
    for pi in pages:
        lines = [l.strip() for l in doc[pi].get_text().split("\n") if l.strip()]
        k = 0
        while k < len(lines):
            if re.fullmatch(r"(19|20)\d{2}", lines[k]) and k + 15 < len(lines):
                yr = int(lines[k])
                try:
                    tot = int(lines[k + 1].replace(",", ""))
                    vals = []
                    for t in lines[k + 2:k + 14]:
                        vals.append("X" if t == "X" else int(t.replace(",", "")))
                    tot2 = int(lines[k + 14].replace(",", ""))
                    yr2 = int(lines[k + 15])
                except ValueError:
                    k += 1
                    continue
                if tot == tot2 and yr2 == yr and yr not in out:
                    out[yr] = {"total": tot, "vals": vals}
                k += 16
            else:
                k += 1
    return out


def stack_raw():
    """独立解析 2025 年四个 xlsx 的两个 sheet。"""
    out = {}
    for dim, fn in [
        ("age", "Lost-Time-Claims-and-Fatalities-2025-by-Age.xlsx"),
        ("event", "Lost-Time-Claims-and-Fatalities-2025-by-Event.xlsx"),
        ("industry", "Lost-Time-Claims-and-Fatalities-2025-by-Industry.xlsx"),
        ("occupation", "Lost-Time-Claims-and-Fatalities-2025-by-Occupation.xlsx"),
    ]:
        wb = openpyxl.load_workbook(CACHE / fn, read_only=True, data_only=True)
        d = {}
        for key, sn in [("fat", "Accepted Fatalities"), ("ltc", "Accepted Lost Time Claims")]:
            ws = wb[sn]
            vals = {}
            total = None
            started = False
            for r in ws.iter_rows(values_only=True):
                if not r or len(r) < 3 or r[0] is None:
                    continue
                lab = re.sub(r"\s+", " ", str(r[0]).replace("\xa0", " ").strip())
                if not started:
                    if str(r[2]).strip() == "Total" and lab in ("Age", "Event", "Industry", "Occupation"):
                        started = True
                    continue
                raw = "" if r[2] is None else str(r[2]).replace(",", "").strip()
                if lab == "Total":
                    total = int(raw) if raw.isdigit() else None
                elif raw == "X":
                    vals[lab] = None
                elif raw.isdigit():
                    vals[lab] = int(raw)
            d[key] = vals
            d[key + "_total"] = total
        wb.close()
        out[dim] = d
    return out


def main():
    res = json.loads((S2 / "results_stage2.json").read_text(encoding="utf-8"))
    stage1 = json.loads((S1 / "stage1_awcbc_check.json").read_text(encoding="utf-8"))

    doc = pymupdf.open(CACHE / "National-Work-Injury-Disease-and-Fatality-Statistics-2023-2025.pdf")
    ltc = parse_pdf_table(doc, [23, 24])
    fat = parse_pdf_table(doc, [294, 295])
    doc.close()

    # ---------- A 数据完整性
    chk("A01_ltc_years_44", len(ltc), 44)
    chk("A02_ltc_first_1982", min(ltc), 1982)
    chk("A03_ltc_last_2025", max(ltc), 2025)
    chk("A04_fat_years_33", len(fat), 33)
    chk("A05_fat_first_1993", min(fat), 1993)
    chk("A06_fat_last_2025", max(fat), 2025)
    chk("A07_ltc_sums_all", all(sum(r["vals"]) == r["total"] for r in ltc.values()), True)
    chk("A08_ltc_no_x", all(isinstance(v, int) for r in ltc.values() for v in r["vals"]), True)
    vis_ok = True
    x_total = 0
    x_by_jur = {c: 0 for c in JURS}
    for r in fat.values():
        vis = sum(v for v in r["vals"] if isinstance(v, int))
        nx = sum(1 for v in r["vals"] if v == "X")
        x_total += nx
        if not (vis <= r["total"] <= vis + 3 * nx):
            vis_ok = False
        for j, v in enumerate(r["vals"]):
            if v == "X":
                x_by_jur[JURS[j]] += 1
    chk("A09_fat_total_bounds_all", vis_ok, True)
    chk("A10_fat_x_total_55", x_total, 55)
    chk("A11_fat_x_PE_21", x_by_jur["PE"], 21)
    chk("A12_fat_x_YT_25", x_by_jur["YT"], 25)
    chk("A13_fat_x_NTNU_9", x_by_jur["NT/NU"], 9)
    chk("A14_fat_x_others_0", [x_by_jur[c] for c in JURS if c not in ("PE", "YT", "NT/NU")], [0] * 9)
    chk("A15_ltc_2025_total", ltc[2025]["total"], 273076)
    chk("A16_fat_2025_total", fat[2025]["total"], 970)
    chk("A17_zero_ltc_cells_9", sum(1 for y in ltc for v in ltc[y]["vals"] if v == 0), 9)
    chk("A18_zero_ltc_all_YT_1982_1990",
        [y for y in range(1982, 1991) if ltc[y]["vals"][JURS.index("YT")] == 0], list(range(1982, 1991)))
    chk("A19_zero_ltc_only_YT",
        all(j == JURS.index("YT") for y in ltc for j, v in enumerate(ltc[y]["vals"]) if v == 0), True)

    ltc_tot = {y: ltc[y]["total"] for y in ltc}
    fat_tot = {y: fat[y]["total"] for y in fat}

    # ---------- B 全国趋势
    def metrics(tot, y0, y1):
        xs = list(range(y0, y1 + 1))
        ys = [tot[y] for y in xs]
        b, a, r2 = ols(xs, [math.log(v) for v in ys])
        return {
            "first": tot[y0], "last": tot[y1],
            "change_pct": round((tot[y1] - tot[y0]) / tot[y0] * 100, 2),
            "slope": round(b, 5), "annual_pct": round((math.exp(b) - 1) * 100, 2),
            "r2": round(r2, 4),
            "peak_year": max(xs, key=lambda y: tot[y]),
            "peak": max(ys),
            "trough_year": min(xs, key=lambda y: tot[y]),
            "trough": min(ys),
        }

    n = res["national"]
    m = metrics(ltc_tot, 1982, 2025)
    chk("B01_ltc82_first", n["ltc_1982_2025"]["first"], m["first"])
    chk("B02_ltc82_last", n["ltc_1982_2025"]["last"], m["last"])
    chk("B03_ltc82_change", n["ltc_1982_2025"]["change_pct"], m["change_pct"])
    chk("B04_ltc82_annual", n["ltc_1982_2025"]["annual_pct"], m["annual_pct"])
    chk("B05_ltc82_r2", n["ltc_1982_2025"]["r2"], m["r2"])
    chk("B06_ltc82_peak_year", n["ltc_1982_2025"]["peak_year"], m["peak_year"])
    chk("B07_ltc82_peak", n["ltc_1982_2025"]["peak"], m["peak"])
    chk("B08_ltc82_trough_year", n["ltc_1982_2025"]["trough_year"], m["trough_year"])
    chk("B09_ltc82_trough", n["ltc_1982_2025"]["trough"], m["trough"])

    m93 = metrics(ltc_tot, 1993, 2025)
    chk("B10_ltc93_change", n["ltc_1993_2025"]["change_pct"], m93["change_pct"])
    chk("B11_ltc93_annual", n["ltc_1993_2025"]["annual_pct"], m93["annual_pct"])
    chk("B12_ltc93_r2", n["ltc_1993_2025"]["r2"], m93["r2"])

    mf = metrics(fat_tot, 1993, 2025)
    chk("B13_fat93_first", n["fat_1993_2025"]["first"], mf["first"])
    chk("B14_fat93_last", n["fat_1993_2025"]["last"], mf["last"])
    chk("B15_fat93_change", n["fat_1993_2025"]["change_pct"], mf["change_pct"])
    chk("B16_fat93_annual", n["fat_1993_2025"]["annual_pct"], mf["annual_pct"])
    chk("B17_fat93_r2", n["fat_1993_2025"]["r2"], mf["r2"])
    chk("B18_fat93_peak_year", n["fat_1993_2025"]["peak_year"], mf["peak_year"])
    chk("B19_fat93_peak", n["fat_1993_2025"]["peak"], mf["peak"])
    chk("B20_fat93_trough_year", n["fat_1993_2025"]["trough_year"], mf["trough_year"])
    chk("B21_fat93_trough", n["fat_1993_2025"]["trough"], mf["trough"])

    # 与阶段 1 交叉一致
    chk("B22_stage1_ltc_annual", m["annual_pct"], stage1["national"]["ltc_1982_2025"]["annual_pct"])
    chk("B23_stage1_fat_annual", mf["annual_pct"], stage1["national"]["fat_1993_2025"]["annual_pct"])
    chk("B24_stage1_ltc_change", m["change_pct"], stage1["national"]["ltc_1982_2025"]["change_pct"])
    chk("B25_stage1_fat_change", mf["change_pct"], stage1["national"]["fat_1993_2025"]["change_pct"])

    ratio93 = round(fat_tot[1993] / ltc_tot[1993] * 10000, 3)
    ratio25 = round(fat_tot[2025] / ltc_tot[2025] * 10000, 3)
    ratios = {y: round(fat_tot[y] / ltc_tot[y] * 10000, 3) for y in range(1993, 2026)}
    chk("B26_ratio_1993", n["ratio_per_10000_ltc"]["1993"], ratio93)
    chk("B27_ratio_1993_value", ratio93, 17.842)
    chk("B28_ratio_2025", n["ratio_per_10000_ltc"]["2025"], ratio25)
    chk("B29_ratio_2025_value", ratio25, 35.521)
    ry = max(ratios, key=lambda y: ratios[y])
    chk("B30_ratio_peak_year", n["ratio_per_10000_ltc"]["peak"]["year"], ry)
    chk("B31_ratio_peak_year_2010", ry, 2010)
    chk("B32_ratio_peak_value", n["ratio_per_10000_ltc"]["peak"]["value"], ratios[ry])
    chk("B33_ratio_2024_pub", n["ratio_per_10000_ltc"]["2024_published"], ratios[2024])
    chk("B34_ratio_2024_ksm", n["ratio_per_10000_ltc"]["2024_ksm_corrected"], round(1042 / 267199 * 10000, 3))
    cl = pearson([math.log(ltc_tot[y]) for y in range(1993, 2026)], [math.log(fat_tot[y]) for y in range(1993, 2026)])
    cy = pearson([math.log(ltc_tot[y] / ltc_tot[y - 1]) for y in range(1994, 2026)],
                 [math.log(fat_tot[y] / fat_tot[y - 1]) for y in range(1994, 2026)])
    chk("B35_corr_levels", n["corr_log_levels_1993_2025"], round(cl, 3))
    chk("B36_corr_yoy", n["corr_log_yoy_1994_2025"], round(cy, 3))

    # ---------- C 敏感性
    def ann(series, y0, y1):
        xs = list(range(y0, y1 + 1))
        b, _, r2 = ols(xs, [math.log(series[y]) for y in xs])
        return round((math.exp(b) - 1) * 100, 2)
    qc_adj = dict(ltc_tot)
    qc_adj[2022] = round(ltc_tot[2022] - ltc[2022]["vals"][JURS.index("QC")] + (ltc[2021]["vals"][JURS.index("QC")] + ltc[2023]["vals"][JURS.index("QC")]) / 2)
    on_adj = dict(ltc_tot)
    on_adj[2024] = round(ltc_tot[2024] - ltc[2024]["vals"][JURS.index("ON")] + (ltc[2023]["vals"][JURS.index("ON")] + ltc[2025]["vals"][JURS.index("ON")]) / 2)
    both_adj = dict(qc_adj)
    both_adj[2024] = on_adj[2024]
    ksm_s = dict(ltc_tot); ksm_s[2024] = 267199
    ksm_qc = dict(ksm_s); ksm_qc[2022] = qc_adj[2022]
    sens = n["sensitivity_ltc"]
    chk("C01_sens_full", sens["published_1982_2025"]["annual_pct"], ann(ltc_tot, 1982, 2025))
    chk("C02_sens_to2023", sens["published_1982_2023"]["annual_pct"], ann(ltc_tot, 1982, 2023))
    chk("C03_sens_ksm2024", sens["ksm2024_1982_2025"]["annual_pct"], ann(ksm_s, 1982, 2025))
    chk("C04_sens_qc2022adj", sens["qc2022_adj_1982_2025"]["annual_pct"], ann(qc_adj, 1982, 2025))
    chk("C05_sens_on2024adj", sens["on2024_adj_1982_2025"]["annual_pct"], ann(on_adj, 1982, 2025))
    chk("C06_sens_breaks_adj", sens["breaks_adj_1982_2025"]["annual_pct"], ann(both_adj, 1982, 2025))
    chk("C07_sens_ksm_qc_adj", sens["ksm2024_qc2022_adj_1982_2025"]["annual_pct"], ann(ksm_qc, 1982, 2025))
    chk("C08_sens_1993_2025", sens["published_1993_2025"]["annual_pct"], ann(ltc_tot, 1993, 2025))
    chk("C09_sens_1993_2023", sens["published_1993_2023"]["annual_pct"], ann(ltc_tot, 1993, 2023))
    sf = n["sensitivity_fat"]
    chk("C10_fat_sens_full", sf["published_1993_2025"]["annual_pct"], ann(fat_tot, 1993, 2025))
    chk("C11_fat_sens_2019", sf["published_1993_2019"]["annual_pct"], ann(fat_tot, 1993, 2019))
    chk("C12_fat_sens_2023", sf["published_1993_2023"]["annual_pct"], ann(fat_tot, 1993, 2023))
    fksm = dict(fat_tot); fksm[2024] = 1042
    chk("C13_fat_sens_ksm", sf["ksm2024_1993_2025"]["annual_pct"], ann(fksm, 1993, 2025))
    # 敏感性方向一致性：全期失时索赔年降幅落在 -2.05 至 -2.24 之间
    all_ann = [sens[k]["annual_pct"] for k in sens if "1982_2025" in k]
    chk("C14_ltc_sens_range", (min(all_ann) >= -2.24 and max(all_ann) <= -2.05), True)

    # ---------- D 辖区
    J = res["jurisdiction"]
    for code in JURS:
        j = JURS.index(code)
        chk(f"D_{code}_ltc82", J[code]["ltc_1982"], ltc[1982]["vals"][j])
        chk(f"D_{code}_ltc93", J[code]["ltc_1993"], ltc[1993]["vals"][j])
        chk(f"D_{code}_ltc25", J[code]["ltc_2025"], ltc[2025]["vals"][j])
        f0, f1 = fat[1993]["vals"][j], fat[2025]["vals"][j]
        chk(f"D_{code}_fat93", J[code]["fat_1993"], None if f0 == "X" else f0)
        chk(f"D_{code}_fat25", J[code]["fat_2025"], None if f1 == "X" else f1)
        if isinstance(f0, int) and isinstance(f1, int):
            chk(f"D_{code}_fat_change", J[code]["fat_change_pct_1993_2025"], round((f1 - f0) / f0 * 100, 2))
        if ltc[1982]["vals"][j] > 0:
            chk(f"D_{code}_ltc_change", J[code]["ltc_change_pct_1982_2025"],
                round((ltc[2025]["vals"][j] - ltc[1982]["vals"][j]) / ltc[1982]["vals"][j] * 100, 2))
    jc = res["jurisdiction_counts"]
    chk("D01_ltc_declined_11", jc["n_ltc_declined"], 11)
    chk("D02_ltc_defined_11", jc["n_ltc_change_defined"], 11)
    chk("D03_fat_defined_10", jc["n_fat_change_defined"], 10)
    chk("D04_fat_up_5", jc["n_fat_up"], 5)
    chk("D05_fat_up_codes", sorted(jc["fat_up_codes"]), sorted(["NL", "QC", "ON", "AB", "BC"]))
    chk("D06_fat_down_codes", sorted(jc["fat_down_codes"]), sorted(["NS", "NB", "MB", "SK", "NT/NU"]))
    chk("D07_rate2025_min", jc["fat_per_10000_ltc_2025_min"], {"jurisdiction": "MB", "value": round(fat[2025]["vals"][JURS.index("MB")] / ltc[2025]["vals"][JURS.index("MB")] * 10000, 2)})
    chk("D08_rate2025_max", jc["fat_per_10000_ltc_2025_max"], {"jurisdiction": "PE", "value": round(fat[2025]["vals"][JURS.index("PE")] / ltc[2025]["vals"][JURS.index("PE")] * 10000, 2)})

    # ---------- E KSM 2024 独立解析 Tucker 表 2
    tdoc = pymupdf.open(CACHE / "2026ReportonWorkplaceFatalitiesandInjuriesApril27.pdf")
    tlines = [l.strip() for l in tdoc[15].get_text().split("\n") if l.strip()]
    tdoc.close()
    tuck = {}
    i = 0
    while i < len(tlines):
        if tlines[i] in TUCKER_NAME:
            code = TUCKER_NAME[tlines[i]]
            vals = []
            for t in tlines[i + 1:i + 4]:
                t2 = t.replace(",", "")
                vals.append(int(t2) if t2.isdigit() else None)
            tuck[code] = vals
            i += 4
        else:
            i += 1
    chk("E01_tucker_12_rows", len(tuck), 12)
    chk("E02_tucker_total_ltc", sum(v[0] for v in tuck.values() if v[0]), 267199)
    chk("E03_tucker_injury", sum(v[1] for v in tuck.values() if v[1]), 381)
    chk("E04_tucker_disease", sum(v[2] for v in tuck.values() if v[2]), 661)
    ksm_cross = res["breaks"]["ksm_cross_source"]
    chk("E05_ksm_identical_9", ksm_cross["n_jurisdictions_identical"], 9)
    chk("E06_ksm_diff_codes", sorted(x["jurisdiction"] for x in ksm_cross["differing_with_ksm"]), ["NL", "ON"])
    chk("E07_ksm_ON_ratio", round(ltc[2024]["vals"][JURS.index("ON")] / tuck["ON"][0], 4), 2.0)
    chk("E08_ksm_NL_ratio", round(ltc[2024]["vals"][JURS.index("NL")] / tuck["NL"][0], 4), 2.0)
    chk("E09_ksm_diff_sum", ksm_cross["sum_of_differing_differences"], 75515)
    chk("E10_ksm_national_diff", ksm_cross["national_difference"], 75515)
    chk("E11_ksm_fat_diff", ksm_cross["fatalities_difference"], 4)
    chk("E12_ksm_yt_fat_2024", ksm_cross["yt_2024_fatalities"], fat[2024]["vals"][JURS.index("YT")])
    chk("E13_ksm_not_in_ksm_yt", [x["jurisdiction"] for x in ksm_cross["not_in_ksm"]], ["YT"])
    for code in JURS:
        if tuck[code][0] is not None:
            chk(f"E_{code}_ksm24", J[code]["ksm_2024_ltc"], tuck[code][0])

    # ---------- F 断点
    an = res["breaks"]["anomalies_2022_2024"]
    for key, code, yr in [("QC_2022", "QC", 2022), ("ON_2024", "ON", 2024), ("NL_2024", "NL", 2024), ("YT_2024", "YT", 2024)]:
        j = JURS.index(code)
        prev, cur, nxt = ltc[yr - 1]["vals"][j], ltc[yr]["vals"][j], ltc[yr + 1]["vals"][j]
        chk(f"F_{key}_prev", an[key]["prev_year_value"], prev)
        chk(f"F_{key}_cur", an[key]["value"], cur)
        chk(f"F_{key}_next", an[key]["next_year_value"], nxt)
        chk(f"F_{key}_pct_prev", an[key]["pct_vs_prev"], round((cur - prev) / prev * 100, 2))
        chk(f"F_{key}_pct_next", an[key]["pct_vs_next"], round((cur - nxt) / nxt * 100, 2))
    top8 = res["breaks"]["national_yoy_ltc_top8"]
    chk("F_nat_jump_2022", next(x["pct"] for x in top8 if x["year"] == 2022), round((ltc[2022]["total"] - ltc[2021]["total"]) / ltc[2021]["total"] * 100, 2))
    chk("F_nat_jump_2024", next(x["pct"] for x in top8 if x["year"] == 2024), round((ltc[2024]["total"] - ltc[2023]["total"]) / ltc[2023]["total"] * 100, 2))
    chk("F_nat_jump_2023", next(x["pct"] for x in top8 if x["year"] == 2023), round((ltc[2023]["total"] - ltc[2022]["total"]) / ltc[2022]["total"] * 100, 2))
    chk("F_nat_jump_2025", next(x["pct"] for x in top8 if x["year"] == 2025), round((ltc[2025]["total"] - ltc[2024]["total"]) / ltc[2024]["total"] * 100, 2))
    chk("F_jur_jump_count_ge20", len(res["breaks"]["jur_ltc_jumps_ge20"]) >= 4, True)

    # ---------- G 收敛
    cv = res["convergence"]
    sig = {}
    for y in range(1982, 2026):
        pos = [ltc[y]["vals"][j] for j in range(12) if ltc[y]["vals"][j] > 0]
        sig[y] = round(st.stdev([math.log(v) for v in pos]), 3)
    chk("G01_sigma_early", cv["sigma_ln_ltc_early_1982_84_mean"], round(st.mean([sig[1982], sig[1983], sig[1984]]), 3))
    chk("G02_sigma_late", cv["sigma_ln_ltc_late_2023_25_mean"], round(st.mean([sig[2023], sig[2024], sig[2025]]), 3))
    chk("G03_sigma_early_value", cv["sigma_ln_ltc_early_1982_84_mean"], 1.626)
    chk("G04_sigma_late_value", cv["sigma_ln_ltc_late_2023_25_mean"], 1.811)
    chk("G05_sigma_2024", cv["sigma_2024_published"], sig[2024])
    # 剔除 YT
    sig_ex = {}
    for y in range(1982, 2026):
        vals = [ltc[y]["vals"][j] for j, c in enumerate(JURS) if c != "YT"]
        sig_ex[y] = round(st.stdev([math.log(v) for v in vals]), 3)
    chk("G06_sigma_ex_early", cv["sigma_ln_ltc_excl_yt_early_mean"], round(st.mean([sig_ex[1982], sig_ex[1983], sig_ex[1984]]), 3))
    chk("G07_sigma_ex_late", cv["sigma_ln_ltc_excl_yt_late_mean"], round(st.mean([sig_ex[2023], sig_ex[2024], sig_ex[2025]]), 3))
    kvals2 = []
    for c in JURS:
        if c == "YT":
            continue
        if c == "ON":
            kvals2.append(tuck["ON"][0])
        elif c == "NL":
            kvals2.append(tuck["NL"][0])
        else:
            kvals2.append(ltc[2024]["vals"][JURS.index(c)])
    chk("G08_sigma_2024_ex_ksm", cv["sigma_2024_excl_yt_ksm_corrected"], round(st.stdev([math.log(v) for v in kvals2]), 3))
    chk("G09_sigma_late_ex_ksm", cv["sigma_ln_ltc_excl_yt_late_mean_ksm2024"], round((sig_ex[2023] + round(st.stdev([math.log(v) for v in kvals2]), 3) + sig_ex[2025]) / 3, 3))
    # beta
    pts = [(math.log(ltc[1982]["vals"][j]), math.log(ltc[2025]["vals"][j] / ltc[1982]["vals"][j]))
           for j in range(12) if ltc[1982]["vals"][j] > 0]
    b, _, r2 = ols([p[0] for p in pts], [p[1] for p in pts])
    chk("G10_beta_ltc_slope", cv["beta_ltc_1982_2025"]["slope"], round(b, 4))
    chk("G11_beta_ltc_r2", cv["beta_ltc_1982_2025"]["r2"], round(r2, 4))
    chk("G12_beta_ltc_n11", cv["beta_ltc_1982_2025"]["n"], 11)
    pts2 = [(math.log(ltc[1982]["vals"][j]), math.log(ltc[2023]["vals"][j] / ltc[1982]["vals"][j]))
            for j in range(12) if ltc[1982]["vals"][j] > 0]
    b2, _, r22 = ols([p[0] for p in pts2], [p[1] for p in pts2])
    chk("G13_beta_ltc_2023_slope", cv["beta_ltc_1982_2023"]["slope"], round(b2, 4))
    chk("G14_beta_ltc_2023_r2", cv["beta_ltc_1982_2023"]["r2"], round(r22, 4))
    pts3 = []
    for j in range(12):
        f0, f1 = fat[1993]["vals"][j], fat[2025]["vals"][j]
        if isinstance(f0, int) and isinstance(f1, int) and f0 > 0:
            pts3.append((math.log(f0), math.log(f1 / f0)))
    b3, _, r23 = ols([p[0] for p in pts3], [p[1] for p in pts3])
    chk("G15_beta_fat_slope", cv["beta_fat_1993_2025"]["slope"], round(b3, 4))
    chk("G16_beta_fat_r2", cv["beta_fat_1993_2025"]["r2"], round(r23, 4))
    chk("G17_beta_fat_n10", cv["beta_fat_1993_2025"]["n"], 10)
    s82 = sorted([v / ltc[1982]["total"] for v in ltc[1982]["vals"]], reverse=True)
    s25 = sorted([v / ltc[2025]["total"] for v in ltc[2025]["vals"]], reverse=True)
    chk("G18_top3_1982", cv["top3_share_ltc_1982_pct"], round(sum(s82[:3]) * 100, 1))
    chk("G19_top3_2025", cv["top3_share_ltc_2025_pct"], round(sum(s25[:3]) * 100, 1))
    chk("G20_top3_1982_value", cv["top3_share_ltc_1982_pct"], 76.8)
    chk("G21_top3_2025_value", cv["top3_share_ltc_2025_pct"], 76.1)
    chk("G22_hhi_1982", cv["hhi_ltc_1982"], round(sum(s * s for s in s82), 4))
    chk("G23_hhi_2025", cv["hhi_ltc_2025"], round(sum(s * s for s in s25), 4))
    fsig = []
    for y in (1993, 1994, 1995, 2023, 2024, 2025):
        vals = [v for v in fat[y]["vals"] if isinstance(v, int) and v > 0]
        fsig.append((y, round(st.stdev([math.log(v) for v in vals]), 3)))
    fmap = dict(fsig)
    chk("G24_sigma_fat_early", cv["sigma_ln_fat_early_1993_95_mean"], round(st.mean([fmap[1993], fmap[1994], fmap[1995]]), 3))
    chk("G25_sigma_fat_late", cv["sigma_ln_fat_late_2023_25_mean"], round(st.mean([fmap[2023], fmap[2024], fmap[2025]]), 3))

    # ---------- H 2025 结构（独立读 xlsx）
    raw = stack_raw()
    for dim, d in raw.items():
        chk(f"H_{dim}_ltc_total", d["ltc_total"], ltc[2025]["total"])
        chk(f"H_{dim}_fat_total", d["fat_total"], fat[2025]["total"])
        s = res["structure_2025"][dim]
        chk(f"H_{dim}_n_cats", s["n_categories"], len(set(list(d["ltc"].keys()) + list(d["fat"].keys()))))
        num_l = sum(v for v in d["ltc"].values() if v)
        num_f = sum(v for v in d["fat"].values() if v)
        chk(f"H_{dim}_ltc_sum_le_total", num_l <= d["ltc_total"], True)
        chk(f"H_{dim}_fat_sum_le_total", num_f <= d["fat_total"], True)
        nxf = sum(1 for v in d["fat"].values() if v is None)
        chk(f"H_{dim}_suppressed_fat", len(s["suppressed_fat_categories"]), nxf)
        # top1 fatal 与 ltc
        tf = max(((k, v) for k, v in d["fat"].items() if v is not None), key=lambda kv: kv[1])
        tl = max(((k, v) for k, v in d["ltc"].items() if v is not None), key=lambda kv: kv[1])
        chk(f"H_{dim}_fatal_top_label", s["top5_fatal"][0]["label"], tf[0])
        chk(f"H_{dim}_fatal_top_n", s["top5_fatal"][0]["n"], tf[1])
        chk(f"H_{dim}_fatal_top_share", s["top5_fatal"][0]["share_pct"], round(tf[1] / d["fat_total"] * 100, 2))
        chk(f"H_{dim}_ltc_top_label", s["top5_ltc"][0]["label"], tl[0])
        chk(f"H_{dim}_ltc_top_n", s["top5_ltc"][0]["n"], tl[1])
        chk(f"H_{dim}_ltc_top_share", s["top5_ltc"][0]["share_pct"], round(tl[1] / d["ltc_total"] * 100, 2))

    # 关键结构数字（与阶段 1 交叉）
    age = res["structure_2025"]["age"]
    a_map = {c["label"]: c for c in age["categories"]}
    chk("H01_age_65plus_fat", a_map["65 years and over"]["fat"], 560)
    chk("H02_age_65plus_fat_share", round(a_map["65 years and over"]["fat"] / 970 * 100, 2), 57.73)
    chk("H03_age_65plus_ltc", a_map["65 years and over"]["ltc"], 11863)
    chk("H04_age_65plus_fshare", a_map["65 years and over"]["fatality_share_pct"], 4.508)
    chk("H05_age_65plus_per10k", a_map["65 years and over"]["fat_to_ltc_per_10000"], round(560 / 11863 * 10000, 2))
    ev = res["structure_2025"]["event"]
    e_map = {c["label"]: c for c in ev["categories"]}
    exp_label = "3 - Exposure to harmful substances or environments"
    chk("H06_event_exposure_fat", e_map[exp_label]["fat"], 620)
    chk("H07_event_exposure_fat_share", round(e_map[exp_label]["fat"] / 970 * 100, 2), 63.92)
    chk("H08_event_exposure_ltc", e_map[exp_label]["ltc"], 23654)
    chk("H09_event_exposure_fshare", e_map[exp_label]["fatality_share_pct"], 2.554)
    ind = res["structure_2025"]["industry"]
    i_map = {c["label"]: c for c in ind["categories"]}
    nc_label = "NC - Not coded"
    chk("H10_industry_nc_fat", i_map[nc_label]["fat"], 198)
    chk("H11_industry_nc_share", round(i_map[nc_label]["fat"] / 970 * 100, 2), 20.41)
    agri = "11 - Agriculture, Forestry, Fishing and Hunting"
    chk("H12_industry_agri_fat", i_map[agri]["fat"], 183)
    chk("H13_industry_agri_fshare", i_map[agri]["fatality_share_pct"], 2.865)
    occ = res["structure_2025"]["occupation"]
    o_map = {c["label"]: c for c in occ["categories"]}
    trades = "7 - Trades, transport and equipment operators and related occupations"
    chk("H14_occ_trades_fat", o_map[trades]["fat"], 469)
    chk("H15_occ_trades_share", round(o_map[trades]["fat"] / 970 * 100, 2), 48.35)
    nat_res = "8 - Natural resources, agriculture and related production occupations"
    chk("H16_occ_natres_fshare", o_map[nat_res]["fatality_share_pct"], 1.349)
    chk("H17_industry_nc_share_fat", ind["unclassified_fatalities_share_pct"], 20.41)
    chk("H18_occ_unclassified_share_fat", occ["unclassified_fatalities_share_pct"], 4.43)
    chk("H19_age_top_fatal_ltc_rank", age["fatal_top_category_ltc_rank"], 10)
    def _ranks(vals):
        order = sorted(range(len(vals)), key=lambda i: vals[i])
        r = [0.0] * len(vals)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and vals[order[j + 1]] == vals[order[i]]:
                j += 1
            avg = (i + j) / 2 + 1
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    ev_both = [c for c in ev["categories"] if c["ltc"] is not None and c["fat"] is not None]
    ev_sp = pearson(_ranks([c["ltc"] for c in ev_both]), _ranks([c["fat"] for c in ev_both]))
    chk("H20_event_spearman", ev["spearman_ltc_vs_fat_all"], round(ev_sp, 3))
    # 与阶段 1 交叉：65+ 560、有害物质 620、NC 198、Trades 469
    chk("H21_stage1_age_fat", stage1["cross_2025"]["age"]["top5_fatal"][0]["n"], 560)
    chk("H22_stage1_event_fat", stage1["cross_2025"]["event"]["top5_fatal"][0]["n"], 620)
    chk("H23_stage1_industry_nc", stage1["cross_2025"]["industry"]["top5_fatal"][0]["n"], 198)
    chk("H24_stage1_occ_trades", stage1["cross_2025"]["occupation"]["top5_fatal"][0]["n"], 469)

    # ---------- I 面板 CSV 与结果一致
    panel_rows = list(csv.DictReader(open(S2 / "ltc_jurisdiction_year_panel.csv", encoding="utf-8")))
    chk("I01_panel_rows_528", len(panel_rows), 528)
    chk("I02_panel_sum_2025", sum(int(r["lost_time_claims"]) for r in panel_rows if r["year"] == "2025"), 273076)
    fpanel = list(csv.DictReader(open(S2 / "fatality_jurisdiction_year_panel.csv", encoding="utf-8")))
    chk("I03_fpanel_rows_396", len(fpanel), 396)
    chk("I04_fpanel_x_55", sum(int(r["suppressed_x"]) for r in fpanel), 55)
    srows = list(csv.DictReader(open(S2 / "structure_2025_long.csv", encoding="utf-8")))
    chk("I05_structure_rows_54", len(srows), 54)
    krows = list(csv.DictReader(open(S2 / "ksm_2024_crosswalk.csv", encoding="utf-8")))
    chk("I06_ksm_rows_12", len(krows), 12)
    chk("I07_ksm_total_ltc", sum(int(r["ksm_2024_ltc"]) for r in krows if r["ksm_2024_ltc"]), 267199)

    n_pass = sum(1 for c in checks if c["pass"])
    fails = [c for c in checks if not c["pass"]]
    out = {
        "n_checks": len(checks),
        "n_pass": n_pass,
        "n_fail": len(fails),
        "fails": fails,
        "checks": checks,
        "verdict": "PASS" if not fails else "FAIL",
    }
    (S2 / "verify_stage2_result.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    print(f"checks {len(checks)} pass {n_pass} fail {len(fails)} verdict {out['verdict']}")
    if fails:
        for f in fails[:20]:
            print("FAIL", f)


if __name__ == "__main__":
    main()
