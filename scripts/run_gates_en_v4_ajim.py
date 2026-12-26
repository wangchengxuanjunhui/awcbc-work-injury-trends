# -*- coding: utf-8 -*-
"""Run writing_check / gate_text / writing-gate on the AJIM v4 files and
paper_quality_gate on stage 3. Logs saved next to this script."""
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
PQ = str(BASE / "_ops" / "scripts" / "paper_quality_gate.py")

TARGETS = [
    (D3 / "Manuscript_en_v4_AJIM.md", "en_v4_ajim"),
    (D3 / "STROBE_checklist_en_v4_AJIM.md", "strobe_en_v4_ajim"),
    (D3 / "Title_Page_AJIM_v3.md", "title_page_ajim_v3"),
]


def run(cmd):
    p = subprocess.run(cmd, capture_output=True)
    out = (p.stdout or b"") + (p.stderr or b"")
    try:
        txt = out.decode("utf-8")
    except UnicodeDecodeError:
        txt = out.decode("gbk", errors="replace")
    return p.returncode, txt


fails = []
for path, tag in TARGETS:
    rc, txt = run([PY, WC, str(path)])
    (HERE / f"writing_check_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    print(f"writing_check[{tag}] rc={rc}: {txt.strip().replace(chr(10), ' | ')}")
    if rc != 0:
        fails.append(f"writing_check:{tag}")

    rc, txt = run([PY, GT, str(path)])
    (HERE / f"gate_text_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    last = [l for l in txt.splitlines() if l.startswith("结论")]
    print(f"gate_text[{tag}] rc={rc}: {last[-1] if last else ''}")
    if rc != 0 or (last and "FAIL 0" not in last[-1]):
        fails.append(f"gate_text:{tag}")

    rc, txt = run([PY, WG, str(path)])
    (HERE / f"writing_gate_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    verdict = [l for l in txt.splitlines() if "判定" in l]
    print(f"writing-gate[{tag}] rc={rc}: {verdict[-1] if verdict else ''}")
    if rc != 0 or not verdict or "PASS" not in verdict[-1]:
        fails.append(f"writing-gate:{tag}")

rc, txt = run([PY, PQ, str(D3)])
(HERE / "paper_quality_gate_awcbc_v4_20261227.txt").write_text(txt, encoding="utf-8", newline="\n")
print("paper_quality_gate rc=%s" % rc)
print(txt.strip()[-500:])
if rc != 0 or "PASS" not in txt:
    fails.append("paper_quality_gate")

print("GATE_FAILS=%d" % len(fails))
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
