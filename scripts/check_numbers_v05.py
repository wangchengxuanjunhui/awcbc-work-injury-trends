# -*- coding: utf-8 -*-
"""Numeric reconciliation for round-015 candidate 3 (AWCBC NWISP lost-time claims
and accepted fatalities, 1982-2025), Manuscript_zh_v5_中国安全科学学报.md against
阶段2-AWCBC索赔死亡趋势/results_stage2.json, derived CSVs, figure source CSVs,
figure metadata and the cached Tucker & Keefe 2026 report.

Read-only on the manuscript. Writes check_numbers_v05.json and exits 0 only if
every check passes. v4 (SHA 24912a1f..., 97 checks) is left untouched; v5 adds
the Gate B v4 accepted P1/P2 items (structure fatality share f/(f+l) definition,
death sigma positive-jurisdiction n=9-12, residual +8 attribution, English ratio
terminology, China work-injury statistics reference sentence, Figure 1 caption,
Table 3 header, Chinese abstract <=400 characters).
"""
import csv
import hashlib
import io
import json
import math
import re
import sys
from pathlib import Path

import pymupdf

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D1 = BASE / "阶段1-AWCBC索赔死亡趋势"
D2 = BASE / "阶段2-AWCBC索赔死亡趋势"
D3 = BASE / "阶段3-AWCBC索赔死亡趋势"
SRC = BASE / "_src" / "round015_awcbc"
RAW = D1 / "_cache"
MS = D3 / "Manuscript_zh_v5_中国安全科学学报.md"
V1 = D3 / "Manuscript_zh_v1_中国安全科学学报.md"
RES = D2 / "results_stage2.json"
FIG = D3 / "figures"

text = io.open(MS, encoding="utf-8").read()
txt_ns = re.sub(r"\s+", "", text)
d = json.load(io.open(RES, encoding="utf-8"))
res_sha = hashlib.sha256(RES.read_bytes()).hexdigest()
ms_sha = hashlib.sha256(MS.read_bytes()).hexdigest()
lines = text.splitlines()

checks = []


def chk(cid, claim, expected, ok):
    checks.append({
        "id": cid,
        "claim": claim,
        "expected": str(expected),
        "status": "PASS" if ok else "FAIL",
    })


def has(s):
    return re.sub(r"\s+", "", s) in txt_ns


def neg(x):
    return str(x).replace("-", "\u2212")


def eq(a, b, nd):
    if a is None or b is None:
        return False
    return round(float(a) + 1e-12, nd) == round(float(b) + 1e-12, nd)


def num(s):
    if s is None:
        return None
    s2 = str(s).strip().replace(" ", "").replace("\u2212", "-").replace(",", "")
    if s2 in ("", "X", "—", "无数据", "不可比", "不可估计", "不可计算", "无定义", "不适用", "一致"):
        return None
    m = re.search(r"[-+]?\d+(?:\.\d+)?", s2)
    return float(m.group(0)) if m else None


def get_table(header_marker):
    for i, l in enumerate(lines):
        if header_marker in l and l.strip().startswith("|"):
            rows = []
            j = i + 1
            while j < len(lines) and lines[j].strip().startswith("|"):
                cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                if not all(set(c) <= set("-: ") for c in cells):
                    rows.append(cells)
                j += 1
            return rows
    return None


# ============================================================ A. data and version
bm = json.load(io.open(D2 / "build_meta.json", encoding="utf-8"))
s1 = json.load(io.open(D1 / "stage1_awcbc_check.json", encoding="utf-8"))
ver = json.load(io.open(D2 / "verify_stage2_result.json", encoding="utf-8"))

jur_list = ["NL", "PE", "NS", "NB", "QC", "ON", "MB", "SK", "AB", "BC", "NT/NU", "YT"]
jur_cn = ["纽芬兰与拉布拉多", "爱德华王子岛", "新斯科舍", "新不伦瑞克", "魁北克", "安大略",
          "马尼托巴", "萨斯喀彻温", "艾伯塔", "不列颠哥伦比亚", "西北地区与努纳武特合并计", "育空"]

chk("A1", "12个辖区代码与中文名齐全",
    jur_list,
    list(d["jurisdiction"].keys()) == jur_list and bm["jurisdictions"] == jur_list
    and all(f"{cn}（{code}）" in lines[46] for cn, code in zip(jur_cn, jur_list)))

chk("A2", "序列年份：失时索赔1982—2025共44年，受理死亡1993—2025共33年",
    [bm["ltc_years"], bm["fatality_years"], d["national"]["ltc_1982_2025"]["n_years"], d["national"]["fat_1993_2025"]["n_years"]],
    bm["ltc_years"] == [1982, 2025] and bm["fatality_years"] == [1993, 2025]
    and d["national"]["ltc_1982_2025"]["n_years"] == 44 and d["national"]["fat_1993_2025"]["n_years"] == 33
    and has("Table 1 给出 1982 至 2025 年 12 个辖区受理失时索赔数") and has("Table 22 给出 1993 至 2025 年 12 个辖区受理死亡数"))

# read derived panels
ltc_rows = list(csv.DictReader(io.open(D2 / "ltc_jurisdiction_year_panel.csv", encoding="utf-8-sig")))
fat_rows = list(csv.DictReader(io.open(D2 / "fatality_jurisdiction_year_panel.csv", encoding="utf-8-sig")))
nat_rows = list(csv.DictReader(io.open(D2 / "national_series_1982_2025.csv", encoding="utf-8-sig")))
ksm_rows = list(csv.DictReader(io.open(D2 / "ksm_2024_crosswalk.csv", encoding="utf-8-sig")))
str_rows = list(csv.DictReader(io.open(D2 / "structure_2025_long.csv", encoding="utf-8-sig")))

chk("A3", "失时索赔面板528行=44年×12辖区全部整数且逐年行和等于全国合计，无X格",
    len(ltc_rows),
    len(ltc_rows) == 528 and bm["ltc_x_cells"] == 0
    and all(re.fullmatch(r"\d+", r["lost_time_claims"]) for r in ltc_rows)
    and all(r["lost_time_claims"] != "" for r in ltc_rows)
    and has("Table 1 的 44 个年份 12 个辖区均为整数且逐年行和与 Total 完全相等（44/44）"))

by_year_ltc = {}
for r in ltc_rows:
    by_year_ltc.setdefault(int(r["year"]), 0)
    by_year_ltc[int(r["year"])] += int(r["lost_time_claims"])
nat_ltc = {int(r["year"]): int(r["ltc_total"]) for r in nat_rows if r["ltc_total"]}
chk("A4", "逐年12辖区失时索赔之和等于national_series的ltc_total（44/44）",
    len(nat_ltc), len(nat_ltc) == 44 and all(by_year_ltc[y] == nat_ltc[y] for y in nat_ltc))

chk("A5", "受理死亡面板396行=33年×12辖区，X格合计55个（PE 21、YT 25、NT/NU 9，其余9辖区0个）",
    [len(fat_rows), bm["fatality_x_cells"]],
    len(fat_rows) == 396 and bm["fatality_x_cells"] == 55
    and sum(1 for r in fat_rows if r["suppressed_x"] == "1") == 55
    and s1["meta"]["x_by_jur"] == {"NL": 0, "PE": 21, "NS": 0, "NB": 0, "QC": 0, "ON": 0,
                                   "MB": 0, "SK": 0, "AB": 0, "BC": 0, "NT/NU": 9, "YT": 25}
    and all(not (r["suppressed_x"] == "1" and r["fatalities"] != "") for r in fat_rows)
    and has("Table 22 共 55 个 X 格，其中 PE 21 个、YT 25 个、NT/NU 9 个，其余 9 个辖区无 X")
    and has("Table 22 的 33 个年份可见值之和与 Total 约束全部通过（33/33）"))

x_years = {}
for r in fat_rows:
    if r["suppressed_x"] == "1":
        x_years[int(r["year"])] = x_years.get(int(r["year"]), 0) + 1
# constraint: visible sum <= total <= visible sum + 3*x
fat_total_by_year = {}
for r in nat_rows:
    if r["fatalities_total"]:
        fat_total_by_year[int(r["year"])] = int(r["fatalities_total"])
vis_by_year = {}
for r in fat_rows:
    if r["fatalities"]:
        y = int(r["year"])
        vis_by_year[y] = vis_by_year.get(y, 0) + int(r["fatalities"])
ok_recon = len(fat_total_by_year) == 33
for y, tot in fat_total_by_year.items():
    vis = vis_by_year.get(y, 0)
    xx = x_years.get(y, 0)
    ok_recon = ok_recon and vis <= tot <= vis + 3 * xx
chk("A6", "Table 22逐年约束：可见值之和<=Total<=可见值之和+3×X格数（33/33）",
    33, ok_recon)

chk("A7", "失时索赔零值9格全部为YT 1982—1990年",
    len(bm["zero_ltc_cells"]),
    [(c["jurisdiction"], c["year"]) for c in bm["zero_ltc_cells"]]
    == [("YT", y) for y in range(1982, 1991)]
    and has("1982 至 1990 年 YT 失时索赔为 0"))

chk("A8", "2025年四本维度工作簿失时索赔合计均为273 076、死亡合计均为970，与PDF两表一致",
    "4dims",
    all(bm["structure_meta"][dim]["sheet_ltc_total"] == 273076
        and bm["structure_meta"][dim]["sheet_fat_total"] == 970
        for dim in ["age", "event", "industry", "occupation"])
    and has("2025 年四本维度工作簿的失时索赔合计均为 273 076，死亡合计均为 970，与 PDF 两表一致"))

chk("A9", "阶段2独立核验311项断言PASS 311、FAIL 0、verdict PASS",
    [ver["n_checks"], ver["n_pass"], ver["n_fail"], ver["verdict"]],
    ver["n_checks"] == 311 and ver["n_pass"] == 311 and ver["n_fail"] == 0 and ver["verdict"] == "PASS")

chk("A10", "源PDF 569页，Table 1在第24—25页，Table 22在第295—296页",
    s1["meta"]["pdf_pages"],
    s1["meta"]["pdf_pages"] == 569 and s1["meta"]["table1_pages"] == [24, 25]
    and s1["meta"]["table22_pages"] == [295, 296])

chk("A11", "派生面板行数：失时528、死亡396、结构54",
    [bm["panel_rows_ltc"], bm["panel_rows_fatality"], bm["structure_rows"]],
    bm["panel_rows_ltc"] == 528 and bm["panel_rows_fatality"] == 396 and bm["structure_rows"] == 54
    and len(str_rows) == 54)


# ============================================================ B. national trends
n = d["national"]
ltc_full = n["ltc_1982_2025"]
ltc_93 = n["ltc_1993_2025"]
fat_full = n["fat_1993_2025"]

chk("B1", "失时索赔1982年479 558降至2025年273 076，−43.06%，年变化−2.05%，R² 0.7600，峰1989年620 979，谷2015年232 629",
    [ltc_full["first"], ltc_full["last"], ltc_full["change_pct"], ltc_full["annual_pct"], ltc_full["r2"],
     ltc_full["peak_year"], ltc_full["peak"], ltc_full["trough_year"], ltc_full["trough"]],
    ltc_full["first"] == 479558 and ltc_full["last"] == 273076 and eq(ltc_full["change_pct"], -43.06, 2)
    and eq(ltc_full["annual_pct"], -2.05, 2) and eq(ltc_full["r2"], 0.7600, 4)
    and ltc_full["peak_year"] == 1989 and ltc_full["peak"] == 620979
    and ltc_full["trough_year"] == 2015 and ltc_full["trough"] == 232629
    and has("受理失时索赔由 1982 年 479 558 例降至 2025 年 273 076 例，累计下降 43.06%，对数线性年变化为 −2.05%（移动块 bootstrap 95% CI −3.21% 至 −1.47%，R² 0.760），峰值在 1989 年（620 979 例），谷值在 2015 年（232 629 例）"))

chk("B2", "失时索赔1993年424 848降至2025年273 076，−35.72%，−1.50%/年，R² 0.5528，峰1994年430 756",
    [ltc_93["first"], ltc_93["last"], ltc_93["change_pct"], ltc_93["annual_pct"], ltc_93["r2"], ltc_93["peak_year"], ltc_93["peak"]],
    ltc_93["first"] == 424848 and ltc_93["last"] == 273076 and eq(ltc_93["change_pct"], -35.72, 2)
    and eq(ltc_93["annual_pct"], -1.50, 2) and eq(ltc_93["r2"], 0.5528, 4)
    and ltc_93["peak_year"] == 1994 and ltc_93["peak"] == 430756
    and has("1993 至 2025 年同窗口失时索赔由 424 848 例降至 273 076 例（−35.72%，−1.50%/年，95% CI −2.98% 至 −0.57%，R² 0.5528）"))

chk("B3", "受理死亡1993年758升至2025年970，+27.97%，+0.81%/年，R² 0.4572，峰2005年1 098，谷1996年703",
    [fat_full["first"], fat_full["last"], fat_full["change_pct"], fat_full["annual_pct"], fat_full["r2"],
     fat_full["peak_year"], fat_full["peak"], fat_full["trough_year"], fat_full["trough"]],
    fat_full["first"] == 758 and fat_full["last"] == 970 and eq(fat_full["change_pct"], 27.97, 2)
    and eq(fat_full["annual_pct"], 0.81, 2) and eq(fat_full["r2"], 0.4572, 4)
    and fat_full["peak_year"] == 2005 and fat_full["peak"] == 1098
    and fat_full["trough_year"] == 1996 and fat_full["trough"] == 703
    and has("受理死亡由 1993 年 758 例升至 2025 年 970 例（+27.97%，+0.81%/年，95% CI −0.12% 至 +1.34%，R² 0.4572），峰值在 2005 年（1 098 例），谷值在 1996 年（703 例）"))

rat = n["ratio_per_10000_ltc"]
chk("B4", "每万例受理失时索赔死亡1993年17.842、2025年35.521、峰2010年40.569，2024发布30.521、KSM校正38.997",
    [rat["1993"], rat["2025"], rat["peak"], rat["2024_published"], rat["2024_ksm_corrected"]],
    eq(rat["1993"], 17.842, 3) and eq(rat["2025"], 35.521, 3) and eq(rat["peak"]["year"], 2010, 0)
    and eq(rat["peak"]["value"], 40.569, 3) and eq(rat["2024_published"], 30.521, 3)
    and eq(rat["2024_ksm_corrected"], 38.997, 3)
    and has("死亡—失时索赔计数比由 1993 年 17.842 例（95% CI 16.615 至 19.159）升至 2025 年 35.521 例（95% CI 33.351 至 37.833），升幅 99.09%（95% CI 81.02% 至 118.96%），2010 年达到峰值 40.569 例"))

chk("B5", "对数水平相关−0.484，逐年对数变化相关0.094",
    [n["corr_log_levels_1993_2025"], n["corr_log_yoy_1994_2025"]],
    eq(n["corr_log_levels_1993_2025"], -0.484, 3) and eq(n["corr_log_yoy_1994_2025"], 0.094, 3)
    and has("两序列对数水平的 Pearson 相关系数为 −0.484，1994 至 2025 年逐年对数变化的相关系数为 0.094"))

chk("B6", "同窗口方向相反：失时索赔降35.72%、受理死亡升27.97%",
    "35.72/27.97",
    has("同窗口两条序列点估计方向相反，失时索赔下降 35.72% 而受理死亡上升 27.97%"))

# Table 1 rows
t1 = get_table("| 序列 | 起点年 |")
ok_t1 = t1 is not None and len(t1) == 3
if ok_t1:
    def peak_trough(cell):
        m = re.match(r"(\d{4}) 年 ([\d ]+)", cell)
        return (int(m.group(1)), int(m.group(2).replace(" ", ""))) if m else (None, None)
    exp1 = [ltc_full, ltc_93, fat_full]
    ci_exp = ["−3.21 至 −1.47", "−2.98 至 −0.57", "−0.12 至 +1.34"]
    for row, ex, ci in zip(t1, exp1, ci_exp):
        py, pv = peak_trough(row[9])
        ty, tv = peak_trough(row[10])
        ok_t1 = ok_t1 and (
            num(row[1]) == ex["first_year"] and num(row[2]) == ex["first"]
            and num(row[3]) == ex["last_year"] and num(row[4]) == ex["last"]
            and eq(num(row[5]), ex["change_pct"], 2) and eq(num(row[6]), ex["annual_pct"], 2)
            and row[7] == ci
            and eq(num(row[8]), ex["r2"], 4)
            and py == ex["peak_year"] and pv == ex["peak"]
            and ty == ex["trough_year"] and tv == ex["trough"])
chk("B7", "表1三行逐格与results_stage2一致（起点/终点/变化/年变化/R²/峰/谷）", "3 rows", ok_t1)


# ============================================================ C. sensitivity (Table 2)
sens_map = [
    ("失时索赔 发布值", "1982—2025", "ltc", "published_1982_2025"),
    ("失时索赔 发布值", "1982—2023", "ltc", "published_1982_2023"),
    ("失时索赔 发布值", "1993—2025", "ltc", "published_1993_2025"),
    ("失时索赔 发布值", "1993—2023", "ltc", "published_1993_2023"),
    ("失时索赔 KSM 校正 2024", "1982—2025", "ltc", "ksm2024_1982_2025"),
    ("失时索赔 QC 2022 邻年均值替换", "1982—2025", "ltc", "qc2022_adj_1982_2025"),
    ("失时索赔 ON 2024 邻年均值替换", "1982—2025", "ltc", "on2024_adj_1982_2025"),
    ("失时索赔 QC 2022 与 ON 2024 同时替换", "1982—2025", "ltc", "breaks_adj_1982_2025"),
    ("失时索赔 KSM 校正 2024 加 QC 2022 替换", "1982—2025", "ltc", "ksm2024_qc2022_adj_1982_2025"),
    ("失时索赔 QC 2022 邻年均值替换", "1993—2025", "ltc", "qc2022_adj_1993_2025"),
    ("受理死亡 发布值", "1993—2025", "fat", "published_1993_2025"),
    ("受理死亡 发布值", "1993—2019", "fat", "published_1993_2019"),
    ("受理死亡 发布值", "1993—2023", "fat", "published_1993_2023"),
    ("受理死亡 KSM 校正 2024", "1993—2025", "fat", "ksm2024_1993_2025"),
]
t2 = get_table("| 序列与场景 | 年份 |")
ok_t2 = t2 is not None and len(t2) == 14
if ok_t2:
    for row, (lab, win, grp, key) in zip(t2, sens_map):
        src = n["sensitivity_ltc"][key] if grp == "ltc" else n["sensitivity_fat"][key]
        ok_t2 = ok_t2 and row[0] == lab and row[1] == win
        ok_t2 = ok_t2 and eq(num(row[2]), src["annual_pct"], 2) and eq(num(row[3]), src["r2"], 4)
chk("C1", "表2十四行（10个失时索赔场景+4个受理死亡场景）逐格与results一致", "14 rows", ok_t2)

chk("C2", "表2场景数：失时索赔10个、受理死亡4个、合计14个",
    14,
    len(n["sensitivity_ltc"]) == 10 and len(n["sensitivity_fat"]) == 4
    and has("表 2 给出全部 14 个敏感性场景") and has("失时索赔设 10 个场景")
    and has("受理死亡设 4 个场景"))

full_ltc = [v["annual_pct"] for v in n["sensitivity_ltc"].values() if v["first_year"] == 1982]
other_ltc = [(k, v["annual_pct"]) for k, v in n["sensitivity_ltc"].items() if v["first_year"] != 1982]
chk("C3", "失时索赔起点1982的7个场景年变化在−2.24%至−2.05%之间，另3个1993起点场景为−1.50/−1.79/−1.56，2.2节分别写明7个与3个场景",
    [round(min(full_ltc), 2), round(max(full_ltc), 2), len(full_ltc)],
    min(full_ltc) == -2.24 and max(full_ltc) == -2.05 and len(full_ltc) == 7
    and sorted(round(v, 2) for _, v in other_ltc) == [-1.79, -1.56, -1.50]
    and has("失时索赔 1982 年起的 7 个场景年变化落在 −2.05% 至 −2.24% 之间，1993 年起的 3 个场景为 −1.50% 至 −1.79%"))

fat_sens = [v["annual_pct"] for v in n["sensitivity_fat"].values()]
chk("C4", "受理死亡4个场景年变化均为正，落在+0.81%至+0.91%",
    [round(min(fat_sens), 2), round(max(fat_sens), 2)],
    all(v > 0 for v in fat_sens) and min(fat_sens) == 0.81 and max(fat_sens) == 0.91
    and has("受理死亡的 4 个场景年变化点估计均为正，落在 +0.81% 至 +0.91% 之间"))

chk("C5", "2.2节逐项列出的敏感性数值（−2.24/0.8097、−2.12/0.7978、−2.08/0.7815、−2.11/0.7952、−2.15/0.8173、−2.15/0.8199）",
    "6 pairs",
    has("截至 2023 年的子序列年变化为 −2.24%（移动块 bootstrap 95% CI −3.32% 至 −1.81%，R² 0.8097）")
    and has("以 KSM 校正 2024 年为 −2.12%（R² 0.7978）")
    and has("以相邻两年均值替换 2022 年 QC 为 −2.08%（R² 0.7815）")
    and has("替换 2024 年 ON 为 −2.11%（R² 0.7952）")
    and has("两处同时替换为 −2.15%（R² 0.8173）")
    and has("KSM 校正 2024 年加替换 QC 2022 年为 −2.15%（R² 0.8199）"))

chk("C6", "受理死亡分场景数值：1993—2019 +0.91%（0.3910）、1993—2023 +0.86%（0.4473）、KSM校正2024 +0.81%（0.4561）",
    "3 pairs",
    has("1993—2019 年为 +0.91%（R² 0.3910）") and has("1993—2023 年为 +0.86%（95% CI −0.28% 至 +1.62%，R² 0.4473）")
    and has("KSM 校正 2024 年为 +0.81%（R² 0.4561）"))

chk("C7", "2024年发布值与KSM校正值对失时索赔全期斜率影响约0.07个百分点",
    round(abs(n["sensitivity_ltc"]["ksm2024_1982_2025"]["annual_pct"] - n["sensitivity_ltc"]["published_1982_2025"]["annual_pct"]), 2),
    eq(abs(n["sensitivity_ltc"]["ksm2024_1982_2025"]["annual_pct"] - n["sensitivity_ltc"]["published_1982_2025"]["annual_pct"]), 0.07, 2)
    and has("失时索赔全期斜率在发布值与 KSM 校正 2024 年之间的差约为 0.07 个百分点"))

chk("C8", "14个敏感性场景方向一致：失时索赔10个场景年变化全为负、受理死亡4个场景全为正",
    [len(n["sensitivity_ltc"]), len(n["sensitivity_fat"])],
    all(v["annual_pct"] < 0 for v in n["sensitivity_ltc"].values())
    and all(v["annual_pct"] > 0 for v in n["sensitivity_fat"].values())
    and has("趋势敏感性 14 个场景点估计方向一致"))

# ============================================================ D. jurisdictions (Table 3)
j = d["jurisdiction"]
t3 = get_table("| 辖区 | 失时索赔 1982 |")
ok_t3 = t3 is not None and len(t3) == 12
if ok_t3:
    for row in t3:
        code = row[0]
        ex = j[code]
        ok_t3 = ok_t3 and num(row[1]) == ex["ltc_1982"] and num(row[2]) == ex["ltc_2025"]
        # ltc change / annual: None for YT
        if ex["ltc_change_pct_1982_2025"] is None:
            ok_t3 = ok_t3 and row[3] == "无定义" and row[4] == "不可估计"
        else:
            ok_t3 = ok_t3 and eq(num(row[3]), ex["ltc_change_pct_1982_2025"], 2)
            ok_t3 = ok_t3 and eq(num(row[4]), ex["ltc_slope_1982_2025"]["annual_pct"], 2)
        # fatality 1993 / 2025
        if ex["fat_1993"] is None:
            ok_t3 = ok_t3 and row[5] == "X"
        else:
            ok_t3 = ok_t3 and num(row[5]) == ex["fat_1993"]
        if ex["fat_2025"] is None:
            ok_t3 = ok_t3 and row[6] == "X"
        else:
            ok_t3 = ok_t3 and num(row[6]) == ex["fat_2025"]
        if ex["fat_change_pct_1993_2025"] is None:
            ok_t3 = ok_t3 and row[7] == "不可比"
        else:
            ok_t3 = ok_t3 and eq(num(row[7]), ex["fat_change_pct_1993_2025"], 2)
        if ex["fat_slope_1993_2025"] is None:
            ok_t3 = ok_t3 and row[8] == "不可估计"
        else:
            ok_t3 = ok_t3 and eq(num(row[8]), ex["fat_slope_1993_2025"]["annual_pct"], 2)
        if ex["fat_per_10000_ltc_2025"] is None:
            ok_t3 = ok_t3 and row[9] == "不可计算"
        else:
            ok_t3 = ok_t3 and eq(num(row[9]), ex["fat_per_10000_ltc_2025"], 2)
chk("D1", "表3十二个辖区逐行逐格与results一致（含X/无定义/不可比/不可估计/不可计算）", "12 rows", ok_t3)

jc = d["jurisdiction_counts"]
chk("D2", "失时索赔变化有定义11个辖区全部下降，YT无定义",
    [jc["n_ltc_change_defined"], jc["n_ltc_declined"]],
    jc["n_ltc_change_defined"] == 11 and jc["n_ltc_declined"] == 11
    and all(j[c]["ltc_change_pct_1982_2025"] < 0 for c in jur_list if j[c]["ltc_change_pct_1982_2025"] is not None)
    and has("11 个有正值起点的辖区失时索赔全部下降"))

ltc_changes = {c: j[c]["ltc_change_pct_1982_2025"] for c in jur_list if j[c]["ltc_change_pct_1982_2025"] is not None}
ltc_annual = {c: j[c]["ltc_slope_1982_2025"]["annual_pct"] for c in jur_list if j[c]["ltc_slope_1982_2025"] is not None}
chk("D3", "失时索赔降幅BC −16.75%至NL −62.53%，年变化BC −0.87%至ON −2.66%（NL −2.64%），2.3与3.3两处一致",
    [min(ltc_changes.items(), key=lambda kv: kv[1]), max(ltc_changes.items(), key=lambda kv: kv[1]),
     min(ltc_annual.items(), key=lambda kv: kv[1]), max(ltc_annual.items(), key=lambda kv: kv[1])],
    min(ltc_changes, key=ltc_changes.get) == "NL" and max(ltc_changes, key=ltc_changes.get) == "BC"
    and min(ltc_annual, key=ltc_annual.get) == "ON" and max(ltc_annual, key=ltc_annual.get) == "BC"
    and min(ltc_changes.values()) == -62.53 and max(ltc_changes.values()) == -16.75
    and min(ltc_annual.values()) == -2.66 and max(ltc_annual.values()) == -0.87
    and round(ltc_annual["NL"], 2) == -2.64
    and has("降幅从 BC 的 −16.75% 到 NL 的 −62.53%，年变化从 BC 的 −0.87% 到 ON 的 −2.66%")
    and has("本文失时索赔年变化从 BC 的 −0.87% 到 ON 的 −2.66%，死亡 10 个可比辖区 5 升 5 降"))

chk("D4", "死亡变化有定义10个辖区5升5降，PE与YT的1993年死亡为X",
    [jc["n_fat_change_defined"], jc["n_fat_up"], len(jc["fat_down_codes"])],
    jc["n_fat_change_defined"] == 10 and jc["n_fat_up"] == 5 and len(jc["fat_down_codes"]) == 5
    and jc["fat_up_codes"] == ["NL", "QC", "ON", "AB", "BC"]
    and jc["fat_down_codes"] == ["NS", "NB", "MB", "SK", "NT/NU"]
    and j["PE"]["fat_1993"] is None and j["YT"]["fat_1993"] is None
    and has("受理死亡两端均有数值的 10 个辖区中 5 个上升、5 个下降")
    and has("PE 与 YT 的 1993 年死亡为 X，不纳入变化比较"))

up_txt = "NL +54.55%、QC +91.79%、ON +8.56%、AB +87.01%、BC +11.29% 上升，NS −32.50%、NB −7.14%、MB −40.00%、SK −18.18%、NT/NU −20.00% 下降"
chk("D5", "5升5降逐辖区数值：NL/QC/ON/AB/BC上升，NS/NB/MB/SK/NT/NU下降",
    "10 values",
    has(up_txt)
    and all(eq(j[c]["fat_change_pct_1993_2025"], v, 2) for c, v in
            [("NL", 54.55), ("QC", 91.79), ("ON", 8.56), ("AB", 87.01), ("BC", 11.29),
             ("NS", -32.50), ("NB", -7.14), ("MB", -40.00), ("SK", -18.18), ("NT/NU", -20.00)]))

chk("D6", "2025年每万例死亡最小MB 10.72、最大PE 76.27，相差约7倍",
    [jc["fat_per_10000_ltc_2025_min"], jc["fat_per_10000_ltc_2025_max"]],
    jc["fat_per_10000_ltc_2025_min"] == {"jurisdiction": "MB", "value": 10.72}
    and jc["fat_per_10000_ltc_2025_max"] == {"jurisdiction": "PE", "value": 76.27}
    and 6.5 <= 76.27 / 10.72 <= 7.5
    and has("从 MB 的 10.72 到 PE 的 76.27，相差约 7 倍"))

chk("D7", "ON失时索赔年变化全期−2.66%、截至2023年−3.10%，2024年异常值拉低约0.44个百分点",
    [j["ON"]["ltc_slope_1982_2025"]["annual_pct"], j["ON"]["ltc_slope_1982_2023"]["annual_pct"]],
    eq(j["ON"]["ltc_slope_1982_2025"]["annual_pct"], -2.66, 2)
    and eq(j["ON"]["ltc_slope_1982_2023"]["annual_pct"], -3.10, 2)
    and eq(abs(j["ON"]["ltc_slope_1982_2023"]["annual_pct"] - j["ON"]["ltc_slope_1982_2025"]["annual_pct"]), 0.44, 2)
    and has("ON 的失时索赔年变化在全期为 −2.66%，截至 2023 年为 −3.10%，2024 年异常值使全期斜率被拉低约 0.44 个百分点"))

# ============================================================ E. 2024 cross-source (Table 4)
ksm = d["breaks"]["ksm_cross_source"]
chk("E1", "2024年9个辖区一致，差异仅ON 143 562对71 781（2.000倍）、NL 5 920对2 960（2.000倍）、YT 774无数据",
    [ksm["n_jurisdictions_identical"], ksm["differing_with_ksm"], ksm["not_in_ksm"]],
    ksm["n_jurisdictions_identical"] == 9
    and ksm["differing_with_ksm"] == [{"jurisdiction": "NL", "nwisp_2024": 5920, "ksm_2024": 2960, "difference": 2960, "ratio": 2.0},
                                      {"jurisdiction": "ON", "nwisp_2024": 143562, "ksm_2024": 71781, "difference": 71781, "ratio": 2.0}]
    and ksm["not_in_ksm"] == [{"jurisdiction": "YT", "nwisp_2024": 774}]
    and has("12 个辖区中 9 个完全一致，差异集中在 ON（143 562 对 71 781，2.000 倍）、NL（5 920 对 2 960，2.000 倍）与 YT（774 对无数据）"))

chk("E2", "2024年全国NWISP 342 714对KSM 267 199，差75 515，倍数1.283；三处差额之和等于全国差额",
    [ksm["national_nwisp_2024"], ksm["national_ksm_2024"], ksm["national_difference"], ksm["sum_of_differing_differences"]],
    ksm["national_nwisp_2024"] == 342714 and ksm["national_ksm_2024"] == 267199
    and ksm["national_difference"] == 75515 and ksm["sum_of_differing_differences"] == 75515
    and 71781 + 2960 + 774 == 75515
    and eq(342714 / 267199, 1.283, 3)
    and has("2024 年 NWISP 失时索赔全国 342 714 例，KSM 为 267 199 例，差 75 515 例")
    and has("71 781 加 2 960 加 774 恰等于 75 515"))

chk("E3", "2024年死亡NWISP 1 046对KSM 1 042（损伤381+职业病661），差4例等于YT 2024年死亡4例",
    [ksm["fatalities_nwisp_2024"], ksm["fatalities_ksm_2024_injury_plus_disease"], ksm["fatalities_difference"],
     ksm["yt_2024_fatalities"], ksm["ksm_injury_2024"], ksm["ksm_disease_2024"]],
    ksm["fatalities_nwisp_2024"] == 1046 and ksm["fatalities_ksm_2024_injury_plus_disease"] == 1042
    and ksm["fatalities_difference"] == 4 and ksm["yt_2024_fatalities"] == 4
    and ksm["ksm_injury_2024"] == 381 and ksm["ksm_disease_2024"] == 661
    and 381 + 661 == 1042 and has("死亡方面 NWISP 为 1 046 例，KSM 为 1 042 例（损伤死亡 381 例加职业病死亡 661 例），差 4 例恰为 NWISP 单列的 YT 2024 年死亡"))

# ksm crosswalk csv consistency and "去掉YT后逐辖区一致"
ksm_csv = {r["jurisdiction"]: r for r in ksm_rows}
ok_ksm_csv = (len(ksm_rows) == 12
              and ksm_csv["ON"]["nwisp_2024_ltc"] == "143562" and ksm_csv["ON"]["ksm_2024_ltc"] == "71781"
              and ksm_csv["NL"]["nwisp_2024_ltc"] == "5920" and ksm_csv["NL"]["ksm_2024_ltc"] == "2960"
              and ksm_csv["YT"]["nwisp_2024_ltc"] == "774" and ksm_csv["YT"]["ksm_2024_ltc"] == ""
              and sum(1 for r in ksm_rows if r["ltc_difference_nwisp_minus_ksm"] == "0") == 9)
chk("E4", "ksm_2024_crosswalk.csv 12行：9行差额0，ON/NL各2.000倍，YT为X；死亡剔除YT后两来源逐辖区一致",
    "12 rows",
    ok_ksm_csv
    and all(int(r["nwisp_2024_fatalities"]) == int(r["ksm_2024_fatalities_total"])
            for r in ksm_rows if r["jurisdiction"] != "YT")
    and has("去掉 YT 后两来源逐辖区一致"))

chk("E5", "KSM校正2024使每万例受理死亡由30.521升至38.997",
    [rat["2024_published"], rat["2024_ksm_corrected"]],
    eq(rat["2024_published"], 30.521, 3) and eq(rat["2024_ksm_corrected"], 38.997, 3)
    and has("KSM 校正 2024 年使死亡—失时索赔计数比由 30.521 例升至 38.997 例"))

t4 = get_table("| 辖区 | NWISP 2024 失时索赔 |")
ok_t4 = t4 is not None and len(t4) == 5
if ok_t4:
    r_on, r_nl, r_yt, r_rest, r_nat = t4
    ok_t4 = (r_on[:5] == ["ON", "143 562", "71 781", "71 781", "2.000"]
             and r_nl[:5] == ["NL", "5 920", "2 960", "2 960", "2.000"]
             and r_yt[:5] == ["YT", "774", "无数据", "774", "不适用"]
             and r_rest[:5] == ["其余 9 个辖区", "一致", "一致", "0", "1.000"]
             and r_nat[:5] == ["全国", "342 714", "267 199", "75 515", "1.283"])
chk("E6", "表4五行逐格一致", "5 rows", ok_t4)


# ============================================================ F. convergence (Table 5)
cv = d["convergence"]
chk("F1", "σ(ln失时索赔)含YT：早期1.626→晚期1.811，趋势斜率+0.00205，R² 0.1078",
    [cv["sigma_ln_ltc_early_1982_84_mean"], cv["sigma_ln_ltc_late_2023_25_mean"], cv["sigma_ln_ltc_trend"]],
    eq(cv["sigma_ln_ltc_early_1982_84_mean"], 1.626, 3) and eq(cv["sigma_ln_ltc_late_2023_25_mean"], 1.811, 3)
    and eq(cv["sigma_ln_ltc_trend"]["slope"], 0.00205, 5) and eq(cv["sigma_ln_ltc_trend"]["r2"], 0.1078, 4)
    and has("含 YT 的 σ 序列为非平衡样本（1982—1990 年 YT 为 0 不取对数、n=11，1991—2025 年 n=12），失时索赔 σ（ln 值）由 1982—1984 年均值 1.626 升至 2023—2025 年均值 1.811（斜率 +0.00205，95% CI −0.00375 至 +0.00465，R² 0.1078）"))

chk("F2", "σ(ln失时索赔)剔除YT：早期1.626→晚期1.660，斜率−0.00079，R² 0.0461",
    [cv["sigma_ln_ltc_excl_yt_early_mean"], cv["sigma_ln_ltc_excl_yt_late_mean"], cv["sigma_ln_ltc_excl_yt_trend"]],
    eq(cv["sigma_ln_ltc_excl_yt_early_mean"], 1.626, 3) and eq(cv["sigma_ln_ltc_excl_yt_late_mean"], 1.660, 3)
    and eq(cv["sigma_ln_ltc_excl_yt_trend"]["slope"], -0.00079, 5) and eq(cv["sigma_ln_ltc_excl_yt_trend"]["r2"], 0.0461, 4)
    and has("剔除 YT 后 1982—1984 年为 1.626，2023—2025 年为 1.660，趋势斜率 −0.00079（95% CI −0.00341 至 +0.00101，R² 0.0461）"))

chk("F3", "σ(ln受理死亡)：1993—1995均值1.231→2023—2025均值1.422",
    [cv["sigma_ln_fat_early_1993_95_mean"], cv["sigma_ln_fat_late_2023_25_mean"]],
    eq(cv["sigma_ln_fat_early_1993_95_mean"], 1.231, 3) and eq(cv["sigma_ln_fat_late_2023_25_mean"], 1.422, 3)
    and has("死亡 σ 由 1993—1995 年均值 1.231 升至 2023—2025 年 1.422"))

chk("F4", "β收敛：失时1982—2025斜率0.0025（R²0.0002，n=11）、1982—2023 0.0104（0.0045，n=11）、死亡0.1206（0.1394，n=10）",
    [cv["beta_ltc_1982_2025"], cv["beta_ltc_1982_2023"], cv["beta_fat_1993_2025"]],
    eq(cv["beta_ltc_1982_2025"]["slope"], 0.0025, 4) and eq(cv["beta_ltc_1982_2025"]["r2"], 0.0002, 4) and cv["beta_ltc_1982_2025"]["n"] == 11
    and eq(cv["beta_ltc_1982_2023"]["slope"], 0.0104, 4) and eq(cv["beta_ltc_1982_2023"]["r2"], 0.0045, 4) and cv["beta_ltc_1982_2023"]["n"] == 11
    and eq(cv["beta_fat_1993_2025"]["slope"], 0.1206, 4) and eq(cv["beta_fat_1993_2025"]["r2"], 0.1394, 4) and cv["beta_fat_1993_2025"]["n"] == 10
    and has("失时索赔斜率 0.0025（95% CI −0.0782 至 0.1633，R² 0.0002，n=11），截至 2023 年斜率 0.0104（95% CI −0.0501 至 0.1555，R² 0.0045，n=11），死亡斜率 0.1206（95% CI −0.0508 至 0.3567，R² 0.1394，n=10）"))

chk("F5", "前三大辖区份额76.8%→76.1%，HHI 0.2300→0.2119",
    [cv["top3_share_ltc_1982_pct"], cv["top3_share_ltc_2025_pct"], cv["hhi_ltc_1982"], cv["hhi_ltc_2025"]],
    eq(cv["top3_share_ltc_1982_pct"], 76.8, 1) and eq(cv["top3_share_ltc_2025_pct"], 76.1, 1)
    and eq(cv["hhi_ltc_1982"], 0.2300, 4) and eq(cv["hhi_ltc_2025"], 0.2119, 4)
    and has("前三大辖区失时索赔份额由 76.8% 变为 76.1%，HHI 由 0.2300 变为 0.2119"))

t5 = get_table("| 指标 | 取值 |")
ok_t5 = t5 is not None and len(t5) == 11
if ok_t5:
    exp_t5 = [
        (num(t5[0][1]), 1.626, 3), (num(t5[1][1]), 1.811, 3), (num(t5[1][2]), 0.00205, 5), (num(t5[1][3]), 0.1078, 4),
        (num(t5[2][1]), 1.626, 3), (num(t5[3][1]), 1.660, 3), (num(t5[3][2]), -0.00079, 5), (num(t5[3][3]), 0.0461, 4),
        (num(t5[4][1]), 1.231, 3), (num(t5[5][1]), 1.422, 3),
        (num(t5[6][2]), 0.0025, 4), (num(t5[6][3]), 0.0002, 4),
        (num(t5[7][2]), 0.0104, 4), (num(t5[7][3]), 0.0045, 4),
        (num(t5[8][2]), 0.1206, 4), (num(t5[8][3]), 0.1394, 4),
    ]
    ok_t5 = all(eq(a, b, nd) for a, b, nd in exp_t5)
    ok_t5 = ok_t5 and t5[0][2] == "—" and t5[0][3] == "—" and t5[0][4] == "—" and t5[0][5] == "11 辖区（YT=0 不取对数）"
    ok_t5 = ok_t5 and t5[1][5] == "44 年（11/12）" and t5[3][5] == "44 年"
    ok_t5 = ok_t5 and t5[4][5] == "正值辖区（n=9—12，1993—1995 年 10/11/10）" and t5[5][5] == "33 年（n=9—12，2023—2025 年 9/12/11）"
    ok_t5 = ok_t5 and t5[6][5] == "11 辖区" and t5[7][5] == "11 辖区" and t5[8][5] == "10 辖区"
    ok_t5 = ok_t5 and t5[9][1] == "76.8%、76.1%"
    ok_t5 = ok_t5 and t5[10][1] == "0.2300、0.2119"
    ok_t5 = ok_t5 and "非平衡样本" in t5[0][0] and "非平衡样本" in t5[1][0]
    ok_t5 = ok_t5 and "正值辖区" in t5[4][0] and "正值辖区" in t5[5][0]
chk("F6", "表5十一行逐格一致（含折号不适用与样本列）", "11 rows", ok_t5)


# ============================================================ G. structure 2025 (Table 6 + 2.6)
st = d["structure_2025"]
age, ev, ind, occ = st["age"], st["event"], st["industry"], st["occupation"]

chk("G1", "年龄维度：死亡首位65岁及以上560（57.73%）、失时索赔该组11 863（4.34%）、结构死亡占比4.508%、每万例472.06；次位60—64岁103（10.62%）、55—59岁86（8.87%）",
    "age top",
    age["top5_fatal"][0] == {"label": "65 years and over", "n": 560, "share_pct": 57.73}
    and age["top5_fatal"][1]["n"] == 103 and eq(age["top5_fatal"][1]["share_pct"], 10.62, 2)
    and age["top5_fatal"][2]["n"] == 86 and eq(age["top5_fatal"][2]["share_pct"], 8.87, 2)
    and [c for c in age["categories"] if c["label"] == "65 years and over"][0]["ltc"] == 11863
    and eq([c for c in age["categories"] if c["label"] == "65 years and over"][0]["share_ltc_pct"], 4.34, 2)
    and eq([c for c in age["categories"] if c["label"] == "65 years and over"][0]["fatality_share_pct"], 4.508, 3)
    and eq([c for c in age["categories"] if c["label"] == "65 years and over"][0]["fat_to_ltc_per_10000"], 472.06, 2)
    and has("死亡首位为 65 岁及以上 560 例（占死亡 57.73%，失时索赔该年龄组 11 863 例占 4.34%，类目结构死亡占比 4.508%，每万例 472.06）")
    and has("其后为 60—64 岁 103 例（10.62%）、55—59 岁 86 例（8.87%）"))

chk("G2", "年龄维度失时索赔首位25—29岁32 536（11.91%），次位30—34岁32 380（11.86%）、35—39岁30 698（11.24%）",
    "age ltc top",
    age["top5_ltc"][0]["n"] == 32536 and eq(age["top5_ltc"][0]["share_pct"], 11.91, 2)
    and age["top5_ltc"][1]["n"] == 32380 and eq(age["top5_ltc"][1]["share_pct"], 11.86, 2)
    and age["top5_ltc"][2]["n"] == 30698 and eq(age["top5_ltc"][2]["share_pct"], 11.24, 2)
    and has("失时索赔首位为 25—29 岁 32 536 例（11.91%），其后为 30—34 岁 32 380 例（11.86%）与 35—39 岁 30 698 例（11.24%）"))

chk("G3", "年龄维度排名与秩相关：死亡首位在失时索赔排第10、失时索赔首位在死亡排第9、Spearman −0.218、前五重合1",
    [age["fatal_top_category_ltc_rank"], age["ltc_top_category_fat_rank"], age["spearman_ltc_vs_fat_all"], age["top5_overlap_n"]],
    age["fatal_top_category_ltc_rank"] == 10 and age["ltc_top_category_fat_rank"] == 9
    and eq(age["spearman_ltc_vs_fat_all"], -0.218, 3) and eq(age["spearman_ltc_vs_fat_classified"], -0.218, 3)
    and age["top5_overlap_n"] == 1
    and has("死亡首位年龄组在失时索赔中排第 10，失时索赔首位年龄组在死亡中排第 9，两序列类目计数 Spearman 秩相关 −0.218，死亡前五与失时索赔前五仅重合 1 个"))

chk("G4", "事件维度：死亡首位有害物质接触620（63.92%，失时索赔23 654，每万例262.11），次位运输142（14.64%）、跌倒67（6.91%）、物体63（6.49%）、身体29（2.99%）",
    "event fatal top5",
    ev["top5_fatal"][0]["n"] == 620 and eq(ev["top5_fatal"][0]["share_pct"], 63.92, 2)
    and ev["top5_fatal"][1]["n"] == 142 and eq(ev["top5_fatal"][1]["share_pct"], 14.64, 2)
    and ev["top5_fatal"][2]["n"] == 67 and eq(ev["top5_fatal"][2]["share_pct"], 6.91, 2)
    and ev["top5_fatal"][3]["n"] == 63 and eq(ev["top5_fatal"][3]["share_pct"], 6.49, 2)
    and ev["top5_fatal"][4]["n"] == 29 and eq(ev["top5_fatal"][4]["share_pct"], 2.99, 2)
    and [c for c in ev["categories"] if "Exposure" in c["label"]][0]["ltc"] == 23654
    and eq([c for c in ev["categories"] if "Exposure" in c["label"]][0]["fat_to_ltc_per_10000"], 262.11, 2)
    and has("事件维度中，死亡首位为有害物质接触 620 例（63.92%，失时索赔 23 654 例，每万例 262.11），其后为运输事故 142 例（14.64%）、跌倒 67 例（6.91%）、物体与设备接触 63 例（6.49%）与身体反应与用力 29 例（2.99%）"))

chk("G5", "事件维度失时索赔首位身体反应与用力101 179（37.05%），次位物体60 814（22.27%）、跌倒53 593（19.63%）",
    "event ltc top3",
    ev["top5_ltc"][0]["n"] == 101179 and eq(ev["top5_ltc"][0]["share_pct"], 37.05, 2)
    and ev["top5_ltc"][1]["n"] == 60814 and eq(ev["top5_ltc"][1]["share_pct"], 22.27, 2)
    and ev["top5_ltc"][2]["n"] == 53593 and eq(ev["top5_ltc"][2]["share_pct"], 19.63, 2)
    and has("失时索赔首位为身体反应与用力 101 179 例（37.05%），其后为物体与设备接触 60 814 例（22.27%）与跌倒 53 593 例（19.63%）"))

chk("G6", "事件维度秩相关0.583（剔未分类0.452）、前五重合4、未分类死亡18（1.86%）",
    [ev["spearman_ltc_vs_fat_all"], ev["spearman_ltc_vs_fat_classified"], ev["top5_overlap_n"], ev["unclassified_fatalities"]],
    eq(ev["spearman_ltc_vs_fat_all"], 0.583, 3) and eq(ev["spearman_ltc_vs_fat_classified"], 0.452, 3)
    and ev["top5_overlap_n"] == 4 and ev["unclassified_fatalities"] == 18
    and eq(ev["unclassified_fatalities_share_pct"], 1.86, 2)
    and has("两序列秩相关 0.583（剔除未分类 0.452），前五重合 4 个，未分类死亡 18 例（1.86%）"))

chk("G7", "行业维度：死亡首位未编码NC 198（20.41%）；已编码首位农林渔业183（18.87%，失时索赔6 205，结构占比2.865%，每万例294.92）；其后建筑业155（15.98%）、制造业103（10.62%）、公共管理90（9.28%）",
    "industry fatal top5",
    ind["top5_fatal"][0]["n"] == 198 and eq(ind["top5_fatal"][0]["share_pct"], 20.41, 2)
    and ind["top5_fatal"][1]["n"] == 183 and eq(ind["top5_fatal"][1]["share_pct"], 18.87, 2)
    and ind["top5_fatal"][2]["n"] == 155 and eq(ind["top5_fatal"][2]["share_pct"], 15.98, 2)
    and ind["top5_fatal"][3]["n"] == 103 and eq(ind["top5_fatal"][3]["share_pct"], 10.62, 2)
    and ind["top5_fatal"][4]["n"] == 90 and eq(ind["top5_fatal"][4]["share_pct"], 9.28, 2)
    and [c for c in ind["categories"] if "Agriculture" in c["label"]][0]["ltc"] == 6205
    and eq([c for c in ind["categories"] if "Agriculture" in c["label"]][0]["fatality_share_pct"], 2.865, 3)
    and eq([c for c in ind["categories"] if "Agriculture" in c["label"]][0]["fat_to_ltc_per_10000"], 294.92, 2)
    and has("死亡首位为未编码 NC 198 例（20.41%），已编码首位为农林渔业 183 例（18.87%，失时索赔 6 205 例，类目结构死亡占比 2.865%，每万例 294.92），其后为建筑业 155 例（15.98%）、制造业 103 例（10.62%）与公共管理 90 例（9.28%）"))

chk("G8", "行业每万例居前：农林294.92、采矿216.76（45例，2 076）、公用事业105.68（8例，757）、建筑58.44",
    "industry per10000",
    [c for c in ind["categories"] if "Mining" in c["label"]][0]["fat"] == 45
    and [c for c in ind["categories"] if "Mining" in c["label"]][0]["ltc"] == 2076
    and eq([c for c in ind["categories"] if "Mining" in c["label"]][0]["fat_to_ltc_per_10000"], 216.76, 2)
    and [c for c in ind["categories"] if "Utilities" in c["label"]][0]["fat"] == 8
    and [c for c in ind["categories"] if "Utilities" in c["label"]][0]["ltc"] == 757
    and eq([c for c in ind["categories"] if "Utilities" in c["label"]][0]["fat_to_ltc_per_10000"], 105.68, 2)
    and eq([c for c in ind["categories"] if "Construction" in c["label"]][0]["fat_to_ltc_per_10000"], 58.44, 2)
    and has("每万例失时索赔对应的受理死亡居前的行业为农林渔业 294.92、采矿 216.76（45 例，2 076 例失时索赔）、公用事业 105.68（8 例，757 例）与建筑业 58.44"))

chk("G9", "行业失时索赔首位医疗与社会救助64 281（23.54%），次位制造业29 993（10.98%）、建筑业26 525（9.71%）、零售业22 973（8.41%）",
    "industry ltc top4",
    ind["top5_ltc"][0]["n"] == 64281 and eq(ind["top5_ltc"][0]["share_pct"], 23.54, 2)
    and ind["top5_ltc"][1]["n"] == 29993 and eq(ind["top5_ltc"][1]["share_pct"], 10.98, 2)
    and ind["top5_ltc"][2]["n"] == 26525 and eq(ind["top5_ltc"][2]["share_pct"], 9.71, 2)
    and ind["top5_ltc"][3]["n"] == 22973 and eq(ind["top5_ltc"][3]["share_pct"], 8.41, 2)
    and has("失时索赔首位为医疗与社会救助 64 281 例（23.54%），其后为制造业 29 993 例（10.98%）、建筑业 26 525 例（9.71%）与零售业 22 973 例（8.41%）"))

chk("G10", "行业秩相关0.528（0.498）、前五重合3、X抑制信息与金融业、企业管理业未列于死亡页签",
    [ind["spearman_ltc_vs_fat_all"], ind["spearman_ltc_vs_fat_classified"], ind["top5_overlap_n"]],
    eq(ind["spearman_ltc_vs_fat_all"], 0.528, 3) and eq(ind["spearman_ltc_vs_fat_classified"], 0.498, 3)
    and ind["top5_overlap_n"] == 3
    and ind["suppressed_fat_categories"] == ["51 - Information and Cultural Industries", "52 - Finance and Insurance"]
    and ind["not_listed_in_fatalities_sheet"] == ["55 - Management of Companies and Enterprises"]
    and has("两序列秩相关 0.528（剔除未分类 0.498），前五重合 3 个，信息与金融业死亡值被 X 抑制，企业管理业未列于死亡页签"))

chk("G11", "职业维度：死亡与失时索赔首位同为技工与运输设备操作469（48.35%）与85 488（31.31%），结构占比0.546%、每万例54.86；其后教育173（17.84%）、制造与公用87（8.97%）、自然资源85（8.76%）",
    "occupation top",
    occ["top5_fatal"][0]["n"] == 469 and eq(occ["top5_fatal"][0]["share_pct"], 48.35, 2)
    and occ["top5_ltc"][0]["n"] == 85488 and eq(occ["top5_ltc"][0]["share_pct"], 31.31, 2)
    and eq(occ["top5_fatal"][1]["share_pct"], 17.84, 2)
    and eq(occ["top5_fatal"][2]["share_pct"], 8.97, 2)
    and eq(occ["top5_fatal"][3]["share_pct"], 8.76, 2)
    and [c for c in occ["categories"] if c["label"].startswith("7 ")][0]["fatality_share_pct"] == 0.546
    and eq([c for c in occ["categories"] if c["label"].startswith("7 ")][0]["fat_to_ltc_per_10000"], 54.86, 2)
    and has("死亡首位与失时索赔首位同为技工、运输与设备操作及相关职业，分别为 469 例（48.35%）与 85 488 例（31.31%），类目结构死亡占比 0.546%，每万例 54.86")
    and has("教育、法律、社会、社区与政府服务 173 例（17.84%）、制造业与公用事业 87 例（8.97%）与自然资源、农业及相关生产 85 例（8.76%）"))

chk("G12", "职业自然资源结构死亡占比1.349%（85例对6 217），每万例136.72；失时索赔次位销售50 832（18.61%）、卫生45 822（16.78%）、教育36 109（13.22%）；秩相关0.273（0.317）；前五重合3；未分类43（4.43%）",
    "occupation rest",
    [c for c in occ["categories"] if "Natural resources" in c["label"]][0]["ltc"] == 6217
    and eq([c for c in occ["categories"] if "Natural resources" in c["label"]][0]["fatality_share_pct"], 1.349, 3)
    and eq([c for c in occ["categories"] if "Natural resources" in c["label"]][0]["fat_to_ltc_per_10000"], 136.72, 2)
    and occ["top5_ltc"][1]["n"] == 50832 and eq(occ["top5_ltc"][1]["share_pct"], 18.61, 2)
    and occ["top5_ltc"][2]["n"] == 45822 and eq(occ["top5_ltc"][2]["share_pct"], 16.78, 2)
    and occ["top5_ltc"][3]["n"] == 36109 and eq(occ["top5_ltc"][3]["share_pct"], 13.22, 2)
    and eq(occ["spearman_ltc_vs_fat_all"], 0.273, 3) and eq(occ["spearman_ltc_vs_fat_classified"], 0.317, 3)
    and occ["top5_overlap_n"] == 3 and occ["unclassified_fatalities"] == 43
    and eq(occ["unclassified_fatalities_share_pct"], 4.43, 2)
    and has("每万例 136.72") and has("销售与服务 50 832 例（18.61%）、卫生职业 45 822 例（16.78%）与教育、法律、社会 36 109 例（13.22%）")
    and has("两序列秩相关 0.273（剔除未分类 0.317），前五重合 3 个，未分类死亡 43 例（4.43%）"))

chk("G13", "四维前五重合1/4/3/3，合计失时索赔273 076、死亡970，年龄维度方向相反",
    [age["top5_overlap_n"], ev["top5_overlap_n"], ind["top5_overlap_n"], occ["top5_overlap_n"]],
    [age["top5_overlap_n"], ev["top5_overlap_n"], ind["top5_overlap_n"], occ["top5_overlap_n"]] == [1, 4, 3, 3]
    and all(x["total_ltc"] == 273076 and x["total_fatalities"] == 970 for x in [age, ev, ind, occ])
    and has("四个维度的死亡前五与失时索赔前五重合个数分别为 1、4、3、3，年龄维度方向相反"))

t6 = get_table("| 维度 | 死亡首位类目")
ok_t6 = t6 is not None and len(t6) == 4
if ok_t6:
    import re as _re
    def cat_pair(cell):
        m = _re.match(r"(.+?)（([\d ]+)，([\d.]+)）", cell)
        return (m.group(1), int(m.group(2).replace(" ", "")), float(m.group(3))) if m else (None, None, None)
    def sp_pair(cell):
        m = _re.match(r"([−\-\d.]+)（([−\-\d.]+)）", cell)
        if not m:
            return None, None
        return float(m.group(1).replace("−", "-")), float(m.group(2).replace("−", "-"))
    e_age = cat_pair(t6[0][1]), cat_pair(t6[0][2]), sp_pair(t6[0][5])
    ok_t6 = (t6[0][0] == "年龄" and e_age[0][1] == 560 and eq(e_age[0][2], 57.73, 2)
             and e_age[1][1] == 32536 and eq(e_age[1][2], 11.91, 2)
             and t6[0][3] == "10" and t6[0][4] == "9"
             and eq(e_age[2][0], -0.218, 3) and eq(e_age[2][1], -0.218, 3) and t6[0][6] == "1")
    e_ev = cat_pair(t6[1][1]), cat_pair(t6[1][2]), sp_pair(t6[1][5])
    ok_t6 = ok_t6 and (t6[1][0] == "事件" and e_ev[0][1] == 620 and eq(e_ev[0][2], 63.92, 2)
                       and e_ev[1][1] == 101179 and eq(e_ev[1][2], 37.05, 2)
                       and t6[1][3] == "4" and t6[1][4] == "5"
                       and eq(e_ev[2][0], 0.583, 3) and eq(e_ev[2][1], 0.452, 3) and t6[1][6] == "4")
    e_ind = cat_pair(t6[2][1]), cat_pair(t6[2][2]), sp_pair(t6[2][5])
    ok_t6 = ok_t6 and (t6[2][0] == "行业" and e_ind[0][1] == 198 and eq(e_ind[0][2], 20.41, 2)
                       and e_ind[1][1] == 64281 and eq(e_ind[1][2], 23.54, 2)
                       and t6[2][3] == "5" and t6[2][4] == "10"
                       and eq(e_ind[2][0], 0.528, 3) and eq(e_ind[2][1], 0.498, 3) and t6[2][6] == "3")
    e_occ = cat_pair(t6[3][1]), cat_pair(t6[3][2]), sp_pair(t6[3][5])
    ok_t6 = ok_t6 and (t6[3][0] == "职业" and e_occ[0][1] == 469 and eq(e_occ[0][2], 48.35, 2)
                       and e_occ[1][1] == 85488 and eq(e_occ[1][2], 31.31, 2)
                       and t6[3][3] == "1" and t6[3][4] == "1"
                       and eq(e_occ[2][0], 0.273, 3) and eq(e_occ[2][1], 0.317, 3) and t6[3][6] == "3")
chk("G14", "表6四行逐格一致（首位类目计数与占比、排名、Spearman两版、前五重合）", "4 rows", ok_t6)


# ============================================================ H. discussion and conclusions
chk("H1", "3.1四点发现关键数字与结果一致",
    "3.1",
    has("1993 至 2025 年失时索赔由 424 848 例降至 273 076 例（−35.72%，年变化 −1.50%，95% CI −2.98% 至 −0.57%），受理死亡由 758 例升至 970 例（+27.97%，年变化 +0.81%，95% CI −0.12% 至 +1.34%），死亡—失时索赔计数比由 17.842 例升至 35.521 例（95% CI 33.351 至 37.833），2010 年峰值 40.569 例")
    and has("失时索赔 11 个有定义辖区全部下降，但死亡两端可比的 10 个辖区 5 升 5 降")
    and has("全国死亡净增 212 例中 QC 与 AB 合计贡献 190 例（89.62%）")
    and has("ON 与 NL 恰为 2.000 倍，YT 774 例只在 NWISP，全国差 75 515 例等于三处差额之和，死亡差 4 例等于 YT 2024 年死亡"))

chk("H2", "3.2引用数值：65岁及以上占死亡57.73%、有害物质接触63.92%、2025每万例约7倍、KSM 381+661、−2.05与−2.12",
    "3.2-3.3",
    has("2025 年 65 岁及以上占死亡 57.73%、有害物质接触事件占 63.92%")
    and has("KSM 2024 年损伤 381 例加职业病 661 例")
    and has("失时索赔年变化从 BC 的 −0.87% 到 ON 的 −2.66%")
    and has("失时索赔 1982 年 479 558 例经 1989 年峰值 620 979 例与 2015 年谷值 232 629 例降至 2025 年 273 076 例")
    and has("若使用未校正的 2024 年值，会低估 2024 年死亡—失时索赔计数比（30.521 对校正后 38.997）")
    and has("两种口径下全期失时索赔年变化为 −2.05% 与 −2.12%，截至 2023 年为 −2.24%，方向一致")
    and has("从 MB 的 10.72 到 PE 的 76.27，相差约 7 倍"))

chk("H3", "3.4局限：六项局限、40%漏报、55个X抑制格、5升5降、约7倍；Tucker报告第11页确有Shannon与Lowe 2002 40%未申报",
    "40%",
    has("本文有七项主要局限")
    and has("Tucker 与 Keefe 报告引述的加拿大漏报估计可达 40% 左右[2]")
    and has("源报告 Table 22（死亡表）有 55 个 X 抑制格，PE 与 YT 的 1993 年死亡为 X")
    and has("辖区间死亡变化 5 升 5 降与 2025 年死亡—失时索赔计数比相差约 7 倍"))

tucker_pdf = RAW / "2026ReportonWorkplaceFatalitiesandInjuriesApril27.pdf"
doc = pymupdf.open(tucker_pdf)
p11 = doc[10].get_text()
chk("H4", "Tucker与Keefe 2026报告第11页原文载40%未申报（Shannon and Lowe 2002）",
    "page 11",
    "40% of eligible claims were not reported" in p11
    and "Shannon and Lowe" in p11)
doc.close()

chk("H5", "结论四条关键数字与正文摘要一致",
    "conclusion",
    has("1) 加拿大 12 个工伤补偿辖区 1982 至 2025 年受理失时索赔由 479 558 例降至 273 076 例（−43.06%，−2.05%/年，95% CI −3.21% 至 −1.47%），1993 至 2025 年受理死亡由 758 例升至 970 例（+27.97%，+0.81%/年，95% CI −0.12% 至 +1.34%），同窗口死亡—失时索赔计数比由 17.842 例升至 35.521 例（95% CI 33.351 至 37.833）")
    and has("2) 11 个有定义辖区失时索赔全部下降，死亡两端可比 10 个辖区 5 升 5 降，全国死亡净增 212 例中 QC 与 AB 合计 190 例（89.62%），未发现 σ 与 β 收敛证据")
    and has("3) 2024 年 NWISP 失时索赔比 KSM 高 75 515 例，差额可逐辖区闭合为 ON 与 NL 的 2.000 倍加 YT 774 例，死亡差 4 例等于 YT 2024 年死亡，2025 年全国失时索赔 273 076 例与 2023 年 274 022 例相差 −0.35%，三处跳升未延续，趋势敏感性 14 个场景点估计方向一致")
    and has("4) 2025 年死亡计数集中在 65 岁及以上（57.73%）与有害物质接触事件（63.92%），失时索赔计数集中在 25—29 岁（11.91%）与身体反应与用力（37.05%），年龄维度两序列数量 Spearman 秩相关 −0.218"))


# ============================================================ J. abstracts (Chinese and English)
chk("J1", "中文摘要关键数字与正文一致（−43.06/−2.05、+27.97/+0.81、17.842→35.521、5升5降、75 515、57.73/63.92、11.91/37.05）",
    "abstract",
    has("失时索赔1982年479 558例降至2025年273 076例（−43.06%，−2.05%/年）")
    and has("受理死亡1993年758例升至2025年970例（+27.97%，+0.81%/年，95% CI跨0）")
    and has("死亡/失时索赔计数比（分子分母非同一批）由17.842升至35.521")
    and has("可比辖区死亡5升5降")
    and has("QC与AB占死亡净增89.62%")
    and has("2024年NWISP失时索赔较KSM高75 515例")
    and has("2025年死亡65岁及以上占57.73%，有害物质接触占63.92%"))

en_line = lines[28]
chk("J2", "英文摘要关键数字与正文一致（含ten/four敏感性场景）",
    "abstract-en",
    all(t in en_line for t in ["479,558", "273,076", "−43.06%", "−2.05% per year", "758", "970",
                               "+27.97%", "+0.81% per year", "17.842", "35.521", "40.569",
                               "342,714", "267,199", "75,515", "2.000", "57.73%", "63.92%",
                               "11.91%", "37.05%", "ten sensitivity scenarios", "four for fatalities",
                               "10 jurisdictions", "5 and fell in 5", "89.62%", "crossing zero",
                               "numerator and denominator not the same claims"])
    and eq(len(en_line.split()), 294, 0))

# ============================================================ I. figures and captions
def read_csv(p):
    return list(csv.DictReader(io.open(p, encoding="utf-8-sig")))

f1 = read_csv(FIG / "Figure1_source.csv")
nat_map = {int(r["year"]): r for r in nat_rows}
ok_f1 = len(f1) == 44
for r in f1:
    y = int(r["year"])
    src = nat_map[y]
    ok_f1 = ok_f1 and r["ltc_published"] == src["ltc_total"]
    ok_f1 = ok_f1 and r["ltc_ksm_adjusted"] == src["ltc_ksm_adj_total"]
    ok_f1 = ok_f1 and r["fatalities_published"] == src["fatalities_total"]
    ok_f1 = ok_f1 and r["fatalities_ksm_adjusted"] == src["fatalities_ksm_adj_total"]
    ok_f1 = ok_f1 and r["fatalities_per_10000_ltc_published"] == src["fatalities_per_10000_ltc"]
    ok_f1 = ok_f1 and r["fatalities_per_10000_ltc_ksm"] == src["fatalities_per_10000_ltc_ksm"]
chk("I1", "Figure1_source.csv 44行逐年与national_series_1982_2025.csv逐列一致", len(f1), ok_f1)

f2 = read_csv(FIG / "Figure2_source.csv")
ok_f2 = len(f2) == 12
for r in f2:
    code = r["jurisdiction"]
    ex = j[code]
    ok_f2 = ok_f2 and int(r["ltc_1982"]) == ex["ltc_1982"] and int(r["ltc_2025"]) == ex["ltc_2025"]
    if ex["ltc_change_pct_1982_2025"] is None:
        ok_f2 = ok_f2 and r["ltc_change_pct_1982_2025"] == "" and r["ltc_annual_pct"] == ""
    else:
        ok_f2 = ok_f2 and eq(float(r["ltc_change_pct_1982_2025"]), ex["ltc_change_pct_1982_2025"], 2)
        ok_f2 = ok_f2 and eq(float(r["ltc_annual_pct"]), ex["ltc_slope_1982_2025"]["annual_pct"], 2)
    ok_f2 = ok_f2 and (r["fat_1993"] == "X" if ex["fat_1993"] is None else int(r["fat_1993"]) == ex["fat_1993"])
    ok_f2 = ok_f2 and (r["fat_2025"] == "X" if ex["fat_2025"] is None else int(r["fat_2025"]) == ex["fat_2025"])
    if ex["fat_change_pct_1993_2025"] is not None:
        ok_f2 = ok_f2 and eq(float(r["fat_change_pct_1993_2025"]), ex["fat_change_pct_1993_2025"], 2)
        ok_f2 = ok_f2 and eq(float(r["fat_annual_pct"]), ex["fat_slope_1993_2025"]["annual_pct"], 2)
    else:
        ok_f2 = ok_f2 and r["fat_change_pct_1993_2025"] == "" and r["fat_annual_pct"] == ""
    ok_f2 = ok_f2 and int(r["fat_x_years_1993_2025"]) == ex["fat_x_years_1993_2025"]
    if ex["fat_per_10000_ltc_2025"] is not None:
        ok_f2 = ok_f2 and eq(float(r["fat_per_10000_ltc_2025"]), ex["fat_per_10000_ltc_2025"], 2)
    else:
        ok_f2 = ok_f2 and r["fat_per_10000_ltc_2025"] == ""
chk("I2", "Figure2_source.csv 12行与results辖区字段逐列一致（含X与空值）", len(f2), ok_f2)

f3 = read_csv(FIG / "Figure3_source.csv")
ok_f3 = len(f3) == 54
idx = {(dim, c["label"]): c for dim, v in [("age", age), ("event", ev), ("industry", ind), ("occupation", occ)] for c in v["categories"]}
for r in f3:
    key = (r["dimension"], r["category"])
    ex = idx.get(key)
    if ex is None:
        ok_f3 = False
        continue
    ok_f3 = ok_f3 and int(r["lost_time_claims"]) == ex["ltc"]
    ok_f3 = ok_f3 and (r["fatalities"] == "" if ex["fat"] is None else int(r["fatalities"]) == ex["fat"])
    ok_f3 = ok_f3 and eq(float(r["share_ltc_pct"]), ex["share_ltc_pct"], 3)
    ok_f3 = ok_f3 and (r["share_fat_pct"] == "" if ex["share_fat_pct"] is None else eq(float(r["share_fat_pct"]), ex["share_fat_pct"], 3))
    ok_f3 = ok_f3 and (r["fat_suppressed"] == "1") == bool(ex["fat_suppressed"])
chk("I3", "Figure3_source.csv 54行（12+9+21+12）与structure_2025四维类目逐行一致", len(f3), ok_f3)

fsj = json.load(io.open(FIG / "figure_sources.json", encoding="utf-8"))
ok_hash = fsj["results_sha256"] == res_sha
ok_hash = ok_hash and fsj["national_series_sha256"] == hashlib.sha256((D2 / "national_series_1982_2025.csv").read_bytes()).hexdigest()
for fig_name in ["Figure1", "Figure2", "Figure3"]:
    meta = fsj["figures"][fig_name]
    for ext in ["png", "tif", "source_csv"]:
        v = meta[ext]
        fp = FIG / v["name"]
        ok_hash = ok_hash and fp.exists() and hashlib.sha256(fp.read_bytes()).hexdigest() == v["sha256"]
        ok_hash = ok_hash and fp.stat().st_size == v["bytes"]
chk("I4", "figure_sources.json：results与national_series的SHA-256一致，9个图件/源CSV的SHA-256与字节一致", "9 files", ok_hash)

capfile = io.open(FIG / "figure_captions.md", encoding="utf-8").read()
cap_lines = [l.strip() for l in capfile.splitlines() if l.strip().startswith("**Figure")]
ms_caps = {}
for i in [293, 295, 297]:
    ln = lines[i - 1].strip()
    m = re.match(r"\*\*(Figure \d)\*\*", ln)
    if m:
        ms_caps[m.group(1)] = ln
ok_cap = len(ms_caps) == 3
for cl in cap_lines:
    m = re.match(r"\*\*(Figure \d)\*\*", cl)
    ok_cap = ok_cap and m and ms_caps.get(m.group(1)) == cl
chk("I5", "稿件三条图注L293/L295/L297与figure_captions.md逐字一致", list(ms_caps), ok_cap)

vfig = json.load(io.open(FIG / "verify_figures.json", encoding="utf-8"))
chk("I6", "verify_figures.json 3图600dpi断言通过且PNG/TIF各3件存在",
    vfig.get("assertions_passed"),
    vfig.get("assertions_passed") is True and vfig.get("n_figures") == 3
    and all((FIG / f"Figure{i}.png").exists() and (FIG / f"Figure{i}.tif").exists() for i in [1, 2, 3])
    and all(abs(c["dpi"][0] - 600) < 1 for c in vfig["checks"]))
chk("I7", "正文引用图1、图2、图3各至少一处",
    ["图1", "图2", "图3"],
    all(has(f"图 {i}") for i in [1, 2, 3]))


# ============================================================ K. structure and format
body = text
cits = re.findall(r"\[(\d+(?:[-,，]\d+)*)\]", body.split("## 参考文献")[0])
seen = []
for c in cits:
    for part in re.split(r"[,，]", c):
        if "-" in part:
            a, b = part.split("-")
            nums = list(range(int(a), int(b) + 1))
        else:
            nums = [int(part)]
        for n_ in nums:
            if n_ not in seen:
                seen.append(n_)
refs = re.findall(r"^\[(\d+)\]", text.split("## 参考文献")[1], re.M)
chk("K1", "引用首现顺序1—17连续且17条文献全被引", seen,
    seen == list(range(1, 18)) and refs == [str(i) for i in range(1, 18)])
self_cites = [l for l in text.splitlines() if l.startswith("[") and "中国安全科学学报" in l]
chk("K2", "本刊自引3条（[14][15][16]）", len(self_cites),
    len(self_cites) == 3 and all(tag in self_cites[i] for i, tag in enumerate(["[14]", "[15]", "[16]"])))
decl_keys = ["伦理声明", "数据与代码可用性", "利益冲突", "基金", "作者贡献", "AI使用披露"]
chk("K3", "声明段含六项", decl_keys, all(k in text for k in decl_keys))
chk("K4", "作者署名与通讯：杨卫华一作、王呈瑄二作加通讯，邮箱16263597@cumt.edu.cn",
    "杨卫华，王呈瑄",
    has("**作者：** 杨卫华，王呈瑄") and has("**通信作者：** 王呈瑄，E-mail：16263597@cumt.edu.cn"))
abs_txt = lines[22]
chk("K5", "中文摘要四要素与中英文关键词各6个",
    "6/6",
    all(k in abs_txt for k in ["【目的】", "【方法】", "【结果】", "【结论】"])
    and len(re.search(r"\*\*关键词：\*\* (.*)", text).group(1).split("，")) == 6
    and len(re.search(r"\*\*Keywords:\*\* (.*)", text).group(1).split(";")) == 6)
chk("K6", "主表6个（表1至表6 markdown表头6处）",
    6,
    all(t is not None for t in [t1, t2, t3, t4, t5, t6])
    and all(k in text for k in ["表 1 全国", "表 2 失时", "表 3 12 个辖区", "表 4 2024年", "表 5 12 个辖区", "表 6 2025年"]))
chk("K7", "中图分类号X928 文献标志码A", True, has("**中图分类号：** X928　　**文献标志码：** A"))

abs_cjk = sum(1 for c in abs_txt if "\u4e00" <= c <= "\u9fff")
en_abs = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Keywords", text, re.S).group(1)
en_words = len(en_abs.split())
obs = {"chinese_abstract_chars": len(abs_txt), "chinese_abstract_cjk": abs_cjk,
       "english_abstract_words": en_words, "references": len(refs), "self_citations": len(self_cites),
       "tables": 6, "figures": 3}

# ============================================================ L. v2 to v3 revision (Gate B v1 P0/P1/P2)
V2 = D3 / "Manuscript_zh_v2_中国安全科学学报.md"
v2_text = io.open(V2, encoding="utf-8").read()
v2_sha = hashlib.sha256(V2.read_bytes()).hexdigest()
v2_lines = v2_text.splitlines()
chk("L1", "v2原稿未改（SHA 7b6ac9aa…77ae6，295行），v3原稿未改（SHA 8920e624…4d793，297行），v4原稿未改（SHA 24912a1f…01ef9e8），v5为297行且首行为v5标识，无v1残行",
    [v2_sha[:8], len(lines)],
    v2_sha.startswith("7b6ac9aa") and len(v2_lines) == 295 and len(lines) == 297
    and hashlib.sha256((D3 / "Manuscript_zh_v3_中国安全科学学报.md").read_bytes()).hexdigest().startswith("8920e624")
    and len(io.open(D3 / "Manuscript_zh_v3_中国安全科学学报.md", encoding="utf-8").read().splitlines()) == 297
    and lines[0] == "> 中文投稿稿 v5（《中国安全科学学报》格式源稿）"
    and "中文投稿稿 v1" not in text and "中文投稿稿 v4" not in lines[0]
    and hashlib.sha256((D3 / "Manuscript_zh_v4_中国安全科学学报.md").read_bytes()).hexdigest().startswith("24912a1f"))
chk("L2", "P0-1：2025年回落至2023年基线（−0.35%）、2025暂定口径与截至2023年端点敏感性写入2.2与3.3",
    "−0.35",
    has("2025 年失时索赔全国 273 076 例，与 2023 年的 274 022 例仅相差 −0.35%")
    and has("2025 年 ON 为 76 912 例（2023 年 72 027 例）、NL 为 2 910 例（3 176 例）、YT 为 373 例（367 例）")
    and has("2025 年发布值视为暂定口径")
    and has("该端点下失时索赔年变化 −2.24%、受理死亡 +0.86%"))
chk("L3", "P0-2：STROBE 13c补充S1筛选表与16a区间估计写入；13a/b数据筛选流程引用Table S1",
    "Table S1",
    has("数据筛选与核对流程（各表单元数、X 格、可比辖区、双来源核对与结构类目）见补充材料表 S1")
    and (D3 / "补充材料_表S1_数据筛选流程.md").exists()
    and has("年变化率 95% 置信区间用成对移动块 bootstrap")
    and has("95% 置信区间用计数比的 Poisson 对数正态近似")
    and has("σ 年度趋势斜率用块长 4 年的移动块 bootstrap")
    and has("辖区有放回重抽样 bootstrap（10 000 次）区间"))
chk("L4", "P0-3：数据与代码可用性写入公开仓库链接",
    "github",
    has("https://github.com/wangchengxuanjunhui/awcbc-work-injury-trends"))
chk("L5", "P1-1：收敛措辞改为未发现证据并补区间与Newey-West",
    "未发现",
    "收敛不成立" not in text and "未显示绝对收敛" not in text
    and has("三个斜率的区间均跨 0，未发现绝对收敛证据")
    and has("Newey-West 异方差自相关稳健标准误（滞后 3 年）")
    and has("其移动块 bootstrap 区间跨 0，长期上升趋势的统计稳健性弱于失时索赔的下降趋势"))
chk("L6", "P1-2：计数比不是率，并补Tucker报告2024年全职等效雇员分母率对照",
    "计数比",
    has("死亡—失时索赔计数比的分子与分母不是同一批索赔，它不是每十万工作者死亡率")
    and has("2024 年每 100 全职等效雇员失时伤害率在 MB 为 2.6、BC 为 2.0、QC 为 1.8、AB 为 1.4")
    and has("而同年 KSM 失时索赔计数 QC 为 75 642、BC 为 54 993、AB 为 28 286、MB 为 14 035"))
chk("L7", "P1-3/P1-4/P1-5/P1-6：计数份额限定、摘要压缩、中国可迁移性段、2024断点竞争性解释",
    "P1",
    has("上述占比均为补偿受理计数的份额，未按就业人数、劳动力年龄或行业构成标准化")
    and len(lines[22]) <= 410
    and has("上述文献与方法对国内读者具有方法学参照价值")
    and has("ON 与 NL 在 2024 年恰为 KSM 的 2.000 倍，这种整数倍关系更像数据版本、重复计数或口径调整")
    and has("其可检验含义是：若属版本或重复计数，官方修订或回复后 2024 年值应回到 2023 年水平"))
chk("L8", "P2：七项局限、源报告Table 22表述、参考文献[2][5]稳定获取核对记录",
    "七项",
    has("本文有七项主要局限")
    and has("源报告 Table 22（死亡表）有 55 个 X 抑制格")
    and has("第七，β 收敛样本仅 10 至 11 个辖区，检验功效有限")
    and has("2025 年结构为单年横断面，未取得历史年份的四维工作簿作对照"))

# ============================================================ M. v3 bootstrap and endpoint analysis
BS = json.load(io.open(D3 / "bootstrap_v3_results.json", encoding="utf-8"))
ts = BS["trend_slope_ci"]
rc = BS["ratio_poisson_ci"]
sg = BS["sigma_ci"]
bt = BS["beta_boot_ci"]
ep = BS["endpoint_2025"]
fc = BS["flow_counts"]
chk("M1", "趋势斜率MBB区间与Newey-West区间与bootstrap_v3_results.json一致",
    "5 windows",
    ts["ltc_1982_2025"]["mbb95_annual_pct"] == [-3.21, -1.47]
    and ts["ltc_1993_2025"]["mbb95_annual_pct"] == [-2.98, -0.57]
    and ts["fat_1993_2025"]["mbb95_annual_pct"] == [-0.12, 1.34]
    and ts["ltc_1982_2023"]["mbb95_annual_pct"] == [-3.32, -1.81]
    and ts["fat_1993_2023"]["mbb95_annual_pct"] == [-0.28, 1.62]
    and has("−3.21% 至 −1.47%") and has("−2.98% 至 −0.57%") and has("−0.12% 至 +1.34%")
    and has("Newey-West（滞后 3 年）95% CI 三行依次为 −2.73% 至 −1.36%、−2.28% 至 −0.72% 与 +0.39% 至 +1.23%"))
chk("M2", "每万例死亡比Poisson区间与2025对1993升幅一致",
    "17.842/35.521",
    rc["1993"]["low"] == 16.615 and rc["1993"]["high"] == 19.159
    and rc["2025"]["low"] == 33.351 and rc["2025"]["high"] == 37.833
    and rc["ratio_of_ratios_2025_vs_1993"]["pct_change_point"] == 99.09
    and rc["ratio_of_ratios_2025_vs_1993"]["pct_change_low"] == 81.02
    and rc["ratio_of_ratios_2025_vs_1993"]["pct_change_high"] == 118.96
    and has("17.842 例（95% CI 16.615 至 19.159）升至 2025 年 35.521 例（95% CI 33.351 至 37.833）")
    and has("升幅 99.09%（95% CI 81.02% 至 118.96%）"))
chk("M3", "2025端点核对数字（全国−0.35%、ON/NL/YT、每万例35.521与2023年38.574、−7.91%）与json一致",
    "endpoint",
    ep["national_ltc"]["pct_2025_vs_2023"] == -0.35
    and ep["jurisdiction_ltc_2023_2024_2025"]["ON"]["2025"] == 76912
    and ep["jurisdiction_ltc_2023_2024_2025"]["NL"]["2025"] == 2910
    and ep["jurisdiction_ltc_2023_2024_2025"]["YT"]["2025"] == 373
    and ep["ratio_2021_2023_2024pub_2024ksm_2025"]["pct_2025_vs_2023"] == -7.91
    and rc["ratio_change_2025_vs_2023_pct"]["low"] == -15.61
    and rc["ratio_change_2025_vs_2023_pct"]["high"] == 0.49
    and has("2025 年死亡—失时索赔计数比 35.521 例，2023 年为 38.574 例、2021 年为 38.995 例、2024 年 KSM 校正为 38.997 例")
    and has("2025 对 2023 变化 −7.91%，95% CI −15.61% 至 +0.49%"))
chk("M4", "表5收敛区间逐格与json一致（σ三条趋势与β三个bootstrap区间）",
    "table5",
    sg["sigma_ltc_all_1982_2025"]["mbb95_slope"] == [-0.00375, 0.00465]
    and sg["sigma_ltc_excl_yt_1982_2025"]["mbb95_slope"] == [-0.00341, 0.00101]
    and sg["sigma_fat_1993_2025"]["mbb95_slope"] == [-0.00435, 0.00605]
    and bt["ltc_1982_2025"]["boot95_slope"] == [-0.0782, 0.1633]
    and bt["ltc_1982_2023"]["boot95_slope"] == [-0.0501, 0.1555]
    and bt["fat_1993_2025"]["boot95_slope"] == [-0.0508, 0.3567]
    and t5 is not None and len(t5) == 11 and len(t5[0]) == 6
    and t5[1][4] == "−0.00375 至 +0.00465" and t5[3][4] == "−0.00341 至 +0.00101"
    and t5[5][4] == "−0.00435 至 +0.00605"
    and t5[6][4] == "−0.0782 至 +0.1633" and t5[7][4] == "−0.0501 至 +0.1555"
    and t5[8][4] == "−0.0508 至 +0.3567")
chk("M5", "数据筛选流程计数与bootstrap_v3_results.json一致（528/55/341/54类目等）",
    "flow",
    fc["table1_ltc_cells"] == 528 and fc["table1_ltc_numeric"] == 528
    and fc["table22_fat_cells"] == 396 and fc["table22_fat_suppressed_x"] == 55
    and fc["table22_fat_numeric"] == 341 and fc["structure_2025_categories"] == 54
    and fc["table22_fat_x_by_jur"]["PE"] == 21 and fc["table22_fat_x_by_jur"]["YT"] == 25
    and fc["table22_fat_x_by_jur"]["NT/NU"] == 9)

# ============================================================ N. v4 Gate B v3 P1 implementation
chk("N1", "计数比改名并说明分子分母非同一批索赔：全文无致死比，正文/摘要/讨论/表格均改为死亡—失时索赔计数比",
    "count-ratio rename",
    "致死比" not in text
    and "每万例受理失时索赔对应" not in txt_ns
    and has("同窗口计数比定义为当年受理死亡数除以当年受理失时索赔数再乘以 10 000，即每万例当年受理失时索赔对应的当年受理死亡数，全文简称死亡—失时索赔计数比")
    and has("该指标的两端不是同一批索赔：受理死亡按补偿机构受理年份记录，可能在事故或发病多年后才被受理，并包含与当年失时索赔无关的职业病死亡，因此它只表示两类行政受理计数的相对规模，不是致死概率、病死率或每十万工作者死亡率")
    and has("类目死亡—失时索赔计数比（类目受理死亡数除以类目受理失时索赔数乘 10 000，分子分母非同一批索赔）")
    and has("文中每万例失时索赔死亡数为当年受理死亡数与当年受理失时索赔数的计数比，分子与分母同样不是同一批索赔")
    and has("死亡—失时索赔计数比的分子与分母不是同一批索赔，它不是致死概率，也不是每十万工作者死亡率")
    and has("表 1 与图 1 给出全国趋势与死亡—失时索赔计数比")
    and has("该计数比为当年受理死亡数与当年受理失时索赔数之比，分子与分母不是同一批索赔"))

chk("N2", "摘要压缩与要点：中文399字符（211汉字）<=400含95% CI跨0与计数比非同一批，英文294词含crossing zero与non-congruence",
    "abstracts",
    len(lines[22]) == 399 and len(lines[22]) <= 400
    and sum(1 for c in lines[22] if "\u4e00" <= c <= "\u9fff") == 211
    and "95% CI跨0" in lines[22]
    and "死亡/失时索赔计数比（分子分母非同一批）" in lines[22]
    and "QC与AB占死亡净增89.62%" in lines[22]
    and len(en_line.split()) == 294 and len(en_line.split()) <= 300
    and "crossing zero" in en_line
    and "numerator and denominator not the same claims" in en_line
    and "Quebec and Alberta accounted for 89.62%" in en_line
    and len(io.open(D3 / "Manuscript_zh_v3_中国安全科学学报.md", encoding="utf-8").read().splitlines()[22]) == 422)

ltc_map = {}
for r in ltc_rows:
    ltc_map.setdefault(r["jurisdiction"], {})[int(r["year"])] = int(r["lost_time_claims"])
sigma_ok = (
    all(ltc_map["YT"][y] == 0 for y in range(1982, 1991))
    and all(ltc_map["YT"][y] > 0 for y in range(1991, 2026))
    and all(eq(cv["sigma_ln_ltc_by_year"][str(y)], cv["sigma_ln_ltc_excl_yt_by_year"][str(y)], 3)
            for y in range(1982, 1991))
    and any(abs(cv["sigma_ln_ltc_by_year"][str(y)] - cv["sigma_ln_ltc_excl_yt_by_year"][str(y)]) > 1e-9
            for y in range(1991, 2026))
)
chk("N3", "σ含YT为非平衡样本：1982—1990年YT为0不取对数(n=11)与剔除YT一致，1991年起n=12；1.2/2.5/表5/表注均标注",
    "sigma unbalanced",
    sigma_ok
    and has("1982—1990 年 YT 失时索赔为 0 不取对数，该年度纳入 11 个辖区，1991—2025 年纳入 12 个辖区，故含 YT 的序列为非平衡样本，只作敏感性对照。主参照为全期 11 个辖区的剔除 YT 平衡样本")
    and has("含 YT 的 σ 序列为非平衡样本（1982—1990 年 YT 为 0 不取对数、n=11，1991—2025 年 n=12）")
    and has("该上升主要反映 YT 自 1991 年进入正值序列的样本构成变化，不能解释为辖区离散度上升")
    and has("σ（ln 失时索赔，非平衡样本）1982—1984 年均值")
    and has("σ（ln 失时索赔，非平衡样本）2023—2025 年均值")
    and has("11 辖区（YT=0 不取对数）")
    and has("44 年（11/12）")
    and has("含 YT 的 σ 为非平衡样本，1982—1990 年 YT 为 0 不取对数（n=11），1991 年起 YT 为正值（n=12），其趋势斜率受样本构成变化影响，只作敏感性对照，剔除 YT 的 11 辖区平衡样本为主参照"))

qc_ch = j["QC"]["fat_2025"] - j["QC"]["fat_1993"]
ab_ch = j["AB"]["fat_2025"] - j["AB"]["fat_1993"]
nat_ch = fat_full["last"] - fat_full["first"]
sum10 = sum(j[c]["fat_2025"] - j[c]["fat_1993"] for c in jur_list
            if j[c]["fat_2025"] is not None and j[c]["fat_1993"] is not None)
other8 = sum10 - qc_ch - ab_ch
share = round((qc_ch + ab_ch) / nat_ch * 100, 2)
chk("N4", "全国死亡净增212例中QC +123与AB +67合计190例（89.62%），10个可比辖区净增204例、其余8个+14例、残差+8例",
    "QC/AB decomposition",
    qc_ch == 123 and ab_ch == 67 and nat_ch == 212 and qc_ch + ab_ch == 190
    and sum10 == 204 and other8 == 14 and nat_ch - sum10 == 8
    and share == 89.62
    and has("全国受理死亡由 1993 年 758 例升至 2025 年 970 例，净增 212 例")
    and has("10 个可比辖区合计净增 204 例，其中 QC 由 134 例增至 257 例（+123 例）、AB 由 77 例增至 144 例（+67 例），两者合计 +190 例，占全国净增的 89.62%")
    and has("其余 8 个可比辖区合计 +14 例（ON +25、BC +14、NL +6，NS −13、MB −10、SK −6、NB −1、NT/NU −1）")
    and has("PE 与 YT 因 1993 年死亡为 X 不参与比较，残差 +8 例来自 PE 与 YT 的不可比部分（PE 2025 年为 9 例，1993 年 PE 与 YT 及 2025 年 YT 为 X），不能单独归因于 PE")
    and has("全国死亡净增 212 例中 QC 与 AB 合计贡献 190 例（89.62%）")
    and has("全国死亡净增 212 例中 QC 与 AB 合计 190 例（89.62%）"))


# ============================================================ O. v5 Gate B v4 P1/P2 implementation
st_rows_o = list(csv.DictReader(io.open(D2 / "structure_2025_long.csv", encoding="utf-8-sig")))


def st_row_o(dim, cat):
    for r in st_rows_o:
        if r["dimension"] == dim and r["category"] == cat:
            return r
    return None


age65_o = st_row_o("age", "65 years and over")
ind11_o = st_row_o("industry", "11 - Agriculture, Forestry, Fishing and Hunting")
occ7_o = st_row_o("occupation", "7 - Trades, transport and equipment operators and related occupations")
occ8_o = st_row_o("occupation", "8 - Natural resources, agriculture and related production occupations")
share_calc = {
    "age65": round(int(age65_o["fatalities"]) / (int(age65_o["fatalities"]) + int(age65_o["lost_time_claims"])) * 100, 3),
    "ind11": round(int(ind11_o["fatalities"]) / (int(ind11_o["fatalities"]) + int(ind11_o["lost_time_claims"])) * 100, 3),
    "occ7": round(int(occ7_o["fatalities"]) / (int(occ7_o["fatalities"]) + int(occ7_o["lost_time_claims"])) * 100, 3),
    "occ8": round(int(occ8_o["fatalities"]) / (int(occ8_o["fatalities"]) + int(occ8_o["lost_time_claims"])) * 100, 3),
}
chk("O1", "D-P1-1 结构死亡占比定义改为类目死亡数除以类目死亡数与类目失时索赔数之和，f/(f+l)复算4.508/2.865/0.546/1.349与CSV一致，旧定义无残留",
    share_calc,
    share_calc == {"age65": 4.508, "ind11": 2.865, "occ7": 0.546, "occ8": 1.349}
    and has("类目内结构死亡占比（类目死亡数除以类目死亡数与类目失时索赔数之和）")
    and "类目死亡数除以类目失时索赔数）" not in text
    and eq(float(age65_o["fatality_share_pct"]), 4.508, 3)
    and eq(float(ind11_o["fatality_share_pct"]), 2.865, 3)
    and eq(float(occ7_o["fatality_share_pct"]), 0.546, 3)
    and eq(float(occ8_o["fatality_share_pct"]), 1.349, 3)
    and has("类目结构死亡占比 4.508%") and has("类目结构死亡占比 2.865%")
    and has("类目结构死亡占比 0.546%") and has("结构死亡占比 1.349%"))

fat_n = {}
for r in fat_rows:
    y = int(r["year"])
    val = r["fatalities"].strip()
    fat_n.setdefault(y, 0)
    if val not in ("", "X") and float(val) > 0:
        fat_n[y] += 1
fat_n_ok = (fat_n[1993] == 10 and fat_n[1994] == 11 and fat_n[1995] == 10
            and fat_n[2023] == 9 and fat_n[2024] == 12 and fat_n[2025] == 11
            and min(fat_n.values()) == 9 and max(fat_n.values()) == 12 and len(fat_n) == 33)
chk("O2", "D-P1-2 死亡σ正值辖区非平衡样本：CSV复算各年n=9—12（1993—1995年10/11/10，2023—2025年9/12/11），1.2/2.5/表5/表注标注并写检验功效有限",
    [fat_n[1993], fat_n[1994], fat_n[1995], fat_n[2023], fat_n[2024], fat_n[2025]],
    fat_n_ok
    and has("死亡序列同样只对当年正值辖区取对数，各年 n 为 9 至 12（1993—1995 年为 10、11、10，2023—2025 年为 9、12、11），报告 1993—1995 年与 2023—2025 年均值及年度趋势")
    and has("该序列同样只对当年正值辖区取对数，各年 n 为 9 至 12（1993—1995 年为 10、11、10，2023—2025 年为 9、12、11），每年纳入辖区数少，检验功效有限")
    and has("σ（ln 受理死亡，正值辖区）1993—1995 年均值")
    and has("正值辖区（n=9—12，1993—1995 年 10/11/10）")
    and has("33 年（n=9—12，2023—2025 年 9/12/11）")
    and has("受理死亡 σ 同样只对当年正值辖区取对数，为各年 n=9—12 的非平衡样本（1993—1995 年 10、11、10，2023—2025 年 9、12、11），每年纳入辖区数少，趋势检验功效有限"))

chk("O3", "D-P1-3 残差+8归属改为PE与YT的不可比部分，不能单独归因于PE，数值8不变",
    "residual attribution",
    has("PE 与 YT 因 1993 年死亡为 X 不参与比较，残差 +8 例来自 PE 与 YT 的不可比部分（PE 2025 年为 9 例，1993 年 PE 与 YT 及 2025 年 YT 为 X），不能单独归因于 PE")
    and "对应残差 +8 例" not in text
    and nat_ch - sum10 == 8)

chk("O4", "Q-P1-1 英文计数比术语统一为 accepted fatality-to-lost-time-claim count ratio，保留per 10,000与非同一批说明",
    "terminology",
    en_line.count("accepted fatality-to-lost-time-claim count ratio") == 2
    and "fatality-to-claim count ratio" not in text
    and "same-year count ratio" not in text
    and "per 10,000" in en_line
    and "numerator and denominator not the same claims" in en_line)

chk("O5", "K-P1-1 3.2补中国工伤保险省级统筹、统计年鉴修订口径与跨省口径差异方法参照句，不外推不比较",
    "China reference",
    has("中国工伤保险以省级统筹为主，统计年鉴的指标口径与历史数据修订会影响跨省、跨年的可比性，跨省口径差异与职业病受理监测同样需要先核对来源与修订记录再作比较")
    and has("本文的数值不外推到中国，也不作中加水平的直接比较"))

fig1_cap = lines[292]
capfile_v5 = io.open(FIG / "figure_captions.md", encoding="utf-8").read()
chk("O6", "D-P2-2 Figure 1图注同步为死亡—失时索赔计数比并补分子分母非同一批说明，旧短语无残留且与figure_captions逐字一致",
    "Figure 1 caption",
    "每万例受理失时索赔对应" not in fig1_cap
    and "死亡—失时索赔计数比" in fig1_cap
    and "计数比分子与分母不是同一批索赔" in fig1_cap
    and "accepted fatality-to-lost-time-claim count ratio" in fig1_cap
    and "numerator and denominator not the same claims" in fig1_cap
    and "每万例受理失时索赔对应" not in capfile_v5
    and fig1_cap.strip() in [l.strip() for l in capfile_v5.splitlines() if l.strip().startswith("**Figure")])

chk("O7", "K-P2-1 表3列名展开为2025死亡—失时索赔计数比并补表注说明，旧列名无残留",
    "Table 3 header",
    has("| 2025 死亡—失时索赔计数比 |")
    and "| 2025 每万例死亡 |" not in text
    and has("最后一列为 2025 年死亡—失时索赔计数比，分子与分母不是同一批索赔"))

v4_lines_o = io.open(D3 / "Manuscript_zh_v4_中国安全科学学报.md", encoding="utf-8").read().splitlines()
chk("O8", "K-P2-2 中文摘要压至399字符（211汉字）<=400，英文294词；v4原稿仍405字符216汉字/299词",
    "abstract length",
    len(lines[22]) == 399 and len(lines[22]) <= 400
    and sum(1 for c in lines[22] if "\u4e00" <= c <= "\u9fff") == 211
    and len(en_line.split()) == 294
    and len(v4_lines_o[22]) == 405
    and sum(1 for c in v4_lines_o[22] if "\u4e00" <= c <= "\u9fff") == 216
    and len(v4_lines_o[28].split()) == 299)

chk("O9", "v5构建：297行仅改14行（L1/23/29/61/63/116/122/137/159/171/172/179/220/293），v4 SHA 24912a1f未改，v5 SHA 7d6faa6e",
    "v5 build",
    len(lines) == 297 and len(v4_lines_o) == 297
    and hashlib.sha256((D3 / "Manuscript_zh_v4_中国安全科学学报.md").read_bytes()).hexdigest() == "24912a1ff642f7593b957a84e2eacda9e982e17287e71456baafc7c6e01ef9e8"
    and hashlib.sha256(MS.read_bytes()).hexdigest() == "7d6faa6e609b2368cbe069b87c280004b7189a4988e9da738fd1fc153b11fa2a"
    and sum(1 for a, b in zip(v4_lines_o, lines) if a != b) == 14)

# ============================================================ summary
n_pass = sum(1 for c in checks if c["status"] == "PASS")
n_fail = sum(1 for c in checks if c["status"] == "FAIL")
out = {
    "manuscript": str(MS),
    "manuscript_sha256": ms_sha,
    "results_stage2_sha256": res_sha,
    "generated": "2026-12-26",
    "total": len(checks),
    "pass": n_pass,
    "fail": n_fail,
    "observations": obs,
    "checks": checks,
}
(Path(SRC) / "check_numbers_v05.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for c in checks:
    flag = "PASS" if c["status"] == "PASS" else "FAIL"
    print(f"[{flag}] {c['id']}: {c['claim']} | expected={c['expected']}")
print(f"\nTOTAL {len(checks)} PASS {n_pass} FAIL {n_fail}")
print("OBS", json.dumps(obs, ensure_ascii=False))
sys.exit(0 if n_fail == 0 else 1)
