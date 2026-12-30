# -*- coding: utf-8 -*-
"""Verify 2026-12-30 new-manual files for R-04 (论证链自检.md and AI使用记录.md)."""
import hashlib
import io
import json
import os

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线"
STAGE3 = os.path.join(ROOT, "阶段3-AWCBC索赔死亡趋势")
MS = os.path.join(STAGE3, "Manuscript_en_v4.1_HealthReports.md")
LOGIC = os.path.join(STAGE3, "论证链自检.md")
AIUSE = os.path.join(STAGE3, "AI使用记录.md")
OUT = os.path.join(ROOT, r"_src\round015_awcbc\retreat_r04\verify_new_rule_files_r04_20261230_result.json")

checks = []
def ck(name, cond, detail=""):
    checks.append({"check": name, "pass": bool(cond), "detail": str(detail)[:400]})

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

ms_sha = sha(MS)
ck("manuscript_sha_unchanged", ms_sha == "5171907856628aabe9016fcc93ab0c1daf79550e09a6fe0288aff13d17b44daa", ms_sha)
ck("logic_exists", os.path.isfile(LOGIC), os.path.getsize(LOGIC))
ck("aiuse_exists", os.path.isfile(AIUSE), os.path.getsize(AIUSE))

logic = io.open(LOGIC, encoding="utf-8").read()
aiuse = io.open(AIUSE, encoding="utf-8").read()
ck("logic_no_semicolon", "；" not in logic, logic.count("；"))
ck("logic_no_dash", "——" not in logic, logic.count("——"))
ck("aiuse_no_semicolon", "；" not in aiuse, aiuse.count("；"))
ck("aiuse_no_dash", "——" not in aiuse, aiuse.count("——"))

for h in ["## 一句话贡献", "## 核心结论—证据表", "## 假设是否预先锁定", "## 不利与阴性结果",
          "## 方法复现清单", "## 反防御性写作五问", "## 新版手册接入核对（2026-12-30）"]:
    ck("logic_heading:" + h, h in logic)
ck("logic_mentions_v4.1_sha", "5171907856628aabe9016fcc93ab0c1daf79550e09a6fe0288aff13d17b44daa" in logic)
ck("logic_mentions_manual", "新版手册" in logic and "2026-12-30" in logic)

rows = [l for l in logic.splitlines() if l.startswith("| 受理") or l.startswith("| 每万例") or l.startswith("| 2024 年") or l.startswith("| 未发现") or l.startswith("| 2025 年") or l.startswith("| 独立")]
ck("logic_evidence_rows_ge_7", len(rows) >= 7, len(rows))
# evidence paths referenced must exist
paths = [
    r"阶段2-AWCBC索赔死亡趋势\results_stage2.json",
    r"阶段2-AWCBC索赔死亡趋势\ksm_2024_crosswalk.csv",
    r"阶段2-AWCBC索赔死亡趋势\structure_2025_long.csv",
    r"阶段2-AWCBC索赔死亡趋势\分析计划.md",
    r"阶段3-AWCBC索赔死亡趋势\bootstrap_v3_results.json",
    r"阶段3-AWCBC索赔死亡趋势\Supplementary_Table_S2_HealthReports.md",
    r"阶段3-AWCBC索赔死亡趋势\Supplementary_Table_S3_HealthReports.md",
    r"阶段3-AWCBC索赔死亡趋势\Supplementary_Table_S4_HealthReports.md",
    r"阶段3-AWCBC索赔死亡趋势\Supplementary_Table_S5_HealthReports.md",
    r"阶段3-AWCBC索赔死亡趋势\数字对账_en_v4.1_HealthReports_2026-12-30.md",
    r"阶段3-AWCBC索赔死亡趋势\STROBE_checklist_v4.1_HealthReports.md",
    r"阶段3-AWCBC索赔死亡趋势\对抗自审_en_v4_HealthReports.md",
    r"阶段3-AWCBC索赔死亡趋势\修订记录_en_v4_HealthReports_2026-12-30.md",
    r"阶段3-AWCBC索赔死亡趋势\修订记录_en_v4.1_HealthReports_2026-12-30.md",
    r"阶段3-AWCBC索赔死亡趋势\创新性评估.md",
    r"阶段3-AWCBC索赔死亡趋势\目标刊推荐_改投_HealthReports_20261230.md",
    r"阶段3-AWCBC索赔死亡趋势\退稿处理记录_R-04_20261230.md",
    r"阶段3-AWCBC索赔死亡趋势\figures\Figure1_source.csv",
    r"_src\round015_awcbc\retreat_r04\upgrade_U3_external_validation.json",
    r"_src\round015_awcbc\retreat_r04\external_lfs\14100463.csv",
    r"_src\round015_awcbc\retreat_r04\external_lfs\14100327.csv",
    r"_src\round015_awcbc\retreat_r04\check_numbers_en_v4_1_HealthReports_result.json",
]
for p in paths:
    full = os.path.join(ROOT, p)
    ck("path_exists:" + p, os.path.exists(full), full)

for k in ["## 披露声明", "## 责任", "deepseek-v4-pro", "GLM-5.3", "Qwen3.6-35B-A3B", "Seed-OSS-36B-Instruct", "Ling-flash-2.0", "待核", "未由作者逐段手工改写"]:
    ck("aiuse_contains:" + k, k in aiuse)

# cross-check numeric reconciliation result
res = json.load(io.open(os.path.join(ROOT, r"_src\round015_awcbc\retreat_r04\check_numbers_en_v4_1_HealthReports_result.json"), encoding="utf-8"))
ck("numbers_168_pass", res.get("checks_total") == 168 and res.get("checks_fail") == 0 and res.get("verdict") == "PASS", f"{res.get('checks_total')}/{res.get('checks_fail')}/{res.get('verdict')}")

failed = [c for c in checks if not c["pass"]]
out = {"checks_total": len(checks), "checks_pass": len(checks) - len(failed), "checks_fail": len(failed),
       "verdict": "PASS" if not failed else "FAIL", "failed": failed, "checks": checks,
       "logic_sha256": sha(LOGIC), "aiuse_sha256": sha(AIUSE), "manuscript_sha256": ms_sha}
with io.open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print(out["checks_total"], out["checks_pass"], out["checks_fail"], out["verdict"])
if failed:
    for c in failed:
        print("FAIL", c)
