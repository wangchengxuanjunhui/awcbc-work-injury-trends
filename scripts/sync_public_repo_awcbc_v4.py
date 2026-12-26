# -*- coding: utf-8 -*-
"""把 round-015 候选 3（AWCBC NWISP 失时索赔与受理死亡）v4 素材同步到
公开仓库 https://github.com/wangchengxuanjunhui/awcbc-work-injury-trends 并回读验证。
保留 v1/v2 既有内容不变，新增 v4 稿件、v4 修订记录、Gate B v3 多厂商复评记录与
check_numbers_v04.json，README 更新为 v4 状态。"""
import base64
import hashlib
import json
import os
import shutil
import stat
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = BASE / "论文流水线"
S3 = PIPE / "阶段3-AWCBC索赔死亡趋势"
SRC = PIPE / "_src" / "round015_awcbc"
LOCAL = SRC / "public_repo_awcbc"

REPO_OWNER = "wangchengxuanjunhui"
REPO_NAME = "awcbc-work-injury-trends"
REPO_URL = f"https://github.com/{REPO_OWNER}/{REPO_NAME}.git"
API = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}"
TOKEN = json.loads(Path(r"C:\Users\ThinkBook\.dsh\secrets\github.json").read_text(encoding="utf-8"))["token"]


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run(cmd, cwd=None, env=None):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, env=env)
    out = (p.stdout or b"") + (p.stderr or b"")
    try:
        txt = out.decode("utf-8")
    except UnicodeDecodeError:
        txt = out.decode("gbk", errors="replace")
    return p.returncode, txt


env_git = dict(os.environ)
env_git["GIT_TERMINAL_PROMPT"] = "0"
auth = base64.b64encode(("x-access-token:" + TOKEN).encode()).decode()
git_auth = ["-c", "credential.helper=", "-c", f"http.extraheader=Authorization: basic {auth}"]

if not (LOCAL / ".git").exists():
    if LOCAL.exists():
        shutil.rmtree(LOCAL, ignore_errors=True)
    rc, txt = run(["git"] + git_auth + ["clone", REPO_URL, str(LOCAL)], env=env_git)
    assert rc == 0, f"clone failed: {txt}"
rc, txt = run(["git", "fetch", "origin"], cwd=str(LOCAL), env=env_git)
assert rc == 0, f"fetch failed: {txt}"
rc, txt = run(["git", "reset", "--hard", "origin/main"], cwd=str(LOCAL), env=env_git)
assert rc == 0, f"reset failed: {txt}"
rc, txt = run(["git", "clean", "-fd"], cwd=str(LOCAL), env=env_git)
assert rc == 0, f"clean failed: {txt}"

# 1. remove superseded v3 manuscript / revnotes from the current tree (kept in git history)
for stale in ["manuscript/Manuscript_zh_v3_中国安全科学学报.md", "manuscript/Revision_notes_v3.md"]:
    p = LOCAL / stale
    if p.exists():
        p.unlink()

# 2. copy v4 materials
COPY = [
    (S3 / "Manuscript_zh_v4_中国安全科学学报.md", "manuscript/Manuscript_zh_v4_中国安全科学学报.md"),
    (S3 / "Revision_notes_v4.md", "manuscript/Revision_notes_v4.md"),
    (S3 / "Numbers_traceability.md", "manuscript/Numbers_traceability.md"),
    (S3 / "STROBE清单_中文核对版.md", "manuscript/STROBE清单_中文核对版.md"),
    (S3 / "Quality_gate_report.md", "manuscript/Quality_gate_report.md"),
    (S3 / "对抗自审_zh_v3.md", "manuscript/对抗自审_zh_v3.md"),
    (SRC / "check_numbers_v04.json", "docs/check_numbers_v04.json"),
    (S3 / "gateB_zh_v3_deepseek_text.txt", "docs/gateB/gateB_zh_v3_deepseek_text.txt"),
    (S3 / "gateB_zh_v3_deepseek_raw.json", "docs/gateB/gateB_zh_v3_deepseek_raw.json"),
    (S3 / "gateB_zh_v3_qwen36_text.txt", "docs/gateB/gateB_zh_v3_qwen36_text.txt"),
    (S3 / "gateB_zh_v3_qwen36_raw.json", "docs/gateB/gateB_zh_v3_qwen36_raw.json"),
    (S3 / "gateB_zh_v3_zhipu_text.txt", "docs/gateB/gateB_zh_v3_zhipu_text.txt"),
    (S3 / "gateB_zh_v3_zhipu_raw.json", "docs/gateB/gateB_zh_v3_zhipu_raw.json"),
    (SRC / "build_manuscript_zh_v4.py", "scripts/build_manuscript_zh_v4.py"),
    (SRC / "check_numbers_v04.py", "scripts/check_numbers_v04.py"),
    (SRC / "run_gates_v4.py", "scripts/run_gates_v4.py"),
    (SRC / "sync_public_repo_awcbc_v4.py", "scripts/sync_public_repo_awcbc_v4.py"),
]
records = []
for srcp, rel in COPY:
    assert srcp.exists(), f"missing {srcp}"
    dst = LOCAL / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(srcp, dst)
    assert sha256(srcp) == sha256(dst)
    records.append({"path": rel, "bytes": dst.stat().st_size, "sha256": sha256(dst)})

# 3. README targeted update v3 -> v4
readme_p = LOCAL / "README.md"
readme = readme_p.read_text(encoding="utf-8")
repl = [
    (
        "- Status: Manuscript v3 and the full reproducibility package have been synchronised. Gate B adversarial review v1 (three independent vendors: DeepSeek, Zhipu GLM, Kimi) established four P0, six P1 and six P2 items; v3 addresses all of them. Multi-vendor re-review of v3 is pending. Gate A and Gate C checks on the typeset journal version are pending.",
        "- Status: Manuscript v4 and the full reproducibility package have been synchronised. Gate B adversarial review v1 (three independent vendors: DeepSeek, Zhipu GLM, Kimi) established four P0, six P1 and six P2 items, addressed in v3. Gate B v3 re-review (DeepSeek, Qwen3.6-27B, Zhipu glm-4-flash) confirmed all four P0 cleared and ruled the remaining P1 items into v4. v4 renames the per-10,000 measure as a same-year fatality-to-claim count ratio with numerator-denominator non-congruence stated, adds the bootstrap CI-crosses-zero caveat to the Chinese abstract, labels sigma-with-YT as an unbalanced sample, adds the Quebec/Alberta 89.62% decomposition of the national fatality rise, and compresses abstracts to 405 Chinese characters and 299 English words. Multi-vendor re-review of v4, Gate A and Gate C checks on the typeset journal version are pending.",
    ),
    (
        "| `manuscript/` | Chinese submission manuscript v3, STROBE checklist (Chinese, 29/29 reported), numeric traceability document, supplementary Table S1 (data screening flow), v3 revision and verification record, quality gate report, innovation assessment, journal selection and scope alignment, journal self-citation verification, and Gate B adversarial review record v1 with three vendor replies |",
        "| `manuscript/` | Chinese submission manuscript v4, STROBE checklist (Chinese, 29/29 reported), numeric traceability document, supplementary Table S1 (data screening flow), v4 revision and verification record, quality gate report, innovation assessment, journal selection and scope alignment, journal self-citation verification, Gate B adversarial review record v1 with three vendor replies, and Gate B v3 multi-vendor re-review record |",
    ),
    (
        "v3 interval and endpoint analysis, number reconciliation v3, manuscript v3 builder, gate runner, Gate B prompt builder and vendor runner, repository creation and this sync script",
        "v3 interval and endpoint analysis, number reconciliation v3 and v4, manuscript v3 and v4 builders, gate runners, Gate B prompt builder and vendor runner, repository creation and sync scripts",
    ),
    (
        "| `docs/` | Number reconciliation JSON and Gate B v1 vendor raw/text replies |",
        "| `docs/` | Number reconciliation JSON (v3 93 checks, v4 97 checks) and Gate B v1 and v3 vendor raw/text replies |",
    ),
    (
        "- Count-ratio 95% CI uses Poisson log-normal approximation. Beta convergence uses jurisdiction-level bootstrap (10,000 resamples, seed 20261226).",
        "- Count-ratio 95% CI uses Poisson log-normal approximation. The ratio's numerator (accepted fatalities in a year) and denominator (accepted lost-time claims in the same year) are not the same claims; the ratio is an administrative count ratio, not a case-fatality probability or a rate per 100,000 workers. Beta convergence uses jurisdiction-level bootstrap (10,000 resamples, seed 20261226). Sigma with Yukon is an unbalanced sample (11 jurisdictions 1982-1990, 12 from 1991) and is reported only as a sensitivity; the 11-jurisdiction balanced series excluding Yukon is the main reference.",
    ),
    (
        "as documented in `manuscript/Numbers_traceability.md` and `docs/check_numbers_v03.json` (93 checks, 93 PASS, 0 FAIL).",
        "as documented in `manuscript/Numbers_traceability.md` and `docs/check_numbers_v04.json` (97 checks, 97 PASS, 0 FAIL).",
    ),
]
for old, new in repl:
    if new in readme and old not in readme:
        continue
    assert readme.count(old) == 1, old[:80]
    readme = readme.replace(old, new)
readme_p.write_text(readme, encoding="utf-8", newline="\n")
records.append({"path": "README.md", "bytes": readme_p.stat().st_size, "sha256": sha256(readme_p)})
records = sorted(records, key=lambda r: r["path"])

# 4. commit and push
rc, txt = run(["git", "config", "user.name", REPO_OWNER], cwd=str(LOCAL))
rc, txt = run(["git", "config", "user.email", "wcx15905213607@qq.com"], cwd=str(LOCAL))
rc, txt = run(["git", "config", "core.autocrlf", "false"], cwd=str(LOCAL))
assert rc == 0, txt
rc, txt = run(["git", "add", "-A"], cwd=str(LOCAL))
assert rc == 0, txt
msg = ("Sync manuscript v4: Gate B v3 P1 fixes (count-ratio naming, abstract CI caveat, "
       "unbalanced sigma label, QC/AB decomposition), compressed abstracts, 97-check reconciliation")
rc_chg, txt = run(["git", "diff", "--cached", "--quiet"], cwd=str(LOCAL))
if rc_chg == 0:
    p = subprocess.run(["git", "log", "-1", "--pretty=%s"], cwd=str(LOCAL), capture_output=True)
    msg = p.stdout.decode("utf-8", "replace").strip()
else:
    rc, txt = run(["git", "commit", "-m", msg], cwd=str(LOCAL))
    assert rc == 0, f"commit failed: {txt}"
    rc, txt = run(["git"] + git_auth + ["push", "origin", "main"], cwd=str(LOCAL), env=env_git)
    assert rc == 0, f"push failed: {txt}"
rc, head = run(["git", "rev-parse", "HEAD"], cwd=str(LOCAL))
HEAD_SHA = head.strip().splitlines()[-1].strip()


def api_get_raw(path, tries=3):
    url = f"{API}/contents/{urllib.parse.quote(path)}?ref=main"
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": "dsh-agent",
                "Accept": "application/vnd.github.raw",
                "Authorization": f"Bearer {TOKEN}",
            })
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 + i * 2)
    raise last


time.sleep(3)
# 5. readback verify every copied file plus README against local bytes
readback = {}
for srcp, rel in COPY:
    b = api_get_raw(rel)
    h = hashlib.sha256(b).hexdigest()
    readback[rel] = {
        "bytes_match": len(b) == srcp.stat().st_size,
        "sha256_match": h == sha256(srcp),
    }
rb = api_get_raw("README.md").decode("utf-8")
readme_checks = {
    "mentions_v4": "Manuscript v4" in rb,
    "mentions_gateB_v3": "Gate B v3 re-review" in rb,
    "mentions_97_checks": "97 checks, 97 PASS, 0 FAIL" in rb,
    "mentions_count_ratio_noncongruence": "not the same claims" in rb,
    "mentions_sigma_unbalanced": "unbalanced sample" in rb,
    "no_v3_manuscript_row": "submission manuscript v3" not in rb,
}
info = json.loads(urllib.request.urlopen(
    urllib.request.Request(API, headers={"User-Agent": "dsh-agent", "Authorization": f"Bearer {TOKEN}"}),
    timeout=60).read().decode("utf-8"))
ok = all(v["bytes_match"] and v["sha256_match"] for v in readback.values()) and all(readme_checks.values())
result = {
    "ok": ok,
    "repo_url": f"https://github.com/{REPO_OWNER}/{REPO_NAME}",
    "commit_sha": HEAD_SHA,
    "commit_message": msg,
    "pushed_file_count": len(records),
    "total_bytes": sum(r["bytes"] for r in records),
    "files": records,
    "readback": readback,
    "readme_checks": readme_checks,
    "pushed_at": info.get("pushed_at"),
}
(SRC / "public_repo_sync_awcbc_v4_result.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK:", ok, "commit:", HEAD_SHA, "files:", len(records), "bytes:", result["total_bytes"])
print("readback all match:", all(all(v.values()) for v in readback.values()))
print("readme_checks:", readme_checks)
sys.exit(0 if ok else 1)
