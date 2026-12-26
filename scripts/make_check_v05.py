# -*- coding: utf-8 -*-
"""Create check_numbers_v05.py from v04: point to v5, update assertions for
Gate B v4 accepted P1/P2 fixes, and add section O (v5 implementation checks)."""
import io
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round015_awcbc")
src = io.open(SRC / "check_numbers_v04.py", encoding="utf-8").read()


def rep(old, new, expect=1):
    global src
    c = src.count(old)
    assert c == expect, (c, old[:100])
    src = src.replace(old, new)


# docstring header
rep(
    "and accepted fatalities, 1982-2025), Manuscript_zh_v4_中国安全科学学报.md against",
    "and accepted fatalities, 1982-2025), Manuscript_zh_v5_中国安全科学学报.md against",
)
rep(
    "Read-only on the manuscript. Writes check_numbers_v04.json and exits 0 only if\n"
    "every check passes. v3 (SHA 8920e624..., 93 checks) is left untouched; v4 adds\n"
    "the Gate B v3 P1 items (count-ratio renaming and numerator-denominator\n"
    "non-congruence, Chinese abstract CI caveat, unbalanced sigma-with-YT sample,\n"
    "QC/AB decomposition of the national fatality rise) and compressed abstracts.",
    "Read-only on the manuscript. Writes check_numbers_v05.json and exits 0 only if\n"
    "every check passes. v4 (SHA 24912a1f..., 97 checks) is left untouched; v5 adds\n"
    "the Gate B v4 accepted P1/P2 items (structure fatality share f/(f+l) definition,\n"
    "death sigma positive-jurisdiction n=9-12, residual +8 attribution, English ratio\n"
    "terminology, China work-injury statistics reference sentence, Figure 1 caption,\n"
    "Table 3 header, Chinese abstract <=400 characters).",
)
rep('MS = D3 / "Manuscript_zh_v4_中国安全科学学报.md"',
    'MS = D3 / "Manuscript_zh_v5_中国安全科学学报.md"')
rep('check_numbers_v04.json', 'check_numbers_v05.json')

# L1 version / v4 unchanged
rep(
    'chk("L1", "v2原稿未改（SHA 7b6ac9aa…77ae6，295行），v3原稿未改（SHA 8920e624…4d793，297行），v4为297行且首行为v4标识，无v1残行",',
    'chk("L1", "v2原稿未改（SHA 7b6ac9aa…77ae6，295行），v3原稿未改（SHA 8920e624…4d793，297行），v4原稿未改（SHA 24912a1f…01ef9e8），v5为297行且首行为v5标识，无v1残行",',
)
rep(
    '    and lines[0] == "> 中文投稿稿 v4（《中国安全科学学报》格式源稿）"\n'
    '    and "中文投稿稿 v1" not in text and "中文投稿稿 v3" not in lines[0])',
    '    and lines[0] == "> 中文投稿稿 v5（《中国安全科学学报》格式源稿）"\n'
    '    and "中文投稿稿 v1" not in text and "中文投稿稿 v4" not in lines[0]\n'
    '    and hashlib.sha256((D3 / "Manuscript_zh_v4_中国安全科学学报.md").read_bytes()).hexdigest().startswith("24912a1f"))',
)

# F6 table 5 death sigma rows
rep(
    '    ok_t5 = ok_t5 and t5[1][5] == "44 年（11/12）" and t5[3][5] == "44 年" and t5[5][5] == "33 年"',
    '    ok_t5 = ok_t5 and t5[1][5] == "44 年（11/12）" and t5[3][5] == "44 年"\n'
    '    ok_t5 = ok_t5 and t5[4][5] == "正值辖区（n=9—12，1993—1995 年 10/11/10）" and t5[5][5] == "33 年（n=9—12，2023—2025 年 9/12/11）"',
)
rep(
    '    ok_t5 = ok_t5 and "非平衡样本" in t5[0][0] and "非平衡样本" in t5[1][0]',
    '    ok_t5 = ok_t5 and "非平衡样本" in t5[0][0] and "非平衡样本" in t5[1][0]\n'
    '    ok_t5 = ok_t5 and "正值辖区" in t5[4][0] and "正值辖区" in t5[5][0]',
)

# J2 English abstract word count 299 -> 294
rep('    and eq(len(en_line.split()), 299, 0))',
    '    and eq(len(en_line.split()), 294, 0))')

# N1 coverage of old Figure 1 phrase
rep('    and "每万例受理失时索赔对应的受理死亡" not in txt_ns',
    '    and "每万例受理失时索赔对应" not in txt_ns')

# N2 abstracts
rep(
    'chk("N2", "摘要压缩与要点：中文405字符（216汉字）含95% CI跨0与计数比非同一批，英文299词含crossing zero与non-congruence",\n'
    '    "abstracts",\n'
    '    len(lines[22]) == 405 and len(lines[22]) <= 410\n'
    '    and sum(1 for c in lines[22] if "\\u4e00" <= c <= "\\u9fff") == 216',
    'chk("N2", "摘要压缩与要点：中文399字符（211汉字）<=400含95% CI跨0与计数比非同一批，英文294词含crossing zero与non-congruence",\n'
    '    "abstracts",\n'
    '    len(lines[22]) == 399 and len(lines[22]) <= 400\n'
    '    and sum(1 for c in lines[22] if "\\u4e00" <= c <= "\\u9fff") == 211',
)
rep('    and len(en_line.split()) == 299 and len(en_line.split()) <= 300',
    '    and len(en_line.split()) == 294 and len(en_line.split()) <= 300')

# N4 residual sentence
rep(
    '    and has("PE 与 YT 因 1993 年死亡为 X 不参与比较，对应残差 +8 例（PE 2025 年为 9 例）")',
    '    and has("PE 与 YT 因 1993 年死亡为 X 不参与比较，残差 +8 例来自 PE 与 YT 的不可比部分（PE 2025 年为 9 例，1993 年 PE 与 YT 及 2025 年 YT 为 X），不能单独归因于 PE")',
)

# Section O appended before summary
marker = "# ============================================================ summary"
assert src.count(marker) == 1
section_o = r'''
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

'''
src = src.replace(marker, section_o + marker)
out = SRC / "check_numbers_v05.py"
io.open(out, "w", encoding="utf-8", newline="\n").write(src)
print("written", out, len(src))
