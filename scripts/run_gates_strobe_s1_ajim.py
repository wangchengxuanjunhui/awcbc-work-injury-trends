# -*- coding: utf-8 -*-
"""Run writing_check / gate_text / writing-gate on the English STROBE checklist
and Supplementary Table S1 v1, plus paper_quality_gate on stage 3."""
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
    (D3 / "STROBE_checklist_en_v1_AJIM.md", "strobe_en_v1_ajim"),
    (D3 / "Supplementary_Table_S1_data_screening_flow_en_v1_AJIM.md", "supp_table_s1_en_v1_ajim"),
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
for target, tag in TARGETS:
    rc, txt = run([PY, WC, str(target)])
    (HERE / f"writing_check_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    print(f"[{tag}] writing_check rc={rc}: {txt.strip().replace(chr(10), ' | ')}")
    if rc != 0:
        fails.append(f"writing_check:{tag}")

    rc, txt = run([PY, GT, str(target)])
    (HERE / f"gate_text_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    last = [l for l in txt.splitlines() if l.startswith("结论")]
    print(f"[{tag}] gate_text rc={rc}: {last[-1] if last else txt.strip()[-200:]}")
    if rc != 0 or (last and "FAIL 0" not in last[-1]):
        fails.append(f"gate_text:{tag}")

    rc, txt = run([PY, WG, str(target)])
    (HERE / f"writing_gate_{tag}.txt").write_text(txt, encoding="utf-8", newline="\n")
    verdict = [l for l in txt.splitlines() if "判定" in l]
    print(f"[{tag}] writing-gate rc={rc}: {verdict[-1] if verdict else txt.strip()[-200:]}")
    if rc != 0 or not verdict or "PASS" not in verdict[-1]:
        fails.append(f"writing-gate:{tag}")

rc, txt = run([PY, PQ, str(D3)])
(HERE / "paper_quality_gate_strobe_s1_ajim.txt").write_text(txt, encoding="utf-8", newline="\n")
print("paper_quality_gate rc=%s" % rc)
print(txt.strip()[-600:])
if rc != 0 or "PASS" not in txt:
    fails.append("paper_quality_gate")

print("GATE_FAILS=%d" % len(fails))
for f in fails:
    print("FAIL:", f)
sys.exit(1 if fails else 0)
