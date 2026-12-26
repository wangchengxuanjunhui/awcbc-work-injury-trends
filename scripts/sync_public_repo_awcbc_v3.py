# -*- coding: utf-8 -*-
"""把 round-015 候选 3（AWCBC NWISP 失时索赔与受理死亡）v3 全套素材同步到
公开仓库 https://github.com/wangchengxuanjunhui/awcbc-work-injury-trends 并回读验证。"""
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
S1 = PIPE / "阶段1-AWCBC索赔死亡趋势"
S2 = PIPE / "阶段2-AWCBC索赔死亡趋势"
S3 = PIPE / "阶段3-AWCBC索赔死亡趋势"
FIG = S3 / "figures"
SRC = PIPE / "_src" / "round015_awcbc"
LOCAL = SRC / "public_repo_awcbc"

REPO_OWNER = "wangchengxuanjunhui"
REPO_NAME = "awcbc-work-injury-trends"
REPO_URL = f"https://github.com/{REPO_OWNER}/{REPO_NAME}.git"
API = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}"
TOKEN = json.loads(Path(r"C:\Users\ThinkBook\.dsh\secrets\github.json").read_text(encoding="utf-8"))["token"]

COPY = []


def add(src: Path, rel: str):
    COPY.append((src, rel))


for name in [
    "Manuscript_zh_v3_中国安全科学学报.md",
    "STROBE清单_中文核对版.md",
    "Numbers_traceability.md",
    "补充材料_表S1_数据筛选流程.md",
    "Revision_notes_v3.md",
    "Quality_gate_report.md",
    "创新性评估.md",
    "目标刊推荐.md",
    "本刊自引检索与核验_中国安全科学学报.md",
    "对抗自审_zh_v1.md",
]:
    add(S3 / name, "manuscript/" + name)

for name in [
    "Figure1.png", "Figure1_source.csv",
    "Figure2.png", "Figure2_source.csv",
    "Figure3.png", "Figure3_source.csv",
    "figure_captions.md", "figure_sources.json", "verify_figures.json",
]:
    add(FIG / name, "figures/" + name)

for name in [
    "ltc_jurisdiction_year_panel.csv",
    "fatality_jurisdiction_year_panel.csv",
    "national_series_1982_2025.csv",
    "ksm_2024_crosswalk.csv",
    "structure_2025_long.csv",
    "results_stage2.json",
    "build_meta.json",
    "分析计划.md",
    "数据字典.md",
    "结果.md",
    "verify_stage2_result.json",
]:
    add(S2 / name, "data/" + name)
add(S1 / "stage1_awcbc_check.json", "data/stage1_awcbc_check.json")
add(S1 / "2026-12-26-AWCBC索赔死亡趋势-可行性与查新简报.md", "data/2026-12-26-AWCBC索赔死亡趋势-可行性与查新简报.md")
add(S3 / "bootstrap_v3_results.json", "data/bootstrap_v3_results.json")

add(SRC / "check_numbers_v03.json", "docs/check_numbers_v03.json")
for name in [
    "gateB_zh_v1_deepseek_text.txt", "gateB_zh_v1_zhipu_text.txt", "gateB_zh_v1_kimi_text.txt",
    "gateB_zh_v1_deepseek_raw.json", "gateB_zh_v1_zhipu_raw.json", "gateB_zh_v1_kimi_raw.json",
]:
    add(S3 / name, "docs/gateB/" + name)

for name in [
    "stage1_awcbc_check.py", "build_stage2_panel.py", "analysis_stage2.py", "verify_stage2.py",
    "make_figures_v1.py", "verify_figures_v1.py", "analysis_v3_ci.py",
    "build_manuscript_zh_v3.py", "check_numbers_v03.py", "run_gates_v3.py",
    "build_gateB_zh_v1_prompt.py", "run_gateB_zh_v1_vendor.py",
    "create_public_repo_awcbc.py", "sync_public_repo_awcbc_v3.py",
]:
    add(SRC / name, "scripts/" + name)

missing = [str(s) for s, _ in COPY if not s.exists()]
assert not missing, f"missing source files: {missing}"
rels = [rel for _, rel in COPY]
dups = [r for r in rels if rels.count(r) > 1]
assert not dups, f"duplicate dest: {set(dups)}"

README = """# awcbc-work-injury-trends

Long-term trends, jurisdictional divergence and structural mismatch of accepted lost-time claims and accepted fatalities across 12 Canadian workers' compensation jurisdictions, based on the Association of Workers' Compensation Boards of Canada (AWCBC) National Work Injury, Disease and Fatality Statistics (NWISP) 2023-2025 annual report, its 2025 age/event/industry/occupation workbooks, and the 2024 AWCBC Key Statistical Measures (KSM) cross-check.

- Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China (ORCID 0009-0002-9609-2968).
- Target journal: China Safety Science Journal (中国安全科学学报).
- Status: Manuscript v3 and the full reproducibility package have been synchronised. Gate B adversarial review v1 (three independent vendors: DeepSeek, Zhipu GLM, Kimi) established four P0, six P1 and six P2 items; v3 addresses all of them. Multi-vendor re-review of v3 is pending. Gate A and Gate C checks on the typeset journal version are pending.

## Repository contents

| Path | Content |
|---|---|
| `manuscript/` | Chinese submission manuscript v3, STROBE checklist (Chinese, 29/29 reported), numeric traceability document, supplementary Table S1 (data screening flow), v3 revision and verification record, quality gate report, innovation assessment, journal selection and scope alignment, journal self-citation verification, and Gate B adversarial review record v1 with three vendor replies |
| `figures/` | Main figures 1 to 3 (PNG, 600 dpi) with source CSVs, bilingual captions, source manifest and figure verification JSON |
| `data/` | Derived panels: lost-time claims 1982-2025 (528 rows), fatalities 1993-2025 (396 rows with 55 X cells), national series, 2024 KSM crosswalk, 2025 four-dimension structure (54 rows), `results_stage2.json`, Stage 2 analysis plan, data dictionary, results summary, Stage 2 verification JSON, Stage 1 feasibility check JSON and brief, and `bootstrap_v3_results.json` (moving-block bootstrap, Newey-West, Poisson intervals, 2025 endpoint check, flow counts) |
| `scripts/` | Stage 1 feasibility check, Stage 2 panel build, analysis and verification, figure generation, v3 interval and endpoint analysis, number reconciliation v3, manuscript v3 builder, gate runner, Gate B prompt builder and vendor runner, repository creation and this sync script |
| `docs/` | Number reconciliation JSON and Gate B v1 vendor raw/text replies |

Print-ready 600 dpi TIFF copies of the figures are kept in the submission package and omitted here to keep the repository small. The PNG files carry the same 600 dpi content.

## Data sources

- AWCBC, National Work Injury, Disease and Fatality Statistics 2023-2025 (Tables 1 and 22, PDF 569 pages; Table 1 on pages 24-25, Table 22 on pages 295-296).
- AWCBC, Lost-Time Claims and Fatalities 2025 workbooks by age, event, industry and occupation (four XLSX files).
- Tucker S, Keefe A. 2026 Report on Work Fatality and Injury Rates in Canada (2026-04-27), Table 2 (2024 KSM values, injury and occupational disease split), page 11 (40% under-reporting estimate), page 24 Table 10 (2024 lost-time injury rates per 100 FTE).

Only published aggregate statistics are used. No individual-level data are included.

## Key data rules

- 12 jurisdictions (NL, PE, NS, NB, QC, ON, MB, SK, AB, BC, NT/NU, YT); lost-time claims 1982-2025 (528 jurisdiction-year cells, 0 X cells, YT 0 in 1982-1990); fatalities 1993-2025 (396 cells, 55 X cells: PE 21, YT 25, NT/NU 9; X treated as missing, no imputation).
- Main national trend uses log-linear OLS; 95% CI uses pairwise moving-block bootstrap (block length 4 years, 10,000 resamples, seed 20261226) with Newey-West HAC (lag 3) as a cross-check.
- Count-ratio 95% CI uses Poisson log-normal approximation. Beta convergence uses jurisdiction-level bootstrap (10,000 resamples, seed 20261226).
- 14 sensitivity scenarios (10 lost-time claims and 4 fatalities), including 2024 KSM correction, neighbouring-year mean replacement for QC 2022 and ON 2024, and the 2023 endpoint; the 2025 published value is treated as provisional.
- 2024 NWISP exceeds KSM by 75,515 claims (ON and NL at 2.000 times plus Yukon 774); fatality difference 4 equals Yukon 2024 fatalities.
- 2025 structure shares are count shares, not standardised by employment or labour-force composition.
- STROBE checklist: 29 of 29 applicable subitems reported (5 not applicable with reasons); 13c closed by supplementary Table S1, 16a closed by bootstrap/Newey-West/Poisson intervals.

## Reproducibility note

The scripts were run in the author's local pipeline. They use absolute paths rooted at the local project directory and read inputs from the Stage 1 and Stage 2 directories; corresponding files are collected here under `data/`, `figures/` and `manuscript/`. Reported tables, figures and numbers match `data/results_stage2.json`, `data/bootstrap_v3_results.json` and the derived panels, as documented in `manuscript/Numbers_traceability.md` and `docs/check_numbers_v03.json` (93 checks, 93 PASS, 0 FAIL).
"""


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


def _onexc(func, path, exc):
    os.chmod(path, stat.S_IWRITE | stat.S_IREAD)
    func(path)


env_git = dict(os.environ)
env_git["GIT_TERMINAL_PROMPT"] = "0"
auth = base64.b64encode(("x-access-token:" + TOKEN).encode()).decode()
git_auth = ["-c", "credential.helper=", "-c", f"http.extraheader=Authorization: basic {auth}"]

if not (LOCAL / ".git").exists():
    if LOCAL.exists():
        shutil.rmtree(LOCAL, onexc=_onexc)
    rc, txt = run(["git"] + git_auth + ["clone", REPO_URL, str(LOCAL)], env=env_git)
    assert rc == 0, f"clone failed: {txt}"
rc, txt = run(["git", "fetch", "origin"], cwd=str(LOCAL), env=env_git)
assert rc == 0, f"fetch failed: {txt}"
rc, txt = run(["git", "reset", "--hard", "origin/main"], cwd=str(LOCAL), env=env_git)
assert rc == 0, f"reset failed: {txt}"
rc, txt = run(["git", "clean", "-fd"], cwd=str(LOCAL), env=env_git)
assert rc == 0, f"clean failed: {txt}"
for child in list(LOCAL.iterdir()):
    if child.name == ".git":
        continue
    if child.is_dir():
        shutil.rmtree(child, onexc=_onexc)
    else:
        os.chmod(child, stat.S_IWRITE | stat.S_IREAD)
        child.unlink()
rc, txt = run(["git", "config", "user.name", REPO_OWNER], cwd=str(LOCAL))
rc, txt = run(["git", "config", "user.email", "wcx15905213607@qq.com"], cwd=str(LOCAL))
rc, txt = run(["git", "config", "core.autocrlf", "false"], cwd=str(LOCAL))
assert rc == 0, txt

records = []
for src, rel in COPY:
    dst = LOCAL / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    h_src, h_dst = sha256(src), sha256(dst)
    assert h_src == h_dst, f"hash mismatch {rel}"
    records.append({"path": rel, "bytes": dst.stat().st_size, "sha256": h_dst})

(LOCAL / "README.md").write_text(README, encoding="utf-8", newline="\n")
records.append({"path": "README.md", "bytes": (LOCAL / "README.md").stat().st_size,
                "sha256": sha256(LOCAL / "README.md")})
records = sorted(records, key=lambda r: r["path"])

rc, txt = run(["git", "add", "-A"], cwd=str(LOCAL))
assert rc == 0, txt
msg = ("Sync v3 reproducibility package: manuscript v3, supplementary Table S1, "
       "bootstrap/interval results, figures with sources, derived data, scripts and Gate B v1 record")
rc, diff = run(["git", "diff", "--cached", "--quiet"], cwd=str(LOCAL))
if rc == 0:
    p = subprocess.run(["git", "log", "-1", "--pretty=%s"], cwd=str(LOCAL), capture_output=True)
    msg = p.stdout.decode("utf-8", "replace").strip()
else:
    rc, txt = run(["git", "commit", "-m", msg], cwd=str(LOCAL))
    assert rc == 0, f"commit failed: {txt}"
rc, head = run(["git", "rev-parse", "HEAD"], cwd=str(LOCAL))
HEAD_SHA = head.strip().splitlines()[-1].strip()
rc, txt = run(["git"] + git_auth + ["push", "origin", "main"], cwd=str(LOCAL), env=env_git)
assert rc == 0, f"push failed: {txt}"


def api_get(url, tries=4):
    last = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url)
            req.add_header("User-Agent", "dsh-agent")
            req.add_header("Accept", "application/vnd.github.raw")
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 + attempt * 2)
    raise last


def gh_json(url):
    req = urllib.request.Request(url)
    req.add_header("User-Agent", "dsh-agent")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


time.sleep(3)
info = gh_json(API)
branch_info = gh_json(API + f"/branches/{info['default_branch']}")
remote_head = branch_info["commit"]["sha"]
remote_head_matches = remote_head == HEAD_SHA
tree = gh_json(API + f"/git/trees/{info['default_branch']}?recursive=1")
remote = {it["path"]: it["sha"] for it in tree["tree"] if it["type"] == "blob"}

rc, ltree = run(["git", "ls-tree", "-r", "-z", "HEAD"], cwd=str(LOCAL))
assert rc == 0, ltree
local_tree = {}
for item in ltree.split("\0"):
    if not item.strip():
        continue
    meta, path = item.split("\t", 1)
    blob = meta.split()[2]
    local_tree[path] = blob

tree_match = local_tree == remote
missing_remote = sorted(set(local_tree) - set(remote))
extra_remote = sorted(set(remote) - set(local_tree))
diff_sha = sorted(p for p in local_tree if p in remote and local_tree[p] != remote[p])


def raw_file(rel):
    c = gh_json(API + f"/contents/{urllib.parse.quote(rel)}?ref={info['default_branch']}")
    return base64.b64decode(c["content"])


readback = {}
for rel in ["README.md",
            "manuscript/Manuscript_zh_v3_中国安全科学学报.md",
            "manuscript/Numbers_traceability.md",
            "manuscript/STROBE清单_中文核对版.md",
            "manuscript/补充材料_表S1_数据筛选流程.md",
            "manuscript/Revision_notes_v3.md",
            "figures/figure_captions.md"]:
    raw = raw_file(rel)
    h_raw = hashlib.sha256(raw).hexdigest()
    h_loc = sha256(LOCAL / rel)
    readback[rel] = {"remote_sha256": h_raw, "local_sha256": h_loc, "match": h_raw == h_loc,
                     "remote_bytes": len(raw)}

blob_checks = {}
for rel in ["data/results_stage2.json",
            "data/bootstrap_v3_results.json",
            "figures/Figure1.png",
            "figures/Figure2.png",
            "figures/Figure3.png",
            "docs/check_numbers_v03.json"]:
    blob_sha = remote.get(rel)
    assert blob_sha, f"not in remote tree: {rel}"
    bl = gh_json(API + f"/git/blobs/{blob_sha}")
    b = base64.b64decode(bl["content"])
    blob_checks[rel] = {"remote_bytes": len(b), "local_bytes": (LOCAL / rel).stat().st_size,
                        "match": len(b) == (LOCAL / rel).stat().st_size,
                        "sha256_match": hashlib.sha256(b).hexdigest() == sha256(LOCAL / rel)}

readme_text = raw_file("README.md").decode("utf-8")
readme_checks = {
    "mentions_v3": "Manuscript v3" in readme_text,
    "mentions_sources": all(s in readme_text for s in ["Table 1", "Table 22", "Tucker S", "KSM"]),
    "lists_manuscript_dir": "`manuscript/`" in readme_text,
    "lists_figures_dir": "`figures/`" in readme_text,
    "lists_data_dir": "`data/`" in readme_text,
    "lists_scripts_dir": "`scripts/`" in readme_text,
    "lists_docs_dir": "`docs/`" in readme_text,
    "mentions_bootstrap_seed": "seed 20261226" in readme_text,
    "mentions_checks": "93 checks, 93 PASS, 0 FAIL" in readme_text,
    "mentions_flow": "supplementary Table S1" in readme_text,
}

result = {
    "ok": bool(remote_head_matches and tree_match and not missing_remote and not extra_remote and not diff_sha
               and all(v["match"] for v in readback.values())
               and all(readme_checks.values())
               and all(v["match"] and v["sha256_match"] for v in blob_checks.values())),
    "repo_url": f"https://github.com/{REPO_OWNER}/{REPO_NAME}",
    "branch": info["default_branch"],
    "pushed_at": info.get("pushed_at"),
    "remote_head": remote_head,
    "remote_head_matches": remote_head_matches,
    "commit_sha": HEAD_SHA,
    "commit_message": msg,
    "pushed_file_count": len(records),
    "total_bytes": sum(r["bytes"] for r in records),
    "files": records,
    "tree_match": tree_match,
    "missing_remote": missing_remote,
    "extra_remote": extra_remote,
    "diff_sha": diff_sha,
    "remote_file_count": len(remote),
    "readback": readback,
    "readme_checks": readme_checks,
    "blob_checks": blob_checks,
}
(SRC / "public_repo_sync_awcbc_v3_result.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK:", result["ok"])
print("commit:", HEAD_SHA)
print("pushed_at:", result["pushed_at"])
print("files:", result["pushed_file_count"], "bytes:", result["total_bytes"])
print("remote_file_count:", len(remote), "tree_match:", tree_match)
print("diff_sha:", diff_sha, "missing:", missing_remote, "extra:", extra_remote)
print("readback:", {k: v["match"] for k, v in readback.items()})
print("readme_checks:", readme_checks)
print("blob_checks:", {k: (v["match"], v["sha256_match"]) for k, v in blob_checks.items()})
sys.exit(0 if result["ok"] else 1)
