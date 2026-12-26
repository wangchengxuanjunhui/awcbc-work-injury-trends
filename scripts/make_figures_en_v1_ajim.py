# -*- coding: utf-8 -*-
"""round-015 候选 3（AWCBC 12 辖区受理失时索赔与受理死亡 1982–2025）
改投 American Journal of Industrial Medicine（AJIM）英文黑白图 1–3 绘制脚本。

输入（只读）：
  论文流水线/阶段3-AWCBC索赔死亡趋势/figures/Figure1_source.csv
  论文流水线/阶段3-AWCBC索赔死亡趋势/figures/Figure2_source.csv
  论文流水线/阶段3-AWCBC索赔死亡趋势/figures/Figure3_source.csv
  论文流水线/阶段2-AWCBC索赔死亡趋势/results_stage2.json（断言核对）
  论文流水线/阶段3-AWCBC索赔死亡趋势/Manuscript_en_v2_AJIM.md（图注逐字提取）
输出目录：论文流水线/阶段3-AWCBC索赔死亡趋势/figures_en_AJIM/
  Figure1_AJIM.png / Figure1_AJIM.tif
  Figure2_AJIM.png / Figure2_AJIM.tif
  Figure3_AJIM.png / Figure3_AJIM.tif
  figure_captions_en_AJIM.md
  figure_sources_en_v1_AJIM.json
  verify_figures_en_v1_AJIM.json
预览（仅目检用，110 dpi）：_src/round015_awcbc/alt_journal/figures_en_preview/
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
SRC = S3 / "figures"
OUT = S3 / "figures_en_AJIM"
OUT.mkdir(exist_ok=True)
PREV = Path(__file__).resolve().parent / "figures_en_preview"
PREV.mkdir(exist_ok=True)
RES = S2 / "results_stage2.json"
MS = S3 / "Manuscript_en_v2_AJIM.md"


def read_csv_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ================================================================ 源数据与断言
F1 = read_csv_rows(SRC / "Figure1_source.csv")
F2 = read_csv_rows(SRC / "Figure2_source.csv")
F3 = read_csv_rows(SRC / "Figure3_source.csv")
with open(RES, encoding="utf-8") as fh:
    R = json.load(fh)

assert len(F1) == 44 and int(F1[0]["year"]) == 1982 and int(F1[-1]["year"]) == 2025
ltc_by_year = {int(r["year"]): int(float(r["ltc_published"])) for r in F1}
fat_by_year = {int(r["year"]): int(float(r["fatalities_published"]))
               for r in F1 if r["fatalities_published"] != ""}
ratio_by_year = {int(r["year"]): float(r["fatalities_per_10000_ltc_published"])
                 for r in F1 if r["fatalities_per_10000_ltc_published"] != ""}
assert len(fat_by_year) == 33 and len(ratio_by_year) == 33
assert min(ltc_by_year) == 1982 and max(ltc_by_year) == 2025
assert min(fat_by_year) == 1993 and max(fat_by_year) == 2025

# 关键值断言（与 Manuscript_en_v2_AJIM.md 数字一致）
assert ltc_by_year[1982] == 479558 and ltc_by_year[2025] == 273076
assert ltc_by_year[1989] == 620979 and ltc_by_year[2015] == 232629
assert fat_by_year[1993] == 758 and fat_by_year[2025] == 970
assert fat_by_year[2005] == 1098 and fat_by_year[1996] == 703
assert ratio_by_year[1993] == 17.842 and ratio_by_year[2025] == 35.521
assert ratio_by_year[2010] == 40.569 and ratio_by_year[2024] == 30.521
# 对数线性斜率与 results_stage2.json 一致
yrs_ltc = np.array(sorted(ltc_by_year), dtype=float)
v_ltc = np.array([ltc_by_year[y] for y in sorted(ltc_by_year)], dtype=float)
slope_ltc, intercept_ltc = np.polyfit(yrs_ltc, np.log(v_ltc), 1)
yrs_fat = np.array(sorted(fat_by_year), dtype=float)
v_fat = np.array([fat_by_year[y] for y in sorted(fat_by_year)], dtype=float)
slope_fat, intercept_fat = np.polyfit(yrs_fat, np.log(v_fat), 1)
nat = R["national"]
assert abs(slope_ltc - nat["ltc_1982_2025"]["log_slope_per_year"]) < 5e-5
assert abs(slope_fat - nat["fat_1993_2025"]["log_slope_per_year"]) < 5e-5

# 辖区
JUR_ORDER = ["NL", "PE", "NS", "NB", "QC", "ON", "MB", "SK", "AB", "BC", "NT/NU", "YT"]
assert [r["jurisdiction"] for r in F2] == JUR_ORDER
J = {r["jurisdiction"]: r for r in F2}
ltc_chg = {j: (None if J[j]["ltc_change_pct_1982_2025"] == "" else float(J[j]["ltc_change_pct_1982_2025"]))
           for j in JUR_ORDER}
fat_chg = {j: (None if J[j]["fat_change_pct_1993_2025"] == "" else float(J[j]["fat_change_pct_1993_2025"]))
           for j in JUR_ORDER}
assert ltc_chg["YT"] is None and ltc_chg["BC"] == -16.75 and ltc_chg["NL"] == -62.53
assert all(ltc_chg[j] is not None and ltc_chg[j] < 0 for j in JUR_ORDER if j != "YT")
assert fat_chg["PE"] is None and fat_chg["YT"] is None
assert fat_chg["QC"] == 91.79 and fat_chg["AB"] == 87.01 and fat_chg["NL"] == 54.55
assert fat_chg["BC"] == 11.29 and fat_chg["ON"] == 8.56
assert fat_chg["MB"] == -40.0 and fat_chg["NS"] == -32.5 and fat_chg["NT/NU"] == -20.0
assert fat_chg["SK"] == -18.18 and fat_chg["NB"] == -7.14
JUR_FULL = [
    ("NL", "Newfoundland and Labrador"), ("PE", "Prince Edward Island"),
    ("NS", "Nova Scotia"), ("NB", "New Brunswick"), ("QC", "Quebec"),
    ("ON", "Ontario"), ("MB", "Manitoba"), ("SK", "Saskatchewan"),
    ("AB", "Alberta"), ("BC", "British Columbia"),
    ("NT/NU", "Northwest Territories and Nunavut"), ("YT", "Yukon"),
]
assert dict(JUR_FULL)["NL"] == "Newfoundland and Labrador"

# 2025 结构（英文短标签，逐类映射，断言一一对应）
EN_LABEL = {
    "age": {
        "15-19 years": "15-19 years", "20-24 years": "20-24 years",
        "25-29 years": "25-29 years", "30-34 years": "30-34 years",
        "35-39 years": "35-39 years", "40-44 years": "40-44 years",
        "45-49 years": "45-49 years", "50-54 years": "50-54 years",
        "55-59 years": "55-59 years", "60-64 years": "60-64 years",
        "65 years and over": "65 years and over", "Unknown": "Unknown",
    },
    "event": {
        "0 - Contact with objects and equipment": "Contact with objects and equipment",
        "1 - Falls": "Falls",
        "2 - Bodily reaction and exertion": "Bodily reaction and exertion",
        "3 - Exposure to harmful substances or environments": "Exposure to harmful substances or environments",
        "4 - Transportation accidents": "Transportation accidents",
        "5 - Fires and explosions": "Fires and explosions",
        "6 - Injured by human, animal/insects(nonvenomous) including assaults, violent acts, attacks, harassment": "Injured by human or animal",
        "9 - Other events or exposures": "Other events or exposures",
        "NC - Not coded": "Not coded",
    },
    "industry": {
        "11 - Agriculture, Forestry, Fishing and Hunting": "Agriculture, forestry, fishing and hunting",
        "21 - Mining, quarrying, and oil and gas extraction": "Mining, quarrying, and oil and gas extraction",
        "22 - Utilities": "Utilities",
        "23 - Construction": "Construction",
        "31-33 - Manufacturing": "Manufacturing",
        "41 - Wholesale Trade": "Wholesale trade",
        "44-45 - Retail Trade": "Retail trade",
        "48-49 - Transportation and Warehousing": "Transportation and warehousing",
        "51 - Information and Cultural Industries": "Information and cultural industries",
        "52 - Finance and Insurance": "Finance and insurance",
        "53 - Real Estate and Rental and Leasing": "Real estate and rental and leasing",
        "54 - Professional, Scientific and Technical Services": "Professional, scientific and technical services",
        "55 - Management of Companies and Enterprises": "Management of companies and enterprises",
        "56 - Administrative and Support, Waste Management and Remediation Services": "Administrative and support services",
        "61 - Educational Services": "Educational services",
        "62 - Health Care and Social Assistance": "Health care and social assistance",
        "71 - Arts, Entertainment and Recreation": "Arts, entertainment and recreation",
        "72 - Accommodation and Food Services": "Accommodation and food services",
        "81 - Other Services (except Public Administration)": "Other services",
        "91 - Public Administration": "Public administration",
        "NC - Not coded": "Not coded",
    },
    "occupation": {
        "NS - Occupations not stated": "Occupations not stated",
        "0 - Management occupations": "Management occupations",
        "1 - Business, finance and administration occupations": "Business, finance and administration",
        "2 - Natural and applied sciences and related occupations": "Natural and applied sciences",
        "3 - Health occupations": "Health occupations",
        "4 - Occupations in education, law and social, community and government services": "Education, law and social, community and government services",
        "5 - Occupations in art, culture, recreation and sport": "Art, culture, recreation and sport",
        "6 - Sales and service occupations": "Sales and service",
        "7 - Trades, transport and equipment operators and related occupations": "Trades, transport and equipment operators",
        "8 - Natural resources, agriculture and related production occupations": "Natural resources, agriculture and related production",
        "9 - Occupations in manufacturing and utilities": "Manufacturing and utilities",
        "NC - Not coded": "Not coded",
    },
}
DIM_ORDER = ["age", "event", "industry", "occupation"]
DIM_EN = {"age": "Age", "event": "Event", "industry": "Industry", "occupation": "Occupation"}
ST = {d: [r for r in F3 if r["dimension"] == d] for d in DIM_ORDER}
assert {d: len(ST[d]) for d in DIM_ORDER} == {"age": 12, "event": 9, "industry": 21, "occupation": 12}
for d in DIM_ORDER:
    assert [r["category"] for r in ST[d]] == list(EN_LABEL[d].keys()), d
# 关键值断言
def _cat(d, label):
    for r in ST[d]:
        if r["category"] == label:
            return r
    raise KeyError(label)

a65 = _cat("age", "65 years and over")
assert (int(a65["lost_time_claims"]), int(a65["fatalities"])) == (11863, 560)
assert abs(float(a65["share_ltc_pct"]) - 4.344) < 1e-9 and abs(float(a65["share_fat_pct"]) - 57.732) < 1e-9
a2529 = _cat("age", "25-29 years")
assert (int(a2529["lost_time_claims"]), int(a2529["fatalities"])) == (32536, 23)
expo = _cat("event", "3 - Exposure to harmful substances or environments")
assert (int(expo["lost_time_claims"]), int(expo["fatalities"])) == (23654, 620)
body = _cat("event", "2 - Bodily reaction and exertion")
assert (int(body["lost_time_claims"]), int(body["fatalities"])) == (101179, 29)
agri = _cat("industry", "11 - Agriculture, Forestry, Fishing and Hunting")
assert (int(agri["lost_time_claims"]), int(agri["fatalities"])) == (6205, 183)
ncind = _cat("industry", "NC - Not coded")
assert (int(ncind["lost_time_claims"]), int(ncind["fatalities"])) == (22115, 198)
hc = _cat("industry", "62 - Health Care and Social Assistance")
assert (int(hc["lost_time_claims"]), int(hc["fatalities"])) == (64281, 15)
trades = _cat("occupation", "7 - Trades, transport and equipment operators and related occupations")
assert (int(trades["lost_time_claims"]), int(trades["fatalities"])) == (85488, 469)
STJ = R["structure_2025"]
RHO = {d: STJ[d]["spearman_ltc_vs_fat_all"] for d in DIM_ORDER}
OV = {d: STJ[d]["top5_overlap_n"] for d in DIM_ORDER}
assert RHO == {"age": -0.218, "event": 0.583, "industry": 0.528, "occupation": 0.273}
assert OV == {"age": 1, "event": 4, "industry": 3, "occupation": 3}
for d in DIM_ORDER:
    s = sum(float(r["share_ltc_pct"]) for r in ST[d])
    assert abs(s - 100.0) < 0.05, (d, s)

# ================================================================ 黑白样式
BLACK = "#111111"
DGREY = "#555555"
MGREY = "#888888"
LGREY = "#bfbfbf"

plt.rcParams.update({
    "font.family": ["Arial", "DejaVu Sans"],
    "axes.unicode_minus": True,
    "font.size": 7.0,
    "axes.titlesize": 7.4,
    "axes.labelsize": 7.0,
    "xtick.labelsize": 6.4,
    "ytick.labelsize": 6.4,
    "legend.fontsize": 6.2,
    "figure.dpi": 150,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "mathtext.default": "regular",
})


def save(fig, stem):
    from PIL import Image
    p_png = OUT / (stem + ".png")
    p_tif = OUT / (stem + ".tif")
    fig.savefig(p_png, dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.03)
    fig.savefig(p_tif, dpi=600, bbox_inches="tight", facecolor="white", pad_inches=0.03)
    # 转成无 alpha 的 RGB TIFF（LZW 压缩，600 dpi），便于投稿系统与黑白印刷
    im = Image.open(p_tif).convert("RGB")
    im.save(p_tif, format="TIFF", dpi=(600, 600), compression="tiff_lzw")
    fig.savefig(PREV / (stem + "_preview.png"), dpi=110, bbox_inches="tight",
                facecolor="white", pad_inches=0.03)
    plt.close(fig)
    return p_png, p_tif


# ================================================================ Figure 1
def figure1():
    fig = plt.figure(figsize=(6.5, 5.9))
    gs = fig.add_gridspec(2, 1, height_ratios=[1.62, 1.0], hspace=0.44)
    axA = fig.add_subplot(gs[0])
    axA2 = axA.twinx()
    axB = fig.add_subplot(gs[1])

    # Panel a: 双对数纵轴
    axA.plot(yrs_ltc, v_ltc, color=BLACK, linewidth=0.9, marker="o", markersize=1.9,
             markeredgewidth=0, zorder=3, label="Accepted lost-time claims (left axis)")
    fit_ltc = np.exp(intercept_ltc + slope_ltc * yrs_ltc)
    axA.plot(yrs_ltc, fit_ltc, color=BLACK, linewidth=0.65, linestyle=":", alpha=0.85, zorder=2)
    axA.set_yscale("log")
    axA.set_ylim(2.0e5, 7.3e5)
    axA.yaxis.set_major_locator(FixedLocator([2e5, 3e5, 4e5, 6e5]))
    axA.yaxis.set_major_formatter(FixedFormatter(
        [r"$2\times10^{5}$", r"$3\times10^{5}$", r"$4\times10^{5}$", r"$6\times10^{5}$"]))
    axA.yaxis.set_minor_locator(NullLocator())
    axA.set_ylabel("Accepted lost-time claims")

    axA2.plot(yrs_fat, v_fat, color=DGREY, linewidth=0.9, linestyle="--", marker="s",
              markersize=1.9, markerfacecolor="white", markeredgewidth=0.5,
              markeredgecolor=DGREY, zorder=3, label="Accepted fatalities (right axis)")
    fit_fat = np.exp(intercept_fat + slope_fat * yrs_fat)
    axA2.plot(yrs_fat, fit_fat, color=DGREY, linewidth=0.65, linestyle=":", alpha=0.85, zorder=2)
    axA2.set_yscale("log")
    axA2.set_ylim(650, 1200)
    axA2.yaxis.set_major_locator(FixedLocator([700, 800, 900, 1000, 1100]))
    axA2.yaxis.set_major_formatter(FixedFormatter(["700", "800", "900", "1000", "1100"]))
    axA2.yaxis.set_minor_locator(NullLocator())
    axA2.set_ylabel("Accepted fatalities")

    axA.set_xlim(1981.2, 2026.0)
    axA.set_xticks([1982, 1985, 1990, 1995, 2000, 2005, 2010, 2015, 2020, 2025])
    axA.set_title("(a) National accepted lost-time claims and accepted fatalities (log scales)",
                  loc="left", pad=24)
    axA.spines[["top"]].set_visible(False)
    axA2.spines[["top"]].set_visible(False)
    axA.grid(axis="y", color="#e8e8e8", linewidth=0.45)
    axA.set_axisbelow(True)

    axA.annotate("1989 peak 620,979", xy=(1989, 620979), xytext=(1982.0, 666000),
                 fontsize=5.8, color=BLACK,
                 arrowprops=dict(arrowstyle="-", color=BLACK, linewidth=0.5))
    axA2.annotate("2005 peak 1,098", xy=(2005, 1098), xytext=(2007.6, 1128),
                  fontsize=5.8, color=DGREY,
                  arrowprops=dict(arrowstyle="-", color=DGREY, linewidth=0.5))

    handles = [
        Line2D([0], [0], color=BLACK, linewidth=0.9, marker="o", markersize=2.4,
               label="Accepted lost-time claims (left axis)"),
        Line2D([0], [0], color=DGREY, linewidth=0.9, linestyle="--", marker="s",
               markersize=2.4, markerfacecolor="white", markeredgewidth=0.5,
               label="Accepted fatalities (right axis)"),
        Line2D([0], [0], color=BLACK, linewidth=0.65, linestyle=":", label="Log-linear trend"),
    ]
    axA.legend(handles=handles, loc="lower left", bbox_to_anchor=(-0.005, 1.002), ncol=3,
               frameon=False, fontsize=5.9, handlelength=1.8, columnspacing=1.0,
               borderaxespad=0.0)
    axA.text(0.008, 0.025,
             "Lost-time claims: \u22122.05%/year (R\u00b2 = 0.760); peak 620,979 (1989), trough 232,629 (2015)\n"
             "Fatalities: +0.81%/year (R\u00b2 = 0.457); peak 1,098 (2005), trough 703 (1996)",
             transform=axA.transAxes, ha="left", va="bottom", fontsize=5.5, color=MGREY,
             zorder=6, linespacing=1.25)

    # Panel b: 每万例失时索赔对应死亡
    yrs_b = np.array(sorted(ratio_by_year))
    v_b = np.array([ratio_by_year[y] for y in yrs_b], dtype=float)
    axB.plot(yrs_b, v_b, color=BLACK, linewidth=1.0, marker="o", markersize=2.1,
             markeredgewidth=0, zorder=3)
    axB.scatter([1993, 2010, 2025], [17.842, 40.569, 35.521], s=19, facecolors="white",
                edgecolors=BLACK, linewidths=0.8, zorder=4)
    axB.annotate("1993: 17.842", xy=(1993, 17.842), xytext=(1994.2, 13.6),
                 fontsize=6.0, color=BLACK,
                 arrowprops=dict(arrowstyle="-", color=DGREY, linewidth=0.5))
    axB.annotate("2010 peak: 40.569", xy=(2010, 40.569), xytext=(2000.6, 43.0),
                 fontsize=6.0, color=BLACK,
                 arrowprops=dict(arrowstyle="-", color=DGREY, linewidth=0.5))
    axB.annotate("2025: 35.521", xy=(2025, 35.521), xytext=(2016.6, 42.6),
                 fontsize=6.0, color=BLACK,
                 arrowprops=dict(arrowstyle="-", color=DGREY, linewidth=0.5))
    axB.axhline(35.521, color=MGREY, linewidth=0.5, linestyle=":", zorder=1)
    axB.set_xlim(1992.2, 2026.0)
    axB.set_xticks([1993, 1995, 2000, 2005, 2010, 2015, 2020, 2025])
    axB.set_ylim(10, 46)
    axB.set_yticks([10, 20, 30, 40])
    axB.set_ylabel("Accepted fatalities per 10,000\naccepted lost-time claims")
    axB.set_xlabel("Year")
    axB.set_title("(b) Fatality-to-lost-time-claim count ratio (1993\u20132025)", loc="left", pad=4)
    axB.spines[["top", "right"]].set_visible(False)
    axB.grid(axis="y", color="#e8e8e8", linewidth=0.5)
    axB.set_axisbelow(True)

    fig.subplots_adjust(left=0.115, right=0.895, top=0.885, bottom=0.08)
    return save(fig, "Figure1_AJIM")


# ================================================================ Figure 2
def figure2():
    fig = plt.figure(figsize=(7.2, 4.3))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.0], wspace=0.30)
    axA = fig.add_subplot(gs[0])
    axB = fig.add_subplot(gs[1])

    y = np.arange(len(JUR_ORDER))
    # Panel a: LTC change 1982-2025
    for i, j in enumerate(JUR_ORDER):
        v = ltc_chg[j]
        if v is None:
            axA.text(-71.5, i, "Not defined (0 in 1982)", ha="left", va="center",
                     fontsize=5.7, color=MGREY)
        else:
            axA.barh(i, v, height=0.68, color=BLACK, zorder=2)
            axA.text(v - 0.9, i, f"{v:.2f}", ha="right", va="center",
                     fontsize=5.6, color=BLACK)
    axA.axvline(0, color=BLACK, linewidth=0.7, zorder=3)
    axA.set_yticks(y)
    axA.set_yticklabels(JUR_ORDER, fontsize=6.2)
    axA.set_ylim(len(JUR_ORDER) - 0.35, -1.75)
    axA.set_xlim(-78, 6)
    axA.set_xticks([-60, -45, -30, -15, 0])
    axA.set_xlabel("Change, 1982 to 2025 (%)")
    axA.set_title("(a) Accepted lost-time claims", loc="left", pad=11)
    axA.spines[["top", "right"]].set_visible(False)
    axA.grid(axis="x", color="#e8e8e8", linewidth=0.5)
    axA.set_axisbelow(True)
    axA.text(-75.5, -0.85, "All 11 jurisdictions with defined change declined",
             ha="left", va="center", fontsize=5.7, color=MGREY)

    # Panel b: fatality change 1993-2025
    for i, j in enumerate(JUR_ORDER):
        v = fat_chg[j]
        if v is None:
            axB.text(-57.0, i, "X (suppressed endpoint)", ha="left", va="center",
                     fontsize=5.7, color=MGREY)
        else:
            if v > 0:
                axB.barh(i, v, height=0.68, color=BLACK, zorder=2)
            else:
                axB.barh(i, v, height=0.68, color="white", edgecolor=BLACK,
                         linewidth=0.6, zorder=2)
            if v >= 0:
                axB.text(v + 1.6, i, f"+{v:.2f}", ha="left", va="center",
                         fontsize=5.6, color=BLACK)
            else:
                axB.text(v - 1.6, i, f"{v:.2f}", ha="right", va="center",
                         fontsize=5.6, color=BLACK)
    axB.axvline(0, color=BLACK, linewidth=0.7, zorder=3)
    axB.set_yticks(y)
    axB.set_yticklabels(JUR_ORDER, fontsize=6.2)
    axB.set_ylim(len(JUR_ORDER) - 0.35, -1.75)
    axB.set_xlim(-62, 110)
    axB.set_xticks([-45, 0, 45, 90])
    axB.set_xlabel("Change, 1993 to 2025 (%)")
    axB.set_title("(b) Accepted fatalities", loc="left", pad=11)
    axB.spines[["top", "right"]].set_visible(False)
    axB.grid(axis="x", color="#e8e8e8", linewidth=0.5)
    axB.set_axisbelow(True)
    axB.text(-60.5, -0.85, "5 of 10 comparable jurisdictions increased; 5 decreased",
             ha="left", va="center", fontsize=5.7, color=MGREY)

    full = "; ".join(f"{c}, {name}" for c, name in JUR_FULL)
    fig.text(0.5, 0.018,
             "Note: Black bars indicate increases; white bars indicate decreases; X indicates a suppressed endpoint. "
             "Jurisdictions: " + full + ".",
             ha="center", va="bottom", fontsize=5.3, color=MGREY, wrap=True)
    fig.subplots_adjust(left=0.07, right=0.985, top=0.90, bottom=0.20)
    return save(fig, "Figure2_AJIM")


# ================================================================ Figure 3
def figure3():
    fig = plt.figure(figsize=(7.2, 8.6))
    gs = fig.add_gridspec(2, 2, hspace=0.26, wspace=0.95)
    axes = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]),
            fig.add_subplot(gs[1, 0]), fig.add_subplot(gs[1, 1])]

    panel_letters = ["(a)", "(b)", "(c)", "(d)"]
    xmin, xmax = 0.0008, 130.0
    for ax, dim, letter in zip(axes, DIM_ORDER, panel_letters):
        cats = ST[dim]
        n = len(cats)
        for i, r in enumerate(cats):
            xl = float(r["share_ltc_pct"])
            xf = None if r["share_fat_pct"] == "" else float(r["share_fat_pct"])
            if xf is not None:
                ax.plot([xl, xf], [i, i], color=LGREY, linewidth=0.9, zorder=1)
                ax.scatter([xf], [i], s=13, color=BLACK, marker="s", zorder=3)
                ax.scatter([xl], [i], s=14, facecolor="white", edgecolor=BLACK,
                           linewidth=0.7, marker="o", zorder=3)
            else:
                ax.scatter([xl], [i], s=14, facecolor="white", edgecolor=BLACK,
                           linewidth=0.7, marker="o", zorder=3)
                ax.text(xl * 1.4, i, "\u00d7", ha="left", va="center", fontsize=6.6,
                        color=MGREY, zorder=3)
        ax.set_xscale("log")
        ax.set_xlim(xmin, xmax)
        ax.xaxis.set_major_locator(FixedLocator([0.01, 0.1, 1, 10, 100]))
        ax.xaxis.set_major_formatter(FixedFormatter(["0.01", "0.1", "1", "10", "100"]))
        ax.xaxis.set_minor_locator(NullLocator())
        ax.set_ylim(n - 0.4, -0.75)
        ax.set_yticks(np.arange(n))
        ax.set_yticklabels([EN_LABEL[dim][r["category"]] for r in cats], fontsize=5.8)
        for lbl, r in zip(ax.get_yticklabels(), cats):
            if r["unclassified"] == "1":
                lbl.set_color(MGREY)
        rho = RHO[dim]
        ov = OV[dim]
        ax.set_title(f"{letter} {DIM_EN[dim]  } (\u03c1 = {rho:.3f}; top-five overlap {ov})",
                     loc="left", pad=4, fontsize=7.0)
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="x", color="#ececec", linewidth=0.45)
        ax.set_axisbelow(True)
        ax.set_xlabel("Category share (%)", fontsize=6.6)

    handles = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor="white",
               markeredgecolor=BLACK, markeredgewidth=0.7, markersize=4.2,
               label="Accepted lost-time claims"),
        Line2D([0], [0], marker="s", color="none", markerfacecolor=BLACK,
               markersize=4.0, label="Accepted fatalities"),
    ]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 1.002),
               ncol=2, frameon=False, fontsize=6.6)

    fig.subplots_adjust(left=0.17, right=0.985, top=0.945, bottom=0.075)
    fig.text(0.5, 0.008,
             "Note: x-axis is logarithmic. \u00d7 indicates a suppressed or unlisted fatality count. "
             "Grey labels indicate unknown, not stated, or not coded categories. "
             "Total accepted lost-time claims in 2025: 273,076; total accepted fatalities: 970.",
             ha="center", va="bottom", fontsize=5.6, color=MGREY)
    return save(fig, "Figure3_AJIM")


if __name__ == "__main__":
    r1 = figure1()
    r2 = figure2()
    r3 = figure3()

    # ---- 图注：与 Manuscript_en_v2_AJIM.md 逐字一致
    ms_text = MS.read_text(encoding="utf-8")
    cap_lines = [ln.strip() for ln in ms_text.splitlines()
                 if ln.strip().startswith("**Figure 1**") or ln.strip().startswith("**Figure 2**")
                 or ln.strip().startswith("**Figure 3**")]
    assert len(cap_lines) == 3, cap_lines
    for cap in cap_lines:
        assert cap in ms_text
    cap_doc = ("# Figure captions (exact match with Manuscript_en_v2_AJIM.md)\n\n"
               + "\n\n".join(cap_lines) + "\n")
    cap_path = OUT / "figure_captions_en_AJIM.md"
    cap_path.write_text(cap_doc, encoding="utf-8")

    # ---- 核验：600 dpi、LZW、纯灰度（无彩色像素，确保黑白印刷）
    from PIL import Image
    checks = []
    for stem, (png_p, tif_p) in (("Figure1_AJIM", r1), ("Figure2_AJIM", r2), ("Figure3_AJIM", r3)):
        assert png_p.exists() and tif_p.exists()
        im_png = Image.open(png_p).convert("RGB")
        im_tif = Image.open(tif_p)
        dpi_tif = [float(x) for x in im_tif.info.get("dpi", (0, 0))]
        dpi_png = [float(x) for x in Image.open(png_p).info.get("dpi", (0, 0))]
        assert abs(dpi_tif[0] - 600) < 1 and abs(dpi_tif[1] - 600) < 1, (stem, dpi_tif)
        assert im_tif.info.get("compression") == "tiff_lzw", (stem, im_tif.info.get("compression"))
        assert im_tif.mode == "RGB", (stem, im_tif.mode)
        # 灰度核验：任一像素三通道最大差不超过 1
        arr = np.asarray(im_png, dtype=np.int16)
        max_chroma = int(np.max(np.abs(arr[..., 0] - arr[..., 1])) +
                         np.max(np.abs(arr[..., 1] - arr[..., 2])))
        assert max_chroma <= 1, (stem, max_chroma)
        checks.append({
            "stem": stem,
            "png": {"name": png_p.name, "bytes": png_p.stat().st_size,
                    "sha256": sha256(png_p), "size_px": list(Image.open(png_p).size),
                    "dpi": dpi_png},
            "tif": {"name": tif_p.name, "bytes": tif_p.stat().st_size,
                    "sha256": sha256(tif_p), "size_px": list(im_tif.size),
                    "dpi": dpi_tif, "compression": im_tif.info.get("compression"),
                    "mode": im_tif.mode},
            "grayscale_only": True, "max_channel_difference": max_chroma,
        })

    meta = {
        "target_journal": "American Journal of Industrial Medicine (AJIM)",
        "manuscript": str(MS),
        "manuscript_sha256": sha256(MS),
        "source_csv": {
            "Figure1_source.csv": {"sha256": sha256(SRC / "Figure1_source.csv")},
            "Figure2_source.csv": {"sha256": sha256(SRC / "Figure2_source.csv")},
            "Figure3_source.csv": {"sha256": sha256(SRC / "Figure3_source.csv")},
        },
        "results_stage2_sha256": sha256(RES),
        "figure_style": "black-and-white grayscale only; 600 dpi; TIFF LZW",
        "key_values": {
            "ltc_1982": 479558, "ltc_2025": 273076, "ltc_peak": [1989, 620979],
            "ltc_trough": [2015, 232629],
            "fat_1993": 758, "fat_2025": 970, "fat_peak": [2005, 1098],
            "fat_trough": [1996, 703],
            "ratio_1993": 17.842, "ratio_peak_2010": 40.569, "ratio_2025": 35.521,
            "ratio_2024_published": 30.521,
            "spearman": RHO, "top5_overlap": OV,
            "total_ltc_2025": 273076, "total_fatalities_2025": 970,
        },
        "figures": checks,
        "captions_file": {"name": cap_path.name, "bytes": cap_path.stat().st_size,
                          "sha256": sha256(cap_path)},
    }
    (OUT / "figure_sources_en_v1_AJIM.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    verify = {"target_journal": "AJIM", "n_figures": 3, "assertions_passed": True,
              "checks": {c["stem"]: {"png_bytes": c["png"]["bytes"], "tif_bytes": c["tif"]["bytes"],
                                     "size_px": c["tif"]["size_px"], "dpi": c["tif"]["dpi"],
                                     "compression": c["tif"]["compression"],
                                     "grayscale_only": c["grayscale_only"],
                                     "max_channel_difference": c["max_channel_difference"]}
                         for c in checks}}
    (OUT / "verify_figures_en_v1_AJIM.json").write_text(
        json.dumps(verify, ensure_ascii=False, indent=2), encoding="utf-8")

    print("OK: figures written to", OUT)
    for c in checks:
        print(c["stem"], c["tif"]["size_px"], c["tif"]["dpi"], c["png"]["bytes"], c["tif"]["bytes"])
