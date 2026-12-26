# -*- coding: utf-8 -*-
"""Build Manuscript_zh_v4_中国安全科学学报.md from v3 for round-015 candidate 3
(AWCBC NWISP), implementing the four new Gate B v3 P1 items (DeepSeek review)
and compressing the Chinese and English abstracts.

Reads v3 (SHA 8920e624...), applies exact substring replacements with unique
assertions, writes v4 and a JSON summary. v3 is left untouched.
"""
import hashlib
import io
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

D3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round015_awcbc")
V3 = D3 / "Manuscript_zh_v3_中国安全科学学报.md"
V4 = D3 / "Manuscript_zh_v4_中国安全科学学报.md"

text = io.open(V3, encoding="utf-8").read()
v3_sha = hashlib.sha256(V3.read_bytes()).hexdigest()
assert v3_sha.startswith("8920e624"), v3_sha
lines_v3 = text.splitlines()
assert len(lines_v3) == 297, len(lines_v3)


def sub(old, new, expect=1):
    global text
    c = text.count(old)
    assert c == expect, (c, old[:80])
    text = text.replace(old, new)


# ---------------------------------------------------------------- L1 version
sub("> 中文投稿稿 v3（《中国安全科学学报》格式源稿）",
    "> 中文投稿稿 v4（《中国安全科学学报》格式源稿）")

# ---------------------------------------------------------------- L23 Chinese abstract
CN_ABS = (
    "【目的】分析加拿大12个工伤补偿辖区受理失时索赔与受理死亡的长期趋势、辖区分化及2025年结构错位。"
    "【方法】基于加拿大工伤补偿协会报告与四维工作簿，用对数线性趋势、bootstrap区间、敏感性分析、双来源核对、"
    "σ与β收敛分析。【结果】失时索赔1982年479 558例降至2025年273 076例（−43.06%，−2.05%/年），"
    "受理死亡1993年758例升至2025年970例（+27.97%，+0.81%/年，95% CI跨0），"
    "死亡/失时索赔计数比（分子分母非同一批）由17.842升至35.521，可比辖区死亡5升5降，"
    "QC与AB占死亡净增89.62%，未发现σ与β收敛证据。2024年NWISP失时索赔较KSM高75 515例。"
    "2025年死亡65岁及以上占57.73%，有害物质接触占63.92%。"
    "【结论】受理口径下失时索赔降而死亡点估计升，辖区分化叠加结构错位，受理数非发生率，须明确口径。"
)
old_cn_abs = lines_v3[22]
assert old_cn_abs.startswith("【目的】") and len(old_cn_abs) == 422
sub(old_cn_abs, CN_ABS)

# ---------------------------------------------------------------- L29 English abstract
EN_ABS = (
    "**Purpose:** To quantify long-term trends, jurisdictional divergence and structural mismatch in 2025 "
    "for accepted lost-time claims and accepted fatalities across the 12 Canadian workers' compensation "
    "jurisdictions. **Methods:** AWCBC National Work Injury, Disease and Fatality Statistics 2023–2025 "
    "(Tables 1 and 22) and the 2025 age, event, industry and occupation workbooks were analysed with log-linear "
    "trends and moving-block bootstrap 95% confidence intervals, ten sensitivity scenarios for lost-time claims "
    "and four for fatalities, a same-year count ratio of accepted fatalities to accepted lost-time claims "
    "(per 10,000; numerator and denominator not the same claims), a 2024 NWISP–Key Statistical Measures (KSM) "
    "comparison, sigma and beta convergence, and Spearman correlation. **Results:** Accepted lost-time claims "
    "fell from 479,558 in 1982 to 273,076 in 2025 (−43.06%, −2.05% per year, 95% CI −3.21 to −1.47); accepted "
    "fatalities rose from 758 in 1993 to 970 in 2025 (+27.97%, +0.81% per year, 95% CI −0.12 to +1.34, crossing "
    "zero). The fatality-to-claim count ratio rose from 17.842 (95% CI 16.615 to 19.159) to 35.521 (95% CI "
    "33.351 to 37.833), peaking at 40.569 in 2010. Among the 10 jurisdictions with numeric endpoints, fatalities "
    "rose in 5 and fell in 5, Quebec and Alberta accounted for 89.62% of the national increase, and no evidence "
    "of sigma or beta convergence was found. In 2024, NWISP claims (342,714) exceeded KSM (267,199) by 75,515, "
    "decomposed into Ontario and Newfoundland and Labrador at 2.000 times plus Yukon. In 2025, workers aged 65 "
    "years and over accounted for 57.73% of fatalities, exposure to harmful substances for 63.92%, and claims "
    "concentrated at 25–29 years (11.91%) and bodily reaction and exertion (37.05%). **Conclusion:** Accepted "
    "lost-time claims declined while accepted fatalities rose in point estimates over four decades, with "
    "persistent jurisdictional heterogeneity and structural mismatch in 2025. Accepted counts are not incidence "
    "rates, and monitoring should state its reporting boundaries explicitly."
)
old_en_abs = lines_v3[28]
assert old_en_abs.startswith("**Purpose:**") and len(old_en_abs.split()) == 314
sub(old_en_abs, EN_ABS)

# ---------------------------------------------------------------- L39 introduction gap
sub("没有量化每万例受理失时索赔对应的受理死亡比",
    "没有量化当年受理死亡数与当年受理失时索赔数的计数比")

# ---------------------------------------------------------------- L55 1.2 indicator definition
sub(
    "同窗口受理口径致死比定义为每万例受理失时索赔对应的受理死亡数，即当年受理死亡数除以当年受理失时索赔数再乘以 10 000，报告 1993 年与 2025 年取值及峰值年份，其 95% 置信区间用计数比的 Poisson 对数正态近似。",
    "同窗口计数比定义为当年受理死亡数除以当年受理失时索赔数再乘以 10 000，即每万例当年受理失时索赔对应的当年受理死亡数，全文简称死亡—失时索赔计数比。该指标的两端不是同一批索赔：受理死亡按补偿机构受理年份记录，可能在事故或发病多年后才被受理，并包含与当年失时索赔无关的职业病死亡，因此它只表示两类行政受理计数的相对规模，不是致死概率、病死率或每十万工作者死亡率。报告 1993 年与 2025 年取值及峰值年份，其 95% 置信区间用计数比的 Poisson 对数正态近似。",
)

# ---------------------------------------------------------------- L59 jurisdiction metrics
sub("以及 2025 年每万例受理失时索赔对应的受理死亡数",
    "以及 2025 年死亡—失时索赔计数比")

# ---------------------------------------------------------------- L61 sigma definition
sub(
    "σ 收敛用每年 12 个辖区失时索赔对数（ln）值的样本标准差度量，报告 1982—1984 年三年均值与 2023—2025 年三年均值、逐年线性趋势斜率与 R²，并报告剔除 YT 的 11 辖区版本与 2024 年 KSM 校正版本，死亡序列报告 1993—1995 年与 2023—2025 年均值及年度趋势。",
    "σ 收敛用每年失时索赔为正值辖区的对数（ln）值样本标准差度量。1982—1990 年 YT 失时索赔为 0 不取对数，该年度纳入 11 个辖区，1991—2025 年纳入 12 个辖区，故含 YT 的序列为非平衡样本，只作敏感性对照。主参照为全期 11 个辖区的剔除 YT 平衡样本，并报告 2024 年 KSM 校正版本，死亡序列按正值辖区报告 1993—1995 年与 2023—2025 年均值及年度趋势。报告 1982—1984 年三年均值与 2023—2025 年三年均值、逐年线性趋势斜率与 R²。",
)

# ---------------------------------------------------------------- L63 structure methods
sub("类目每万例失时索赔死亡数",
    "类目死亡—失时索赔计数比（类目受理死亡数除以类目受理失时索赔数乘 10 000，分子分母非同一批索赔）")

# ---------------------------------------------------------------- L67 1.3 positioning
sub(
    "NWISP 不提供全职当量就业分母，本文不计算每十万工作者发生率，每万例受理失时索赔对应死亡是计数比而不是每十万工作者死亡率。",
    "NWISP 不提供全职当量就业分母，本文不计算每十万工作者发生率。死亡—失时索赔计数比的分子与分母不是同一批索赔，它不是致死概率，也不是每十万工作者死亡率。",
)

# ---------------------------------------------------------------- L73 2.1 national trends
sub("表 1 与图 1 给出全国趋势与受理口径致死比。",
    "表 1 与图 1 给出全国趋势与死亡—失时索赔计数比。")
sub(
    "每万例受理失时索赔对应的受理死亡由 1993 年 17.842 例（95% CI 16.615 至 19.159）升至 2025 年 35.521 例（95% CI 33.351 至 37.833），升幅 99.09%（95% CI 81.02% 至 118.96%），2010 年达到峰值 40.569 例。",
    "死亡—失时索赔计数比由 1993 年 17.842 例（95% CI 16.615 至 19.159）升至 2025 年 35.521 例（95% CI 33.351 至 37.833），升幅 99.09%（95% CI 81.02% 至 118.96%），2010 年达到峰值 40.569 例。",
)

# ---------------------------------------------------------------- L85 Table 1 note
sub(
    "每万例受理失时索赔对应的受理死亡 1993 年为 17.842（95% CI 16.615 至 19.159），2025 年为 35.521（95% CI 33.351 至 37.833），升幅 99.09%（95% CI 81.02% 至 118.96%），峰值 2010 年 40.569。",
    "死亡—失时索赔计数比 1993 年为 17.842（95% CI 16.615 至 19.159），2025 年为 35.521（95% CI 33.351 至 37.833），升幅 99.09%（95% CI 81.02% 至 118.96%），峰值 2010 年 40.569。该计数比为当年受理死亡数与当年受理失时索赔数之比，分子与分母不是同一批索赔。",
)

# ---------------------------------------------------------------- L89 2.2 sensitivity
sub("2025 年每万例受理失时索赔对应死亡 35.521 例，",
    "2025 年死亡—失时索赔计数比 35.521 例，")

# ---------------------------------------------------------------- L116 2.3 jurisdiction + QC/AB decomposition
sub(
    "2025 年每万例受理失时索赔对应的受理死亡在辖区间从 MB 的 10.72 到 PE 的 76.27，相差约 7 倍。",
    "2025 年死亡—失时索赔计数比在辖区间从 MB 的 10.72 到 PE 的 76.27，相差约 7 倍。全国受理死亡由 1993 年 758 例升至 2025 年 970 例，净增 212 例。10 个可比辖区合计净增 204 例，其中 QC 由 134 例增至 257 例（+123 例）、AB 由 77 例增至 144 例（+67 例），两者合计 +190 例，占全国净增的 89.62%。其余 8 个可比辖区合计 +14 例（ON +25、BC +14、NL +6，NS −13、MB −10、SK −6、NB −1、NT/NU −1），PE 与 YT 因 1993 年死亡为 X 不参与比较，对应残差 +8 例（PE 2025 年为 9 例）。",
)

# ---------------------------------------------------------------- L141 2.4 cross-source
sub("由于 KSM 校正 2024 年使每万例受理失时索赔对应的受理死亡由 30.521 例升至 38.997 例",
    "由于 KSM 校正 2024 年使死亡—失时索赔计数比由 30.521 例升至 38.997 例")

# ---------------------------------------------------------------- L159 2.5 sigma with YT
sub(
    "包含 YT 时失时索赔 σ（ln 值）由 1982—1984 年均值 1.626 升至 2023—2025 年均值 1.811（斜率 +0.00205，95% CI −0.00375 至 +0.00465，R² 0.1078），主要来自 YT 自 1991 年进入非零序列。",
    "含 YT 的 σ 序列为非平衡样本（1982—1990 年 YT 为 0 不取对数、n=11，1991—2025 年 n=12），失时索赔 σ（ln 值）由 1982—1984 年均值 1.626 升至 2023—2025 年均值 1.811（斜率 +0.00205，95% CI −0.00375 至 +0.00465，R² 0.1078），该上升主要反映 YT 自 1991 年进入正值序列的样本构成变化，不能解释为辖区离散度上升。",
)

# ---------------------------------------------------------------- L167-170 Table 5 rows
sub("| σ（ln 失时索赔）1982—1984 年均值 | 1.626 | — | — | — | 12 辖区 |",
    "| σ（ln 失时索赔，非平衡样本）1982—1984 年均值 | 1.626 | — | — | — | 11 辖区（YT=0 不取对数） |")
sub("| σ（ln 失时索赔）2023—2025 年均值 | 1.811 | +0.00205 | 0.1078 | −0.00375 至 +0.00465 | 44 年 |",
    "| σ（ln 失时索赔，非平衡样本）2023—2025 年均值 | 1.811 | +0.00205 | 0.1078 | −0.00375 至 +0.00465 | 44 年（11/12） |")

# ---------------------------------------------------------------- L179 Table 5 note
sub(
    "注：σ 为每年跨辖区 ln 值的样本标准差，趋势为 σ 对年份的线性回归。",
    "注：σ 为每年跨辖区 ln 值的样本标准差，趋势为 σ 对年份的线性回归。含 YT 的 σ 为非平衡样本，1982—1990 年 YT 为 0 不取对数（n=11），1991 年起 YT 为正值（n=12），其趋势斜率受样本构成变化影响，只作敏感性对照，剔除 YT 的 11 辖区平衡样本为主参照。",
)

# ---------------------------------------------------------------- L183 2.6 structure intro
sub("表 6 与图 3 给出 2025 年四个维度的结构对照。",
    "表 6 与图 3 给出 2025 年四个维度的结构对照。文中每万例失时索赔死亡数为当年受理死亡数与当年受理失时索赔数的计数比，分子与分母同样不是同一批索赔。")

# ---------------------------------------------------------------- L208 3.1 main findings
sub("每万例受理失时索赔对应的受理死亡由 17.842 例升至 35.521 例（95% CI 33.351 至 37.833），2010 年峰值 40.569 例。",
    "死亡—失时索赔计数比由 17.842 例升至 35.521 例（95% CI 33.351 至 37.833），2010 年峰值 40.569 例。")
sub("但死亡两端可比的 10 个辖区 5 升 5 降，σ 趋势与 β 收敛的六个斜率区间均跨 0",
    "但死亡两端可比的 10 个辖区 5 升 5 降，全国死亡净增 212 例中 QC 与 AB 合计贡献 190 例（89.62%），σ 趋势与 β 收敛的六个斜率区间均跨 0")

# ---------------------------------------------------------------- L214 3.2
sub("本文主序列保持计数口径，每万例受理失时索赔对应死亡是计数比而不是每十万工作者死亡率。",
    "本文主序列保持计数口径，死亡—失时索赔计数比的分子与分母不是同一批索赔，它不是每十万工作者死亡率。")

# ---------------------------------------------------------------- L218 3.2 China comparison
sub("构造 44 年双序列与每万例受理失时索赔死亡比",
    "构造 44 年双序列与死亡—失时索赔计数比")

# ---------------------------------------------------------------- L226 3.3
sub("会低估 2024 年每万例受理失时索赔死亡（30.521 对校正后 38.997）",
    "会低估 2024 年死亡—失时索赔计数比（30.521 对校正后 38.997）")

# ---------------------------------------------------------------- L230 3.4 limitations
sub(
    "每万例受理失时索赔对应死亡是计数比而不是每十万工作者死亡率，受理数的变化不能等同于风险变化。",
    "死亡—失时索赔计数比的分子与分母不是同一批索赔，它不是每十万工作者死亡率，受理数的变化不能等同于风险变化。",
)
sub("各维度占比均为计数份额，未按就业人数、劳动力年龄或行业构成标准化，",
    "各维度占比与类目计数比均为计数口径，未按就业人数、劳动力年龄或行业构成标准化，")

# ---------------------------------------------------------------- L232 policy
sub("2025 年每万例受理失时索赔死亡相差约 7 倍", "2025 年死亡—失时索赔计数比相差约 7 倍")

# ---------------------------------------------------------------- L236 conclusion
sub("同窗口每万例受理失时索赔对应的受理死亡由 17.842 例升至 35.521 例",
    "同窗口死亡—失时索赔计数比由 17.842 例升至 35.521 例")
sub("2) 11 个有定义辖区失时索赔全部下降，死亡两端可比 10 个辖区 5 升 5 降，未发现 σ 与 β 收敛证据",
    "2) 11 个有定义辖区失时索赔全部下降，死亡两端可比 10 个辖区 5 升 5 降，全国死亡净增 212 例中 QC 与 AB 合计 190 例（89.62%），未发现 σ 与 β 收敛证据")

# ---------------------------------------------------------------- sanity checks
out = text
assert "致死比" not in out
assert "每万例受理失时索赔对应的受理死亡" not in out
assert "；" not in out
assert "中文投稿稿 v3" not in out
assert "中文投稿稿 v4（《中国安全科学学报》格式源稿）" in out
assert "该指标的两端不是同一批索赔" in out
assert "（+27.97%，+0.81%/年，95% CI跨0）" in out
assert "非平衡样本" in out and "11/12" in out
assert "占全国净增的 89.62%" in out
out_lines = out.splitlines()
assert len(out_lines) == 297, len(out_lines)
assert len(out_lines[22]) <= 440 and len(out_lines[22]) <= 410
assert len(out.split("## Abstract\n\n")[1].split("\n\n**Keywords")[0].split()) <= 300
assert len(out.split("## Abstract\n\n")[1].split("\n\n**Keywords")[0].split()) == 299

V4.write_text(out, encoding="utf-8", newline="\n")
sha = hashlib.sha256(V4.read_bytes()).hexdigest()
cn_abs = out_lines[22]
en_abs = out.split("## Abstract\n\n")[1].split("\n\n**Keywords")[0]
summary = {
    "v3_sha256": v3_sha,
    "v3_bytes": V3.stat().st_size,
    "v4_sha256": sha,
    "v4_bytes": V4.stat().st_size,
    "v4_lines": len(out_lines),
    "v4_chars": len(out),
    "v4_nonspace_chars": len(re.sub(r"\s", "", out)),
    "cn_abstract_chars": len(cn_abs),
    "cn_abstract_cjk": sum(1 for c in cn_abs if "\u4e00" <= c <= "\u9fff"),
    "en_abstract_words": len(en_abs.split()),
    "changed_line_numbers": [i + 1 for i, (a, b) in enumerate(zip(lines_v3, out_lines)) if a != b],
}
(SRC / "build_manuscript_zh_v4_result.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=1))
