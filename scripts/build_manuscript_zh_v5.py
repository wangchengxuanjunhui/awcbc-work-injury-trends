# -*- coding: utf-8 -*-
"""Build Manuscript_zh_v5_中国安全科学学报.md from v4 for round-015 candidate 3
(AWCBC NWISP), implementing the Gate B v4 accepted P1 items and P2 items:
  D-P1-1 structure fatality share definition fixed to f/(f+l)
  D-P1-2 death sigma unbalanced positive-jurisdiction sample n=9-12
  D-P1-3 residual +8 attribution to PE and YT incomparable parts
  Q-P1-1 English ratio term unified as accepted fatality-to-lost-time-claim count ratio
  K-P1-1 China work-injury statistics reference sentence in 3.2
  D-P2-2 Figure 1 caption updated to count ratio with non-congruence note
  K-P2-1 Table 3 last column header expanded
  K-P2-2 Chinese abstract compressed to <=400 characters

Reads v4 (SHA 24912a1f...), applies exact substring replacements with unique
assertions, writes v5 and a JSON summary. v4 is left untouched.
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
V4 = D3 / "Manuscript_zh_v4_中国安全科学学报.md"
V5 = D3 / "Manuscript_zh_v5_中国安全科学学报.md"

text = io.open(V4, encoding="utf-8").read()
v4_sha = hashlib.sha256(V4.read_bytes()).hexdigest()
assert v4_sha.startswith("24912a1f"), v4_sha
lines_v4 = text.splitlines()
assert len(lines_v4) == 297, len(lines_v4)


def sub(old, new, expect=1):
    global text
    c = text.count(old)
    assert c == expect, (c, old[:80])
    text = text.replace(old, new)


# ---------------------------------------------------------------- L1 version
sub("> 中文投稿稿 v4（《中国安全科学学报》格式源稿）",
    "> 中文投稿稿 v5（《中国安全科学学报》格式源稿）")

# ---------------------------------------------------------------- L23 Chinese abstract (405 -> 399 chars)
sub("受理数非发生率，须明确口径。", "受理数非发生率。")

# ---------------------------------------------------------------- L29 English abstract terminology
sub(
    "a same-year count ratio of accepted fatalities to accepted lost-time claims (per 10,000; numerator and denominator not the same claims)",
    "the accepted fatality-to-lost-time-claim count ratio (per 10,000; numerator and denominator not the same claims)",
)
sub("The fatality-to-claim count ratio rose from 17.842",
    "The accepted fatality-to-lost-time-claim count ratio rose from 17.842")

# ---------------------------------------------------------------- L61 sigma definition (death sigma sample)
sub(
    "死亡序列按正值辖区报告 1993—1995 年与 2023—2025 年均值及年度趋势。",
    "死亡序列同样只对当年正值辖区取对数，各年 n 为 9 至 12（1993—1995 年为 10、11、10，2023—2025 年为 9、12、11），报告 1993—1995 年与 2023—2025 年均值及年度趋势。",
)

# ---------------------------------------------------------------- L63 structure share definition
sub(
    "类目内结构死亡占比（类目死亡数除以类目失时索赔数）",
    "类目内结构死亡占比（类目死亡数除以类目死亡数与类目失时索赔数之和）",
)

# ---------------------------------------------------------------- L116 residual +8 attribution
sub(
    "PE 与 YT 因 1993 年死亡为 X 不参与比较，对应残差 +8 例（PE 2025 年为 9 例）。",
    "PE 与 YT 因 1993 年死亡为 X 不参与比较，残差 +8 例来自 PE 与 YT 的不可比部分（PE 2025 年为 9 例，1993 年 PE 与 YT 及 2025 年 YT 为 X），不能单独归因于 PE。",
)

# ---------------------------------------------------------------- L122 Table 3 header
sub("| 2025 每万例死亡 |", "| 2025 死亡—失时索赔计数比 |")

# ---------------------------------------------------------------- L137 Table 3 note
sub(
    "X 为 NWISP 对小于等于 3 的单元格的抑制标记。",
    "X 为 NWISP 对小于等于 3 的单元格的抑制标记。最后一列为 2025 年死亡—失时索赔计数比，分子与分母不是同一批索赔。",
)

# ---------------------------------------------------------------- L159 2.5 death sigma sample + power
sub(
    "死亡 σ 由 1993—1995 年均值 1.231 升至 2023—2025 年 1.422，趋势斜率 +0.00313（95% CI −0.00435 至 +0.00605，R² 0.0621）。",
    "死亡 σ 由 1993—1995 年均值 1.231 升至 2023—2025 年 1.422，趋势斜率 +0.00313（95% CI −0.00435 至 +0.00605，R² 0.0621）。该序列同样只对当年正值辖区取对数，各年 n 为 9 至 12（1993—1995 年为 10、11、10，2023—2025 年为 9、12、11），每年纳入辖区数少，检验功效有限。",
)

# ---------------------------------------------------------------- L171-172 Table 5 death sigma rows
sub(
    "| σ（ln 受理死亡）1993—1995 年均值 | 1.231 | — | — | — | 12 辖区 |",
    "| σ（ln 受理死亡，正值辖区）1993—1995 年均值 | 1.231 | — | — | — | 正值辖区（n=9—12，1993—1995 年 10/11/10） |",
)
sub(
    "| σ（ln 受理死亡）2023—2025 年均值 | 1.422 | +0.00313 | 0.0621 | −0.00435 至 +0.00605 | 33 年 |",
    "| σ（ln 受理死亡，正值辖区）2023—2025 年均值 | 1.422 | +0.00313 | 0.0621 | −0.00435 至 +0.00605 | 33 年（n=9—12，2023—2025 年 9/12/11） |",
)

# ---------------------------------------------------------------- L179 Table 5 note
sub(
    "剔除 YT 的 11 辖区平衡样本为主参照。",
    "剔除 YT 的 11 辖区平衡样本为主参照。受理死亡 σ 同样只对当年正值辖区取对数，为各年 n=9—12 的非平衡样本（1993—1995 年 10、11、10，2023—2025 年 9、12、11），每年纳入辖区数少，趋势检验功效有限。",
)

# ---------------------------------------------------------------- L220 3.2 China reference sentence
sub(
    "可为中国工伤保险统计的跨地区比较、口径边界说明与职业病受理监测提供方法参照。本文的数值不外推到中国，也不作中加水平的直接比较。",
    "可为中国工伤保险统计的跨地区比较、口径边界说明与职业病受理监测提供方法参照。中国工伤保险以省级统筹为主，统计年鉴的指标口径与历史数据修订会影响跨省、跨年的可比性，跨省口径差异与职业病受理监测同样需要先核对来源与修订记录再作比较。本文的数值不外推到中国，也不作中加水平的直接比较。",
)

# ---------------------------------------------------------------- L293 Figure 1 caption
sub(
    "**Figure 1** 全国受理失时索赔、受理死亡与每万例受理失时索赔对应受理死亡的年度变化。Panel a shows accepted lost-time claims (1982–2025) and accepted fatalities (1993–2025) on logarithmic axes. Panel b shows accepted fatalities per 10,000 accepted lost-time claims (1993–2025) with the 1993 and 2025 values and the 2010 peak marked.",
    "**Figure 1** 全国受理失时索赔、受理死亡与死亡—失时索赔计数比的年度变化（计数比分子与分母不是同一批索赔）。Panel a shows accepted lost-time claims (1982–2025) and accepted fatalities (1993–2025) on logarithmic axes. Panel b shows the accepted fatality-to-lost-time-claim count ratio (per 10,000; numerator and denominator not the same claims, 1993–2025) with the 1993 and 2025 values and the 2010 peak marked.",
)

# ---------------------------------------------------------------- sanity checks
out = text
assert "致死比" not in out
assert "每万例受理失时索赔对应" not in out
assert "；" not in out
assert "中文投稿稿 v4" not in out
assert "中文投稿稿 v5（《中国安全科学学报》格式源稿）" in out
assert "类目死亡数除以类目死亡数与类目失时索赔数之和" in out
assert "不能单独归因于 PE" in out
assert "accepted fatality-to-lost-time-claim count ratio" in out
assert "fatality-to-claim count ratio" not in out
assert "省级统筹" in out
assert "正值辖区（n=9—12，1993—1995 年 10/11/10）" in out
assert "33 年（n=9—12，2023—2025 年 9/12/11）" in out
assert "| 2025 死亡—失时索赔计数比 |" in out
out_lines = out.splitlines()
assert len(out_lines) == 297, len(out_lines)
cn_abs = out_lines[22]
en_abs = out.split("## Abstract\n\n")[1].split("\n\n**Keywords")[0]
assert len(cn_abs) <= 400, len(cn_abs)
assert len(en_abs.split()) <= 300, len(en_abs.split())

V5.write_text(out, encoding="utf-8", newline="\n")
sha = hashlib.sha256(V5.read_bytes()).hexdigest()
summary = {
    "v4_sha256": v4_sha,
    "v4_bytes": V4.stat().st_size,
    "v5_sha256": sha,
    "v5_bytes": V5.stat().st_size,
    "v5_lines": len(out_lines),
    "v5_chars": len(out),
    "v5_nonspace_chars": len(re.sub(r"\s", "", out)),
    "cn_abstract_chars": len(cn_abs),
    "cn_abstract_cjk": sum(1 for c in cn_abs if "\u4e00" <= c <= "\u9fff"),
    "en_abstract_words": len(en_abs.split()),
    "changed_line_numbers": [i + 1 for i, (a, b) in enumerate(zip(lines_v4, out_lines)) if a != b],
}
(SRC / "build_manuscript_zh_v5_result.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=1))
