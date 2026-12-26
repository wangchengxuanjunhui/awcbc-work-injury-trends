# -*- coding: utf-8 -*-
"""Save record gate logs, append PROGRESS.md, and update board T-0086 for the AJIM v4 step."""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
D3 = BASE / "论文流水线" / "阶段3-AWCBC索赔死亡趋势"
HERE = Path(__file__).resolve().parent
PY = sys.executable

WC = str(BASE / "_ops" / "scripts" / "writing_check.py")
GT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WG = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"
REC = D3 / "Manuscript_en_v4_AJIM_改稿与核验记录.md"


def run(cmd):
    p = subprocess.run(cmd, capture_output=True)
    out = (p.stdout or b"") + (p.stderr or b"")
    try:
        return p.returncode, out.decode("utf-8")
    except UnicodeDecodeError:
        return p.returncode, out.decode("gbk", errors="replace")


rc, txt = run([PY, WC, str(REC)])
(HERE / "writing_check_record_en_v4_ajim.txt").write_text(txt, encoding="utf-8", newline="\n")
assert rc == 0, txt
rc, txt = run([PY, GT, str(REC)])
(HERE / "gate_text_record_en_v4_ajim.txt").write_text(txt, encoding="utf-8", newline="\n")
assert rc == 0 and "FAIL 0" in txt, txt
rc, txt = run([PY, WG, str(REC)])
(HERE / "writing_gate_record_en_v4_ajim.txt").write_text(txt, encoding="utf-8", newline="\n")
assert rc == 0 and "PASS" in txt, txt
print("record gates saved")

line = (
    "- 2026-12-27 05:46 ｜ 论文流水线轮次（自动事件）推进 round-015 候选 3（AWCBC 12 辖区受理失时索赔与受理死亡，"
    "改投 American Journal of Industrial Medicine）阶段 3 英文稿 v4、Title Page v3 与 STROBE v4 完成："
    "按 对抗自审_en_v3_AJIM.md 裁决新建 Manuscript_en_v4_AJIM.md（68,945 字节，272 行，SHA-256 a742030c…3bfa23），"
    "由 build_manuscript_en_v4_ajim.py 从 v3 只改 5 行（13、15、117、200、210），断言 v3 未改（aa5bd375…fde7de47）与 272 行不变。"
    "P1-A 摘要 L13 改 No evidence of sigma or beta convergence was found. 并 L15 删 in accepted counts 三词，摘要 245 词（含标签 249）不超过 250；"
    "P1-B 结论第 1 条 L210 补 in point estimates；P1-C 表 3 注 L117 补端点变化与对数线性年变化可反号的说明；"
    "P1-D L200 的 2.000 倍解释改为 unverified explanations such as ... pending official clarification。"
    "新建 Title_Page_AJIM_v3.md/.docx/.pdf（37 行，摘要 245/249、正文 7,382 词，仓库链接保留）；"
    "STROBE_checklist_en_v4_AJIM.md（77 行，Reported 29、Partial 0、Not applicable 5，覆盖率 29/29 = 100%，变更记录更新至 v4）。"
    "核验：verify_manuscript_en_v4_ajim.py 57 项 0 失败 PASS（含 G10 至 G13、v1 至 v3 未改），"
    "verify_title_page_ajim_v3.py 39 项 0 失败 PASS，verify_strobe_en_v4_ajim.py 203 项 0 失败 PASS；"
    "writing_check 三件通过（稿件 57,737 字，标点 0），gate_text 三件 FAIL 0 / WARN 0，"
    "writing-gate 稿件 PASS（AI 率 58.4 low），STROBE PASS（59.7 low），Title Page PASS_WITH_WARN（72.2 medium 结构化字段，非阻断）；"
    "paper_quality_gate 复跑 PASS 100/100（创新性 40、学术性 30、论文质量 30）；"
    "新建 Manuscript_en_v4_AJIM_改稿与核验记录.md（writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate PASS，AI 率 55.2 low）。"
    "脚本与日志在 _src/round015_awcbc/alt_journal/（build_manuscript_en_v4_ajim.py、verify_manuscript_en_v4_ajim.py、build_title_page_ajim_v3.py、verify_title_page_ajim_v3.py、build_strobe_en_v4_ajim.py、verify_strobe_en_v4_ajim.py、run_gates_en_v4_ajim.py）。"
    "未改 Manuscript_en_v1 至 v3_AJIM.md、Title_Page_AJIM_v1 与 v2、旧 STROBE 清单、Supplementary Table S1、figures_en_AJIM、COI 表、中文 v5 稿件、阶段 1 与阶段 2 文件、公开仓库、投稿台账与投稿锁，未投稿，未推飞书。"
    "下一步：按 AJIM 须知做门 A 排版校样（含行号）、门 C 机械检查、公开仓库同步 v4 与匿名回读，复核在投锁后提交。本轮无新硬阻塞。"
)

p = BASE / "论文流水线" / "PROGRESS.md"
t = open(p, encoding="utf-8").read()
if not t.endswith("\n"):
    t += "\n"
t += "\n" + line + "\n"
open(p, "w", encoding="utf-8", newline="\n").write(t)
print("PROGRESS appended; lines:", len(t.splitlines()))

note = (
    "2026-12-27 05:46 ｜ round-015 候选 3 AWCBC 12 辖区受理失时索赔与受理死亡改投 American Journal of Industrial Medicine，"
    "阶段 3 英文稿 v4、Title Page v3 与 STROBE v4 完成。按 对抗自审_en_v3_AJIM.md 裁决落实四项 P1："
    "摘要改 No evidence of sigma or beta convergence 并压词至 245/249；结论第 1 条补 in point estimates；"
    "表 3 注说明端点变化与对数线性年变化可反号；2.000 倍解释标 unverified 待官方澄清。"
    "v3 未改（SHA-256 aa5bd375…fde7de47），v4 272 行 68,945 字节 SHA-256 a742030c…3bfa23。"
    "verify 57/39/203 项全 PASS；writing_check 三件通过；gate_text FAIL 0 / WARN 0；"
    "writing-gate 稿件 PASS（AI 58.4 low）、STROBE PASS（59.7 low）、Title Page PASS_WITH_WARN（72.2 medium 结构化字段）；"
    "paper_quality_gate PASS 100/100。未改稿件附件与公开仓库，未投稿，未推飞书。"
    "下一步：门 A 排版校样（含行号）、门 C、公开仓库同步 v4 与匿名回读，复核在投锁后提交。"
)
r = subprocess.run([PY, str(BASE / "_ops" / "scripts" / "board.py"), "status", "T-0086", "完成", "--note", note],
                   capture_output=True, text=True, encoding="utf-8", cwd=str(BASE))
print(r.stdout.strip())
print(r.stderr.strip())
