# -*- coding: utf-8 -*-
"""Save record gate logs, append PROGRESS.md, and update board T-0086 for the AJIM v4 Gate A/C step."""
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

RECORDS = [
    ("排版核验_AJIM_v4", D3 / "排版核验_AJIM_v4.md"),
    ("门A_逐页目检记录_AJIM_v4", D3 / "门A_逐页目检记录_AJIM_v4.md"),
    ("门C_机械检查记录_AJIM_v4", D3 / "门C_机械检查记录_AJIM_v4.md"),
]


def run(cmd):
    p = subprocess.run(cmd, capture_output=True)
    out = (p.stdout or b"") + (p.stderr or b"")
    for enc in ("utf-8", "gbk", "utf-16"):
        try:
            return p.returncode, out.decode(enc)
        except UnicodeDecodeError:
            continue
    return p.returncode, out.decode("utf-8", errors="replace")


for name, rec in RECORDS:
    rc, txt = run([PY, WC, str(rec)])
    (HERE / f"writing_check_{name}.txt").write_text(txt, encoding="utf-8", newline="\n")
    assert rc == 0 and "通过" in txt, (name, txt[-500:])
    rc, txt = run([PY, GT, str(rec)])
    (HERE / f"gate_text_{name}.txt").write_text(txt, encoding="utf-8", newline="\n")
    assert rc == 0 and "FAIL 0" in txt, (name, txt[-500:])
    rc, txt = run([PY, WG, str(rec)])
    (HERE / f"writing_gate_{name}.txt").write_text(txt, encoding="utf-8", newline="\n")
    assert rc == 0 and "PASS" in txt and "FAIL" not in txt.split("判定:")[1][:40], (name, txt[:600])
    print("record gates saved:", name)

line = (
    "- 2026-12-27 05:58 ｜ 论文流水线轮次（自动事件）推进 round-015 候选 3（AWCBC 12 辖区受理失时索赔与受理死亡，"
    "改投 American Journal of Industrial Medicine）阶段 3 门 A 排版校样（含行号）与门 C 机械检查完成："
    "新建 Manuscript_en_v4_AJIM_submission.docx（1,508,399 字节，SHA-256 fee7f7b4b…0b56960b）"
    "与同名 .pdf（34 页，829,704 字节，SHA-256 189ebb98…d698fc31），由 build_submission_ajim_v4.py 从 Manuscript_en_v4_AJIM.md（未改，SHA-256 a742030c…0d3bfa23）生成："
    "A4 单栏、四边 2.54 cm、Times New Roman 12 磅、2.0 倍行距、左边界连续行号（至 758）、页脚 Page X of Y、"
    "6 张三线表（行数 4/15/13/6/12/5，列数 11/4/10/5/6/7，表内 8 磅，表 3 为 7 磅，表题表注同页绑定）、3 张 600 dpi 主图嵌入第 32 至 34 页、"
    "DOCX 属性与盲审文本无作者身份。源稿第 1 行内部构建说明不入校样，正文与表格逐字逐数字按源顺序。"
    "核验：verify_submission_ajim_v4.py 30 项断言 0 失败 PASS（6 表逐格一致、全部段落与数字 token 在文、摘要 245/249 词、关键词 6、参考文献 19、图注 3、嵌入图 3、行号与页脚域、盲审 9 项无命中、PDF 34 页无替换字符）。"
    "门 A：34 页 110 dpi 逐页 read_image 目检 PASS（记录 门A_逐页目检记录_AJIM_v4.md），首版发现正文 Table 开头的段落误加粗、表 1/3/6 窄列拆词、表 5 跨页断头三处版式问题，修脚本重建重渲并全页复检后全部消除。"
    "门 C：gate_text 对投稿排版 DOCX 与源稿 md 均 FAIL 0 / WARN 0（记录 门C_机械检查记录_AJIM_v4.md），源稿仅表 5 样本量口径清单 2 条已核对无冲突。"
    "paper_quality_gate 复跑 PASS 100/100（创新性 40、学术性 30、论文质量 30）。新建三份记录 writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate 通过；脚本与日志在 _src/round015_awcbc/alt_journal/（build_submission_ajim_v4.py、verify_submission_ajim_v4.py、submission_ajim_v4_meta.json、verify_submission_ajim_v4.json、gateA_pages_ajim_v4/、gateA_render_ajim_v4.json 与各 gate 日志）。"
    "未改 Manuscript_en_v1 至 v4_AJIM.md、Title_Page_AJIM_v3、STROBE v4、Supplementary Table S1、figures_en_AJIM、COI 表、中文 v5 稿件、阶段 1 与阶段 2 文件、公开仓库、投稿台账与投稿锁，未投稿，未推飞书。"
    "下一步：公开仓库同步 v4 稿件、Title Page v3、STROBE v4、COI 表与 figures_en_AJIM 并匿名回读，复核在投锁后按 Wiley Research Exchange 提交。本轮无新硬阻塞。"
)
p = BASE / "论文流水线" / "PROGRESS.md"
t = open(p, encoding="utf-8").read()
if not t.endswith("\n"):
    t += "\n"
t += "\n" + line + "\n"
open(p, "w", encoding="utf-8", newline="\n").write(t)
print("PROGRESS appended; lines:", len(t.splitlines()))

note = (
    "2026-12-27 05:58 ｜ round-015 候选 3 AWCBC 12 辖区受理失时索赔与受理死亡改投 American Journal of Industrial Medicine，"
    "阶段 3 门 A 排版校样（含行号）与门 C 完成。新建 Manuscript_en_v4_AJIM_submission.docx（1,508,399 字节，SHA-256 fee7f7b4…0b56960b）"
    "与 .pdf（34 页，829,704 字节，SHA-256 189ebb98…d698fc31）：A4 四边 2.54 cm、Times New Roman 12 磅、2.0 倍行距、"
    "连续行号至 758、Page X of Y、6 张三线表整块同页、3 张 600 dpi 主图、DOCX 属性匿名盲审。"
    "verify 30 项 0 失败 PASS。门 A 34 页逐页目检 PASS（修正正文误加粗、表列拆词与表 5 跨页后重建复检）。"
    "gate_text DOCX 与源稿均 FAIL 0 / WARN 0。paper_quality_gate PASS 100/100。三份记录 writing_check、gate_text、writing-gate 均通过。"
    "未改源稿 v4 与其它文件，未投稿，未推飞书。下一步：公开仓库同步 v4 与匿名回读，复核在投锁后提交。"
)
r = subprocess.run([PY, str(BASE / "_ops" / "scripts" / "board.py"), "status", "T-0086", "完成", "--note", note],
                   capture_output=True, text=True, encoding="utf-8", cwd=str(BASE))
print(r.stdout.strip())
print(r.stderr.strip())
