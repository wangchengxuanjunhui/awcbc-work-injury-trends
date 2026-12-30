# -*- coding: utf-8 -*-
"""Launch the Gate B first-round calls for the rejection-handling lane R-04
(AWCBC NWISP measurement audit, Health Reports Manuscript_en_v3_HealthReports.md)
in parallel across five different vendors:
- deepseek (DeepSeek deepseek-v4-pro; main adversarial + verification)
- kimi     (Moonshot Kimi-K2.6 via SiliconFlow; independent adversarial)
- glmsf    (Zhipu GLM-5.3 via SiliconFlow; verification + adversarial)
- qwen     (Alibaba Qwen3.6-35B-A3B via SiliconFlow; independent adversarial)
- ling     (inclusionAI Ling-flash-2.0 via SiliconFlow; quick verification)
"""
import subprocess
import sys
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round015_awcbc\retreat_r04")
RUN = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round010_wrkenv\run_gateB_en_v1_JOSE_vendor.py")
SPECS = [
    ("deepseek", "deepseek", "deepseek-v4-pro", "gateB_en_v3_HealthReports_prompt_deepseek.txt",
     "gateB_en_v3_HealthReports_deepseek_raw.json", 32000, 2400),
    ("kimi", "siliconflow", "Pro/moonshotai/Kimi-K2.6", "gateB_en_v3_HealthReports_prompt_kimi.txt",
     "gateB_en_v3_HealthReports_kimi_raw.json", 16000, 1800),
    ("glmsf", "siliconflow", "zai-org/GLM-5.3", "gateB_en_v3_HealthReports_prompt_glmsf.txt",
     "gateB_en_v3_HealthReports_glmsf_raw.json", 32000, 2400),
    ("qwen", "siliconflow", "Qwen/Qwen3.6-35B-A3B", "gateB_en_v3_HealthReports_prompt_qwen.txt",
     "gateB_en_v3_HealthReports_qwen_raw.json", 16000, 1200),
    ("ling", "siliconflow", "inclusionAI/Ling-flash-2.0", "gateB_en_v3_HealthReports_prompt_ling.txt",
     "gateB_en_v3_HealthReports_ling_raw.json", 16000, 600),
]
procs = []
for key, prov, model, pf, out, mt, to in SPECS:
    log = open(SRC / ("gateB_en_v3_HealthReports_%s_run.log" % key), "w", encoding="utf-8")
    p = subprocess.Popen(
        [sys.executable, str(RUN), prov, model,
         str(STAGE3 / pf), str(STAGE3 / out), str(mt), str(to), "0.2"],
        stdout=log, stderr=subprocess.STDOUT, cwd=str(STAGE3))
    procs.append((key, p, log))
    print("started", key, prov, model, flush=True)
for key, p, log in procs:
    rc = p.wait()
    log.close()
    print("done", key, "rc", rc, flush=True)
print("ALL DONE", flush=True)
