# -*- coding: utf-8 -*-
"""round-015 候选 3（加拿大 AWCBC NWISP 失时索赔与受理死亡 44 年趋势）
阶段 3 中文投稿稿（《中国安全科学学报》）Figure 1-3 绘制脚本。

数据来源：论文流水线/阶段2-AWCBC索赔死亡趋势/results_stage2.json 与
          national_series_1982_2025.csv（只读，不重算）
输出目录：论文流水线/阶段3-AWCBC索赔死亡趋势/figures/
  Figure1.png / Figure1.tif / Figure1_source.csv
  Figure2.png / Figure2.tif / Figure2_source.csv
  Figure3.png / Figure3.tif / Figure3_source.csv
  figure_sources.json / figure_captions.md / verify_figures.json
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = BASE / "阶段2-AWCBC索赔死亡趋势"
S3 = BASE / "阶段3-AWCBC索赔死亡趋势"
OUT = S3 / "figures"
OUT.mkdir(exist_ok=True)
RES = S2 / "results_stage2.json"
NAT = S2 / "national_series_1982_2025.csv"
MS = S3 / "Manuscript_zh_v1_中国安全科学学报.md"

with open(RES, encoding="utf-8") as fh:
    R = json.load(fh)

# ---------------------------------------------------------------- 全国年度序列
nat_rows = []
with open(NAT, encoding="utf-8-sig", newline="") as fh:
    for row in csv.DictReader(fh):
        def num(x):
            return None if x in ("", None) else float(x)
        nat_rows.append({
            "year": int(row["year"]),
            "ltc": int(float(row["ltc_total"])),
            "ltc_ksm": int(float(row["ltc_ksm_adj_total"])),
            "fat": None if row["fatalities_total"] == "" else int(float(row["fatalities_total"])),
            "fat_ksm": None if row["fatalities_ksm_adj_total"] == "" else int(float(row["fatalities_ksm_adj_total"])),
            "ratio": None if row["fatalities_per_10000_ltc"] == "" else float(row["fatalities_per_10000_ltc"]),
            "ratio_ksm": None if row["fatalities_per_10000_ltc_ksm"] == "" else float(row["fatalities_per_10000_ltc_ksm"]),
        })
assert len(nat_rows) == 44 and nat_rows[0]["year"] == 1982 and nat_rows[-1]["year"] == 2025
ltc_by_year = {r["year"]: r["ltc"] for r in nat_rows}
fat_by_year = {r["year"]: r["fat"] for r in nat_rows if r["fat"] is not None}
ratio_by_year = {r["year"]: r["ratio"] for r in nat_rows if r["ratio"] is not None}
assert min(ltc_by_year) == 1982 and max(ltc_by_year) == 2025
assert min(fat_by_year) == 1993 and max(fat_by_year) == 2025 and len(fat_by_year) == 33
assert len(ratio_by_year) == 33

N = R["national"]
ltc = N["ltc_1982_2025"]
ltc93 = N["ltc_1993_2025"]
fat = N["fat_1993_2025"]
ratio = N["ratio_per_10000_ltc"]
assert (ltc["first_year"], ltc["first"], ltc["last_year"], ltc["last"]) == (1982, 479558, 2025, 273076)
assert ltc["change_pct"] == -43.06 and ltc["annual_pct"] == -2.05 and ltc["r2"] == 0.76
assert (ltc["peak_year"], ltc["peak"], ltc["trough_year"], ltc["trough"]) == (1989, 620979, 2015, 232629)
assert (ltc93["first_year"], ltc93["first"], ltc93["last_year"], ltc93["last"]) == (1993, 424848, 2025, 273076)
assert ltc93["change_pct"] == -35.72 and ltc93["annual_pct"] == -1.5 and ltc93["r2"] == 0.5528
assert (fat["first_year"], fat["first"], fat["last_year"], fat["last"]) == (1993, 758, 2025, 970)
assert fat["change_pct"] == 27.97 and fat["annual_pct"] == 0.81 and fat["r2"] == 0.4572
assert (fat["peak_year"], fat["peak"], fat["trough_year"], fat["trough"]) == (2005, 1098, 1996, 703)
assert ratio["1993"] == 17.842 and ratio["2025"] == 35.521
assert ratio["peak"] == {"year": 2010, "value": 40.569}
assert ratio["2024_published"] == 30.521 and ratio["2024_ksm_corrected"] == 38.997
assert ltc_by_year[1982] == 479558 and ltc_by_year[2025] == 273076
assert ltc_by_year[1989] == 620979 and ltc_by_year[2015] == 232629
assert fat_by_year[1993] == 758 and fat_by_year[2025] == 970
assert fat_by_year[2005] == 1098 and fat_by_year[1996] == 703
assert ratio_by_year[1993] == 17.842 and ratio_by_year[2025] == 35.521 and ratio_by_year[2010] == 40.569
assert ratio_by_year[2024] == 30.521
# 2024 年 KSM 校正
r2024 = [r for r in nat_rows if r["year"] == 2024][0]
assert r2024["ltc"] == 342714 and r2024["ltc_ksm"] == 267199
assert r2024["fat"] == 1046 and r2024["fat_ksm"] == 1042
assert r2024["ratio"] == 30.521 and r2024["ratio_ksm"] == 38.997
# 对数线性拟合斜率与 JSON 断言一致
yrs = np.array([r["year"] for r in nat_rows], dtype=float)
slope_ltc = np.polyfit(yrs, np.log([r["ltc"] for r in nat_rows]), 1)[0]
assert abs(slope_ltc - ltc["log_slope_per_year"]) < 5e-5, (slope_ltc, ltc["log_slope_per_year"])
f_yrs = np.array(sorted(fat_by_year), dtype=float)
slope_fat = np.polyfit(f_yrs, np.log([fat_by_year[y] for y in sorted(fat_by_year)]), 1)[0]
assert abs(slope_fat - fat["log_slope_per_year"]) < 5e-5, (slope_fat, fat["log_slope_per_year"])

# ---------------------------------------------------------------- 辖区
J = R["jurisdiction"]
CN_JUR = {
    "NL": "纽芬兰与拉布拉多", "PE": "爱德华王子岛", "NS": "新斯科舍",
    "NB": "新不伦瑞克", "QC": "魁北克", "ON": "安大略", "MB": "马尼托巴",
    "SK": "萨斯喀彻温", "AB": "艾伯塔", "BC": "不列颠哥伦比亚",
    "NT/NU": "西北地区与努纳武特", "YT": "育空",
}
JUR_ORDER = ["NL", "PE", "NS", "NB", "QC", "ON", "MB", "SK", "AB", "BC", "NT/NU", "YT"]
assert list(J.keys()) == JUR_ORDER
JC = R["jurisdiction_counts"]
assert JC["n_ltc_change_defined"] == 11 and JC["n_ltc_declined"] == 11
assert JC["n_fat_change_defined"] == 10 and JC["n_fat_up"] == 5 and len(JC["fat_down_codes"]) == 5
assert JC["fat_up_codes"] == ["NL", "QC", "ON", "AB", "BC"]
assert JC["fat_down_codes"] == ["NS", "NB", "MB", "SK", "NT/NU"]
assert JC["fat_per_10000_ltc_2025_min"] == {"jurisdiction": "MB", "value": 10.72}
assert JC["fat_per_10000_ltc_2025_max"] == {"jurisdiction": "PE", "value": 76.27}
ltc_chg = {j: J[j]["ltc_change_pct_1982_2025"] for j in JUR_ORDER}
fat_chg = {j: J[j]["fat_change_pct_1993_2025"] for j in JUR_ORDER}
assert ltc_chg["YT"] is None and all(ltc_chg[j] is not None and ltc_chg[j] < 0 for j in JUR_ORDER if j != "YT")
assert ltc_chg["BC"] == -16.75 and ltc_chg["NL"] == -62.53
assert fat_chg["PE"] is None and fat_chg["YT"] is None
assert fat_chg["QC"] == 91.79 and fat_chg["AB"] == 87.01 and fat_chg["NL"] == 54.55
assert fat_chg["BC"] == 11.29 and fat_chg["ON"] == 8.56
assert fat_chg["MB"] == -40.0 and fat_chg["NS"] == -32.5 and fat_chg["NT/NU"] == -20.0
assert fat_chg["SK"] == -18.18 and fat_chg["NB"] == -7.14
# 失时索赔与死亡首末数值
assert J["NL"]["ltc_1982"] == 7766 and J["NL"]["ltc_2025"] == 2910
assert J["QC"]["ltc_1982"] == 159288 and J["QC"]["ltc_2025"] == 75133
assert J["ON"]["ltc_1982"] == 141917 and J["ON"]["ltc_2025"] == 76912
assert J["YT"]["ltc_1982"] == 0 and J["YT"]["ltc_2025"] == 373
assert J["PE"]["fat_1993"] is None and J["PE"]["fat_2025"] == 9
assert J["YT"]["fat_1993"] is None and J["YT"]["fat_2025"] is None
assert J["QC"]["fat_1993"] == 134 and J["QC"]["fat_2025"] == 257
assert J["AB"]["fat_1993"] == 77 and J["AB"]["fat_2025"] == 144

# ---------------------------------------------------------------- 2025 结构
ST = R["structure_2025"]
LABEL_CN = {
    "age": {
        "15-19 years": "15—19 岁", "20-24 years": "20—24 岁", "25-29 years": "25—29 岁",
        "30-34 years": "30—34 岁", "35-39 years": "35—39 岁", "40-44 years": "40—44 岁",
        "45-49 years": "45—49 岁", "50-54 years": "50—54 岁", "55-59 years": "55—59 岁",
        "60-64 years": "60—64 岁", "65 years and over": "65 岁及以上", "Unknown": "未知",
    },
    "event": {
        "0 - Contact with objects and equipment": "物体与设备接触",
        "1 - Falls": "跌倒",
        "2 - Bodily reaction and exertion": "身体反应与用力",
        "3 - Exposure to harmful substances or environments": "有害物质接触",
        "4 - Transportation accidents": "运输事故",
        "5 - Fires and explosions": "火灾与爆炸",
        "6 - Injured by human, animal/insects(nonvenomous) including assaults, violent acts, attacks, harassment": "人/动物致伤与暴力",
        "9 - Other events or exposures": "其他事件",
        "NC - Not coded": "未编码",
    },
    "industry": {
        "11 - Agriculture, Forestry, Fishing and Hunting": "农林渔业",
        "21 - Mining, quarrying, and oil and gas extraction": "采矿与油气",
        "22 - Utilities": "公用事业",
        "23 - Construction": "建筑业",
        "31-33 - Manufacturing": "制造业",
        "41 - Wholesale Trade": "批发业",
        "44-45 - Retail Trade": "零售业",
        "48-49 - Transportation and Warehousing": "运输仓储",
        "51 - Information and Cultural Industries": "信息与文化",
        "52 - Finance and Insurance": "金融与保险",
        "53 - Real Estate and Rental and Leasing": "房地产与租赁",
        "54 - Professional, Scientific and Technical Services": "专业与科技服务",
        "55 - Management of Companies and Enterprises": "企业管理",
        "56 - Administrative and Support, Waste Management and Remediation Services": "行政与支持服务",
        "61 - Educational Services": "教育服务",
        "62 - Health Care and Social Assistance": "医疗与社会救助",
        "71 - Arts, Entertainment and Recreation": "艺术与娱乐",
        "72 - Accommodation and Food Services": "住宿与餐饮",
        "81 - Other Services (except Public Administration)": "其他服务",
        "91 - Public Administration": "公共管理",
        "NC - Not coded": "未编码",
    },
    "occupation": {
        "NS - Occupations not stated": "职业未说明",
        "0 - Management occupations": "管理类",
        "1 - Business, finance and administration occupations": "商业金融与行政",
        "2 - Natural and applied sciences and related occupations": "自然与应用科学",
        "3 - Health occupations": "卫生职业",
        "4 - Occupations in education, law and social, community and government services": "教育法律与社会服务",
        "5 - Occupations in art, culture, recreation and sport": "文化艺术与体育",
        "6 - Sales and service occupations": "销售与服务",
        "7 - Trades, transport and equipment operators and related occupations": "技工与运输设备操作",
        "8 - Natural resources, agriculture and related production occupations": "自然资源与农业",
        "9 - Occupations in manufacturing and utilities": "制造与公用事业",
        "NC - Not coded": "未编码",
    },
}
DIM_ORDER = ["age", "event", "industry", "occupation"]
DIM_CN = {"age": "年龄", "event": "事件", "industry": "行业", "occupation": "职业"}
for d in DIM_ORDER:
    cats = ST[d]["categories"]
    assert ST[d]["n_categories"] == len(cats)
    assert all(c["label"] in LABEL_CN[d] for c in cats), [c["label"] for c in cats if c["label"] not in LABEL_CN[d]]
    assert len(LABEL_CN[d]) == len(cats)
    assert ST[d]["total_ltc"] == 273076 and ST[d]["total_fatalities"] == 970
assert {d: ST[d]["n_categories"] for d in DIM_ORDER} == {"age": 12, "event": 9, "industry": 21, "occupation": 12}
# 关键值
def _cat(d, label):
    for c in ST[d]["categories"]:
        if c["label"] == label:
            return c
    raise KeyError(label)

a65 = _cat("age", "65 years and over")
assert (a65["ltc"], a65["fat"], a65["share_ltc_pct"], a65["share_fat_pct"]) == (11863, 560, 4.344, 57.732)
a2529 = _cat("age", "25-29 years")
assert (a2529["ltc"], a2529["fat"], a2529["share_ltc_pct"], a2529["share_fat_pct"]) == (32536, 23, 11.915, 2.371)
assert ST["age"]["spearman_ltc_vs_fat_all"] == -0.218 and ST["age"]["top5_overlap_n"] == 1
assert ST["age"]["fatal_top_category_ltc_rank"] == 10 and ST["age"]["ltc_top_category_fat_rank"] == 9
expo = _cat("event", "3 - Exposure to harmful substances or environments")
assert (expo["ltc"], expo["fat"], expo["share_ltc_pct"], expo["share_fat_pct"]) == (23654, 620, 8.662, 63.918)
body = _cat("event", "2 - Bodily reaction and exertion")
assert (body["ltc"], body["fat"], body["share_ltc_pct"], body["share_fat_pct"]) == (101179, 29, 37.052, 2.99)
assert ST["event"]["spearman_ltc_vs_fat_all"] == 0.583 and ST["event"]["top5_overlap_n"] == 4
agri = _cat("industry", "11 - Agriculture, Forestry, Fishing and Hunting")
assert (agri["ltc"], agri["fat"], agri["share_ltc_pct"], agri["share_fat_pct"]) == (6205, 183, 2.272, 18.866)
ncind = _cat("industry", "NC - Not coded")
assert (ncind["ltc"], ncind["fat"], ncind["share_ltc_pct"], ncind["share_fat_pct"]) == (22115, 198, 8.098, 20.412)
hc = _cat("industry", "62 - Health Care and Social Assistance")
assert (hc["ltc"], hc["fat"], hc["share_ltc_pct"], hc["share_fat_pct"]) == (64281, 15, 23.54, 1.546)
assert ST["industry"]["spearman_ltc_vs_fat_all"] == 0.528 and ST["industry"]["top5_overlap_n"] == 3
assert ST["industry"]["unclassified_fatalities"] == 198 and ST["industry"]["unclassified_fatalities_share_pct"] == 20.41
trades = _cat("occupation", "7 - Trades, transport and equipment operators and related occupations")
assert (trades["ltc"], trades["fat"], trades["share_ltc_pct"], trades["share_fat_pct"]) == (85488, 469, 31.306, 48.351)
natres = _cat("occupation", "8 - Natural resources, agriculture and related production occupations")
assert (natres["ltc"], natres["fat"], natres["share_ltc_pct"], natres["share_fat_pct"]) == (6217, 85, 2.277, 8.763)
assert ST["occupation"]["spearman_ltc_vs_fat_all"] == 0.273 and ST["occupation"]["top5_overlap_n"] == 3
# 各维度失时索赔份额合计约 100%
for d in DIM_ORDER:
    s = sum(c["share_ltc_pct"] for c in ST[d]["categories"])
    assert abs(s - 100.0) < 0.05, (d, s)

# ---------------------------------------------------------------- 样式
BLUE = "#2166ac"
ORANGE = "#d95f02"
GREY = "#666666"

plt.rcParams.update({
    "font.family": "SimSun",
    "axes.unicode_minus": False,
    "font.size": 7.2,
    "axes.titlesize": 7.6,
    "axes.labelsize": 7.2,
    "xtick.labelsize": 6.8,
    "ytick.labelsize": 6.8,
    "legend.fontsize": 6.4,
    "figure.dpi": 150,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "mathtext.default": "regular",
})


def save(fig, stem):
    p_png = OUT / (stem + ".png")
    p_tif = OUT / (stem + ".tif")
    fig.savefig(p_png, dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.02)
    fig.savefig(p_tif, dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.02,
                pil_kwargs={"compression": "tiff_lzw"})
    plt.close(fig)
    return p_png, p_tif


def write_csv(name, header, rows):
    p = OUT / name
    with open(p, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)
    return p


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fmt_int(v):
    return f"{int(v):,}".replace(",", " ")


# ---------------------------------------------------------------- Figure 1
def figure1():
    fig = plt.figure(figsize=(6.4, 5.8))
    gs = fig.add_gridspec(2, 1, height_ratios=[1.55, 1.0], hspace=0.40)
    axA = fig.add_subplot(gs[0])
    axA2 = axA.twinx()
    axB = fig.add_subplot(gs[1])

    years_ltc = np.array(sorted(ltc_by_year))
    v_ltc = np.array([ltc_by_year[y] for y in years_ltc], dtype=float)
    years_fat = np.array(sorted(fat_by_year))
    v_fat = np.array([fat_by_year[y] for y in years_fat], dtype=float)

    # Panel a: 双对数纵轴
    axA.plot(years_ltc, v_ltc, color=BLUE, linewidth=0.9, marker="o", markersize=1.9,
             markeredgewidth=0, zorder=3, label="受理失时索赔（左轴）")
    fit_ltc = np.exp(np.polyval(np.polyfit(years_ltc, np.log(v_ltc), 1), years_ltc))
    axA.plot(years_ltc, fit_ltc, color=BLUE, linewidth=0.7, linestyle="--", alpha=0.75, zorder=2)
    axA.set_yscale("log")
    axA.set_ylim(2.0e5, 7.2e5)
    axA.yaxis.set_major_locator(FixedLocator([2e5, 3e5, 4e5, 6e5]))
    axA.yaxis.set_major_formatter(FixedFormatter(
        [r"$2\times10^{5}$", r"$3\times10^{5}$", r"$4\times10^{5}$", r"$6\times10^{5}$"]))
    axA.yaxis.set_minor_locator(NullLocator())
    axA.set_ylabel("受理失时索赔数/例", color=BLUE)
    axA.tick_params(axis="y", colors=BLUE)

    axA2.plot(years_fat, v_fat, color=ORANGE, linewidth=0.9, marker="s", markersize=1.9,
              markeredgewidth=0, zorder=3, label="受理死亡（右轴）")
    fit_fat = np.exp(np.polyval(np.polyfit(years_fat, np.log(v_fat), 1), years_fat))
    axA2.plot(years_fat, fit_fat, color=ORANGE, linewidth=0.7, linestyle="--", alpha=0.75, zorder=2)
    axA2.set_yscale("log")
    axA2.set_ylim(650, 1200)
    axA2.yaxis.set_major_locator(FixedLocator([700, 800, 900, 1000, 1100]))
    axA2.yaxis.set_major_formatter(FixedFormatter(["700", "800", "900", "1000", "1100"]))
    axA2.yaxis.set_minor_locator(NullLocator())
    axA2.set_ylabel("受理死亡数/例", color=ORANGE)
    axA2.tick_params(axis="y", colors=ORANGE)

    axA.set_xlim(1981.2, 2026.0)
    axA.set_xticks([1982, 1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025])
    axA.set_title("(a) 全国受理失时索赔与受理死亡（1982—2025，纵轴对数刻度）", loc="left", pad=26)
    axA.spines[["top"]].set_visible(False)
    axA2.spines[["top"]].set_visible(False)
    axA.grid(axis="y", color="#e6e6e6", linewidth=0.45)
    axA.set_axisbelow(True)

    # 极值标注
    axA.annotate("1989 年峰值 620 979", xy=(1989, 620979), xytext=(1983.2, 650000),
                 fontsize=5.7, color=BLUE,
                 arrowprops=dict(arrowstyle="-", color=BLUE, linewidth=0.5))
    axA2.annotate("2005 年峰值 1 098", xy=(2005, 1098), xytext=(2008.5, 1125),
                  fontsize=5.7, color=ORANGE,
                  arrowprops=dict(arrowstyle="-", color=ORANGE, linewidth=0.5))

    handles = [
        Line2D([0], [0], color=BLUE, linewidth=0.9, marker="o", markersize=2.4, label="受理失时索赔（左轴）"),
        Line2D([0], [0], color=ORANGE, linewidth=0.9, marker="s", markersize=2.4, label="受理死亡（右轴）"),
        Line2D([0], [0], color="#444444", linewidth=0.7, linestyle="--", label="对数线性趋势"),
    ]
    axA.legend(handles=handles, loc="lower left", bbox_to_anchor=(-0.005, 1.005), ncol=3,
               frameon=False, fontsize=6.0, handlelength=1.7, columnspacing=1.1,
               borderaxespad=0.0)
    axA.text(0.008, 0.022,
             "失时索赔 -2.05%/年（R² = 0.760），峰值 620 979（1989），谷值 232 629（2015）\n"
             "受理死亡 +0.81%/年（R² = 0.457），峰值 1 098（2005），谷值 703（1996）；2022 与 2024 年跳升见 2.2 节",
             transform=axA.transAxes, ha="left", va="bottom", fontsize=5.6, color=GREY,
             zorder=6, linespacing=1.25)

    # Panel b: 每万例失时索赔对应死亡
    yrs_b = np.array(sorted(ratio_by_year))
    v_b = np.array([ratio_by_year[y] for y in yrs_b], dtype=float)
    axB.plot(yrs_b, v_b, color=ORANGE, linewidth=1.0, marker="o", markersize=2.1,
             markeredgewidth=0, zorder=3)
    axB.scatter([1993, 2025, 2010], [17.842, 35.521, 40.569], s=18, facecolors="white",
                edgecolors=ORANGE, linewidths=0.8, zorder=4)
    axB.annotate("1993 年 17.842", xy=(1993, 17.842), xytext=(1994.6, 15.0),
                 fontsize=6.0, color="#222222",
                 arrowprops=dict(arrowstyle="-", color="#555555", linewidth=0.5))
    axB.annotate("2010 年峰值 40.569", xy=(2010, 40.569), xytext=(2004.2, 43.0),
                 fontsize=6.0, color="#222222",
                 arrowprops=dict(arrowstyle="-", color="#555555", linewidth=0.5))
    axB.annotate("2025 年 35.521", xy=(2025, 35.521), xytext=(2016.8, 42.6),
                 fontsize=6.0, color="#222222",
                 arrowprops=dict(arrowstyle="-", color="#555555", linewidth=0.5))
    axB.axhline(35.521, color="#999999", linewidth=0.5, linestyle=":", zorder=1)
    axB.set_xlim(1992.2, 2026.0)
    axB.set_xticks([1993, 1995, 2000, 2005, 2010, 2015, 2020, 2025])
    axB.set_ylim(10, 46)
    axB.set_yticks([10, 20, 30, 40])
    axB.set_ylabel("每万例受理失时索赔\n对应的受理死亡数/例")
    axB.set_xlabel("年份")
    axB.set_title("(b) 受理口径致死比（1993—2025）", loc="left", pad=4)
    axB.spines[["top", "right"]].set_visible(False)
    axB.grid(axis="y", color="#e6e6e6", linewidth=0.5)
    axB.set_axisbelow(True)
    axB.text(0.008, 0.03,
             "2024 年发布值 30.521 例，KSM 校正值 38.997 例（见 2.4 节）。",
             transform=axB.transAxes, ha="left", va="bottom", fontsize=5.6, color=GREY, zorder=6)

    fig.subplots_adjust(left=0.13, right=0.905, top=0.895, bottom=0.085)
    p_png, p_tif = save(fig, "Figure1")

    header = ["year", "ltc_published", "ltc_ksm_adjusted", "fatalities_published",
              "fatalities_ksm_adjusted", "fatalities_per_10000_ltc_published",
              "fatalities_per_10000_ltc_ksm"]
    rows = []
    for r in nat_rows:
        rows.append([r["year"], r["ltc"], r["ltc_ksm"],
                     "" if r["fat"] is None else r["fat"],
                     "" if r["fat_ksm"] is None else r["fat_ksm"],
                     "" if r["ratio"] is None else r["ratio"],
                     "" if r["ratio_ksm"] is None else r["ratio_ksm"]])
    csv_p = write_csv("Figure1_source.csv", header, rows)
    return p_png, p_tif, csv_p


# ---------------------------------------------------------------- Figure 2
def figure2():
    fig = plt.figure(figsize=(6.9, 4.25))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.0], wspace=0.66)
    axA = fig.add_subplot(gs[0])
    axB = fig.add_subplot(gs[1])

    y = np.arange(len(JUR_ORDER))
    # Panel a: LTC change 1982-2025
    vals_a = [ltc_chg[j] for j in JUR_ORDER]
    for i, j in enumerate(JUR_ORDER):
        v = vals_a[i]
        if v is None:
            axA.text(-71.5, i, "无定义（1982—1990 年为 0）", ha="left", va="center",
                     fontsize=5.6, color=GREY)
        else:
            axA.barh(i, v, height=0.68, color=BLUE, zorder=2)
            axA.text(v - 0.9, i, f"{v:.2f}", ha="right", va="center",
                     fontsize=5.5, color="#222222")
    axA.axvline(0, color="#333333", linewidth=0.7, zorder=3)
    axA.set_yticks(y)
    axA.set_yticklabels([CN_JUR[j] for j in JUR_ORDER], fontsize=6.2)
    axA.set_ylim(len(JUR_ORDER) - 0.35, -1.75)
    axA.set_xlim(-78, 6)
    axA.set_xticks([-60, -45, -30, -15, 0])
    axA.set_xlabel("1982 至 2025 年变化/%")
    axA.set_title("(a) 受理失时索赔变化（1982—2025）", loc="left", pad=12)
    axA.spines[["top", "right"]].set_visible(False)
    axA.grid(axis="x", color="#e6e6e6", linewidth=0.5)
    axA.set_axisbelow(True)
    axA.text(-71.5, -0.75, "11 个有定义辖区全部下降", ha="left", va="center",
             fontsize=5.8, color=GREY)

    # Panel b: fatality change 1993-2025
    vals_b = [fat_chg[j] for j in JUR_ORDER]
    colors = [ORANGE if (v is not None and v > 0) else BLUE for v in vals_b]
    for i, j in enumerate(JUR_ORDER):
        v = vals_b[i]
        if v is None:
            axB.text(-57.0, i, "X（端点被抑制）", ha="left", va="center",
                     fontsize=5.6, color=GREY)
        else:
            axB.barh(i, v, height=0.68, color=colors[i], zorder=2)
            if v >= 0:
                axB.text(v + 1.6, i, f"+{v:.2f}", ha="left", va="center",
                         fontsize=5.5, color="#222222")
            else:
                axB.text(v - 1.6, i, f"{v:.2f}", ha="right", va="center",
                         fontsize=5.5, color="#222222")
    axB.axvline(0, color="#333333", linewidth=0.7, zorder=3)
    axB.set_yticks(y)
    axB.set_yticklabels([CN_JUR[j] for j in JUR_ORDER], fontsize=6.2)
    axB.set_ylim(len(JUR_ORDER) - 0.35, -1.75)
    axB.set_xlim(-62, 110)
    axB.set_xticks([-45, 0, 45, 90])
    axB.set_xlabel("1993 至 2025 年变化/%")
    axB.set_title("(b) 受理死亡变化（1993—2025）", loc="left", pad=12)
    axB.spines[["top", "right"]].set_visible(False)
    axB.grid(axis="x", color="#e6e6e6", linewidth=0.5)
    axB.set_axisbelow(True)
    axB.text(-62.0, -0.75, "10 个可比辖区 5 升 5 降；X 为端点抑制",
             ha="left", va="center", fontsize=5.8, color=GREY)

    fig.subplots_adjust(left=0.135, right=0.985, top=0.89, bottom=0.115)
    p_png, p_tif = save(fig, "Figure2")

    header = ["jurisdiction", "jurisdiction_cn", "ltc_1982", "ltc_2025",
              "ltc_change_pct_1982_2025", "ltc_annual_pct", "fat_1993", "fat_2025",
              "fat_change_pct_1993_2025", "fat_annual_pct",
              "fat_x_years_1993_2025", "fat_per_10000_ltc_2025"]
    rows = []
    for j in JUR_ORDER:
        v = J[j]
        ls = v.get("ltc_slope_1982_2025") or {}
        fs = v.get("fat_slope_1993_2025") or {}
        rows.append([
            j, CN_JUR[j], v["ltc_1982"], v["ltc_2025"],
            "" if v["ltc_change_pct_1982_2025"] is None else v["ltc_change_pct_1982_2025"],
            "" if ls.get("annual_pct") is None else ls.get("annual_pct"),
            "X" if v["fat_1993"] is None else v["fat_1993"],
            "X" if v["fat_2025"] is None else v["fat_2025"],
            "" if v["fat_change_pct_1993_2025"] is None else v["fat_change_pct_1993_2025"],
            "" if fs.get("annual_pct") is None else fs.get("annual_pct"),
            v["fat_x_years_1993_2025"],
            "" if v["fat_per_10000_ltc_2025"] is None else v["fat_per_10000_ltc_2025"],
        ])
    csv_p = write_csv("Figure2_source.csv", header, rows)
    return p_png, p_tif, csv_p


# ---------------------------------------------------------------- Figure 3
def figure3():
    fig = plt.figure(figsize=(7.0, 7.5))
    gs = fig.add_gridspec(2, 2, hspace=0.30, wspace=0.62)
    axes = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]),
            fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]

    panel_letters = ["(a)", "(b)", "(c)", "(d)"]
    xmin, xmax = 0.0008, 120.0
    for ax, dim, letter in zip(axes, DIM_ORDER, panel_letters):
        cats = ST[dim]["categories"]
        n = len(cats)
        for i, c in enumerate(cats):
            xl = c["share_ltc_pct"]
            xf = c["share_fat_pct"]
            if xf is not None:
                ax.plot([xl, xf], [i, i], color="#bbbbbb", linewidth=0.9, zorder=1)
                ax.scatter([xf], [i], s=13, color=ORANGE, marker="s", zorder=3)
                ax.scatter([xl], [i], s=13, color=BLUE, marker="o", zorder=3)
            else:
                ax.scatter([xl], [i], s=13, color=BLUE, marker="o", zorder=3)
                ax.text(xl * 1.35, i, "×", ha="left", va="center", fontsize=6.4,
                        color=GREY, zorder=3)
        ax.set_xscale("log")
        ax.set_xlim(xmin, xmax)
        ax.xaxis.set_major_locator(FixedLocator([0.01, 0.1, 1, 10, 100]))
        ax.xaxis.set_major_formatter(FixedFormatter(["0.01", "0.1", "1", "10", "100"]))
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_ylim(n - 0.4, -0.75)
        ax.set_yticks(np.arange(n))
        ax.set_yticklabels([LABEL_CN[dim][c["label"]] for c in cats], fontsize=5.8)
        for lbl in ax.get_yticklabels():
            if lbl.get_text() in ("未编码", "未知", "职业未说明"):
                lbl.set_color(GREY)
        rho = ST[dim]["spearman_ltc_vs_fat_all"]
        ov = ST[dim]["top5_overlap_n"]
        ax.set_title(f"{letter} {DIM_CN[dim]}（ρ = {rho:.3f}，前五重合 {ov} 个）",
                     loc="left", pad=4, fontsize=7.2)
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="x", color="#ececec", linewidth=0.45)
        ax.set_axisbelow(True)
        if dim in ("industry", "occupation"):
            ax.set_xlabel("类目份额/%（对数刻度）")

    handles = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor=BLUE,
               markersize=4.2, label="受理失时索赔份额"),
        Line2D([0], [0], marker="s", color="none", markerfacecolor=ORANGE,
               markersize=4.0, label="受理死亡份额"),
    ]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 1.002),
               ncol=2, frameon=False, fontsize=6.6)

    fig.subplots_adjust(left=0.095, right=0.985, top=0.945, bottom=0.075)
    fig.text(0.5, 0.008,
             "注：横轴为对数刻度；× 表示该类死亡数被抑制或未列于死亡页签；灰字为未编码、未说明或未知类。"
             "2025 年失时索赔合计 273 076 例，受理死亡合计 970 例。",
             ha="center", va="bottom", fontsize=5.8, color=GREY)
    p_png, p_tif = save(fig, "Figure3")

    header = ["dimension", "category", "category_cn", "lost_time_claims", "fatalities",
              "share_ltc_pct", "share_fat_pct", "fat_suppressed", "ltc_suppressed",
              "fat_present_in_sheet", "unclassified"]
    rows = []
    for dim in DIM_ORDER:
        for c in ST[dim]["categories"]:
            rows.append([dim, c["label"], LABEL_CN[dim][c["label"]], c["ltc"],
                         "" if c["fat"] is None else c["fat"], c["share_ltc_pct"],
                         "" if c["share_fat_pct"] is None else c["share_fat_pct"],
                         int(c["fat_suppressed"]), int(c["ltc_suppressed"]),
                         int(c["fat_present_in_sheet"]), int(c["unclassified"])])
    csv_p = write_csv("Figure3_source.csv", header, rows)
    return p_png, p_tif, csv_p


if __name__ == "__main__":
    r1 = figure1()
    r2 = figure2()
    r3 = figure3()

    # ------------------------------------------------------------ 图注：与稿件逐字一致
    ms_text = MS.read_text(encoding="utf-8")
    ms_lines = ms_text.splitlines()
    idx = ms_lines.index("## 图注")
    cap_lines = [ln.strip() for ln in ms_lines[idx + 1:] if ln.strip().startswith("**Figure")]
    assert len(cap_lines) == 3, cap_lines
    caps = ("# 图注（与 Manuscript_zh_v1_中国安全科学学报.md 逐字一致）\n\n"
            + "\n\n".join(cap_lines) + "\n")
    (OUT / "figure_captions.md").write_text(caps, encoding="utf-8")
    for cap in cap_lines:
        assert cap in ms_text

    from PIL import Image
    checks = []
    meta = {"generated_from": str(RES), "results_sha256": sha256(RES),
            "national_series_sha256": sha256(NAT), "figures": {}}
    for stem, csv_path in (("Figure1", r1[2]), ("Figure2", r2[2]), ("Figure3", r3[2])):
        png = OUT / (stem + ".png")
        tif = OUT / (stem + ".tif")
        assert png.exists() and tif.exists() and csv_path.exists()
        im_png = Image.open(png)
        im_tif = Image.open(tif)
        dpi_tif = im_tif.info.get("dpi")
        dpi_png = im_png.info.get("dpi")
        dpi_tif_f = [float(x) for x in dpi_tif] if dpi_tif else None
        dpi_png_f = [float(x) for x in dpi_png] if dpi_png else None
        checks.append({"file": png.name, "size": list(im_png.size), "dpi": dpi_png_f})
        checks.append({"file": tif.name, "size": list(im_tif.size), "dpi": dpi_tif_f,
                       "compression": im_tif.info.get("compression")})
        if dpi_tif_f:
            assert abs(dpi_tif_f[0] - 600) < 1 and abs(dpi_tif_f[1] - 600) < 1, (stem, dpi_tif_f)
        meta["figures"][stem] = {
            "png": {"name": png.name, "bytes": png.stat().st_size, "sha256": sha256(png),
                    "size_px": list(im_png.size), "dpi": dpi_png_f},
            "tif": {"name": tif.name, "bytes": tif.stat().st_size, "sha256": sha256(tif),
                    "size_px": list(im_tif.size), "dpi": dpi_tif_f,
                    "compression": im_tif.info.get("compression")},
            "source_csv": {"name": csv_path.name, "bytes": csv_path.stat().st_size,
                           "sha256": sha256(csv_path)},
        }

    meta["key_values"] = {
        "national": {
            "ltc_1982": ltc["first"], "ltc_2025": ltc["last"],
            "ltc_change_pct": ltc["change_pct"], "ltc_annual_pct": ltc["annual_pct"],
            "ltc_r2": ltc["r2"], "ltc_peak": [ltc["peak_year"], ltc["peak"]],
            "ltc_trough": [ltc["trough_year"], ltc["trough"]],
            "fat_1993": fat["first"], "fat_2025": fat["last"],
            "fat_change_pct": fat["change_pct"], "fat_annual_pct": fat["annual_pct"],
            "fat_r2": fat["r2"], "fat_peak": [fat["peak_year"], fat["peak"]],
            "fat_trough": [fat["trough_year"], fat["trough"]],
            "ratio_1993": ratio["1993"], "ratio_2025": ratio["2025"],
            "ratio_peak": ratio["peak"],
            "ratio_2024_published": ratio["2024_published"],
            "ratio_2024_ksm": ratio["2024_ksm_corrected"],
        },
        "jurisdiction_counts": JC,
        "structure_2025": {
            "total_ltc": 273076, "total_fatalities": 970,
            "spearman": {d: ST[d]["spearman_ltc_vs_fat_all"] for d in DIM_ORDER},
            "top5_overlap": {d: ST[d]["top5_overlap_n"] for d in DIM_ORDER},
            "top_fatality_category": {
                "age": ["65 years and over", 560, 57.732, 11863, 4.344],
                "event": ["3 - Exposure to harmful substances or environments", 620, 63.918, 23654, 8.662],
                "industry": ["NC - Not coded", 198, 20.412, 22115, 8.098],
                "occupation": ["7 - Trades, transport and equipment operators and related occupations", 469, 48.351, 85488, 31.306],
            },
        },
    }
    (OUT / "figure_sources.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    verify = {"checks": checks, "n_figures": 3, "assertions_passed": True}
    (OUT / "verify_figures.json").write_text(json.dumps(verify, ensure_ascii=False, indent=2), encoding="utf-8")
    print("OK: figures written to", OUT)
    for c in checks:
        print(c)
