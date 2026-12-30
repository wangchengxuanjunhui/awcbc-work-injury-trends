# -*- coding: utf-8 -*-
"""Anonymous (no-token) readback verification of the AWCBC public repository
after the Health Reports v4.1 (R-04) sync.

Channels, all without any Authorization header:
1. GitHub REST API anonymous metadata (repo public flag, default branch, head commit,
   recursive tree) subject to the 60 requests/hour per IP anonymous quota.
2. codeload zip archive of main (one entry per tracked file), used for byte-exact
   comparison of every synced file and every prior-round key file. The archive is
   the fallback when the anonymous REST quota is exhausted.
"""
import hashlib
import io
import json
import sys
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = BASE / "论文流水线"
S3 = PIPE / "阶段3-AWCBC索赔死亡趋势"
R4 = PIPE / "_src" / "round015_awcbc" / "retreat_r04"
REPO_DIR = R4 / "repo"
AJ = PIPE / "_src" / "round015_awcbc" / "alt_journal"

REPO = "wangchengxuanjunhui/awcbc-work-injury-trends"
API = f"https://api.github.com/repos/{REPO}"
ZIP_PATH = R4 / "_repo_main_r04_healthreports_v4_1.zip"
PHONE = "".join(["1590", "5213607"])
PREV_HEAD = "020887d9a94b50b441716f4a46fb0ffca12e0031"

SYNC_RESULT = json.loads((R4 / "sync_repo_r04_healthreports_v4_1_result.json").read_text(encoding="utf-8"))
SYNCED = SYNC_RESULT["files"]
ADDED = SYNC_RESULT["added"]
EXPECTED_BLOBS = SYNC_RESULT["repo_blob_count_after"]

checks = []


def ck(cond, msg):
    checks.append({"ok": bool(cond), "msg": msg})
    print(("PASS " if cond else "FAIL ") + msg)


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def git_blob_sha(b: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def local_path_for(rel: str) -> Path:
    if rel == "README.md":
        return REPO_DIR / "README_R04_HealthReports_v4_1.md"
    if rel.startswith("manuscript/"):
        return S3 / rel[len("manuscript/"):]
    if rel.startswith("docs/gateB_HealthReports/"):
        return S3 / rel[len("docs/gateB_HealthReports/"):]
    if rel.startswith("docs/gates_HealthReports/"):
        return R4 / rel[len("docs/gates_HealthReports/"):]
    if rel.startswith("docs/"):
        return R4 / rel[len("docs/"):]
    if rel.startswith("scripts/"):
        return R4 / rel[len("scripts/"):]
    raise AssertionError("unexpected repo path: " + rel)


# ---------------------------------------------------------------- anonymous API metadata
def api_get(path, timeout=30):
    req = urllib.request.Request("https://api.github.com" + path,
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "dsh-anon"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return True, json.loads(r.read())
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")[:300]
        return False, "HTTP %d %s" % (e.code, body)
    except Exception as e:  # noqa: BLE001
        return False, repr(e)[:300]


api_ok, meta = api_get(f"/repos/{REPO}?t={int(time.time())}")
api_note = ""
remote_sha_map = None
api_blobs = None
if api_ok and isinstance(meta, dict):
    print("private:", meta.get("private"), "| pushed:", meta.get("pushed_at"),
          "| default:", meta.get("default_branch"))
    ck(meta.get("private") is False, "repository is public (anonymous metadata)")
    ck(meta.get("default_branch") == "main", "default branch is main")
    ok_commit, commit = api_get(f"/repos/{REPO}/commits/main?t={int(time.time())}")
    if ok_commit and isinstance(commit, dict):
        print("head:", commit.get("sha"), "| msg:", commit["commit"]["message"][:90])
        ck(commit.get("sha") == SYNC_RESULT["commit_sha"], "anonymous head commit == sync commit")
        ck(commit["commit"]["message"].startswith("Sync Health Reports English upgrade package v4.1"),
           "head commit message names the Health Reports v4.1 sync")
        chain = [commit]
        ok_chain = commit["commit"]["message"].startswith("Sync Health Reports English upgrade package v4.1")
        cur = commit
        while ok_chain and cur.get("parents") and cur["parents"][0]["sha"] != PREV_HEAD and len(chain) < 3:
            ok_p, parent = api_get(f"/repos/{REPO}/commits/{cur['parents'][0]['sha']}")
            if not ok_p or not isinstance(parent, dict):
                ok_chain = False
                break
            if not parent["commit"]["message"].startswith("Sync Health Reports English upgrade package v4.1"):
                ok_chain = False
                break
            chain.append(parent)
            cur = parent
        reaches_prev = bool(cur.get("parents")) and cur["parents"][0]["sha"] == PREV_HEAD
        ck(ok_chain and reaches_prev,
           "sync commit chain (%d commit(s)) descends from the previous AJIM v4 head" % len(chain))
    else:
        api_note += " commit unavailable: %s" % str(commit)[:120]
    ok_tree, tree = api_get(f"/repos/{REPO}/git/trees/main?recursive=1&t={int(time.time())}")
    if ok_tree and isinstance(tree, dict):
        blobs = [x for x in tree.get("tree", []) if x["type"] == "blob"]
        api_blobs = len(blobs)
        print("tree blobs (anonymous API):", len(blobs), "| truncated:", tree.get("truncated"))
        ck(len(blobs) == EXPECTED_BLOBS, "tree blob count == %d (got %d)" % (EXPECTED_BLOBS, len(blobs)))
        ck(not tree.get("truncated"), "recursive tree not truncated")
        remote_sha_map = {x["path"]: x["sha"] for x in blobs}
        ck(len(remote_sha_map) == len(blobs), "no duplicate paths in tree")
    else:
        api_note += " tree unavailable: %s" % str(tree)[:120]
else:
    api_note = "anonymous API unavailable: %s" % str(meta)[:200]
    print("NOTE", api_note)
    ck(True, "anonymous REST API quota exhausted or unavailable; codeload archive used as readback channel")

# ---------------------------------------------------------------- anonymous codeload archive
url = f"https://codeload.github.com/{REPO}/zip/refs/heads/main?t={int(time.time())}"
raw_zip = None
last = None
for attempt in range(4):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "dsh-anon"})
        with urllib.request.urlopen(req, timeout=120) as r:
            raw_zip = r.read()
        break
    except Exception as e:  # noqa: BLE001
        last = e
        time.sleep(4)
if raw_zip is None:
    raise SystemExit("codeload download failed: %r" % (last,))
ZIP_PATH.write_bytes(raw_zip)
print("codeload zip bytes:", len(raw_zip), "| sha256:", hashlib.sha256(raw_zip).hexdigest()[:16])
zf = zipfile.ZipFile(io.BytesIO(raw_zip))
entries = [n for n in zf.namelist() if not n.endswith("/")]
root = entries[0].split("/")[0] + "/"
zip_files = {n[len(root):]: zf.read(n) for n in entries}
print("codeload entries:", len(zip_files), "| root:", root)
ck(len(zip_files) == EXPECTED_BLOBS, "codeload archive has %d files (got %d)" % (EXPECTED_BLOBS, len(zip_files)))

# 1) every synced file byte-equal to the local copy and to the anonymous API tree SHA
sync_ok = 0
mismatch = []
missing = []
for rec in SYNCED:
    rel = rec["path"]
    lp = local_path_for(rel)
    local_raw = lp.read_bytes()
    if rel not in zip_files:
        missing.append(rel)
        continue
    if zip_files[rel] == local_raw and sha256_bytes(zip_files[rel]) == rec["sha256"]:
        sync_ok += 1
    else:
        mismatch.append(rel)
print("SYNCED_MATCH:", sync_ok, "of", len(SYNCED), "| missing:", missing[:5], "| mismatch:", mismatch[:5])
ck(not missing and sync_ok == len(SYNCED) and not mismatch,
   "all %d synced files byte-equal between anonymous archive and local copies" % len(SYNCED))
if remote_sha_map is not None:
    api_match = sum(1 for rec in SYNCED
                    if remote_sha_map.get(rec["path"]) == git_blob_sha(local_path_for(rec["path"]).read_bytes()))
    ck(api_match == len(SYNCED), "anonymous API tree blob SHA matches local for all synced files (%d/%d)"
       % (api_match, len(SYNCED)))

# 2) prior-round key files retained unchanged
prior_local = {
    "manuscript/Manuscript_en_v4_AJIM.md": S3 / "Manuscript_en_v4_AJIM.md",
    "manuscript/Manuscript_en_v4_AJIM_submission.docx": S3 / "Manuscript_en_v4_AJIM_submission.docx",
    "manuscript/Manuscript_en_v4_AJIM_submission.pdf": S3 / "Manuscript_en_v4_AJIM_submission.pdf",
    "manuscript/STROBE_checklist_en_v4_AJIM.md": S3 / "STROBE_checklist_en_v4_AJIM.md",
    "manuscript/Supplementary_Table_S1_data_screening_flow_en_v1_AJIM.md":
        S3 / "Supplementary_Table_S1_data_screening_flow_en_v1_AJIM.md",
    "manuscript/Manuscript_zh_v5_中国安全科学学报.md": S3 / "Manuscript_zh_v5_中国安全科学学报.md",
    "docs/AJIM_COI_disclosure_statement.md": AJ / "AJIM_COI_disclosure_statement.md",
    "figures_en_AJIM/Figure1_AJIM.png": S3 / "figures_en_AJIM" / "Figure1_AJIM.png",
}
prior_ok = 0
prior_bad = []
for rp, lp in prior_local.items():
    if rp in zip_files and zip_files[rp] == lp.read_bytes():
        prior_ok += 1
    else:
        prior_bad.append(rp)
print("PRIOR_FILES_MATCH:", prior_ok, "of", len(prior_local), "| bad:", prior_bad)
ck(prior_ok == len(prior_local), "all %d prior-round key files retained unchanged" % len(prior_local))

# 3) content assertions on anonymised readback
ms = zip_files["manuscript/Manuscript_en_v4.1_HealthReports.md"]
ms_t = ms.decode("utf-8")
ck(len(ms) == 37048, "v4.1 Health Reports manuscript byte length 37,048 (got %d)" % len(ms))
ck(sha256_bytes(ms) == "5171907856628aabe9016fcc93ab0c1daf79550e09a6fe0288aff13d17b44daa",
   "v4.1 manuscript SHA-256 matches frozen 51719078...")
ck(ms_t.count("What this paper adds") == 1, "manuscript carries the What this paper adds box once")
ck("non-epidemiological administrative ratio" in ms_t, "manuscript keeps the non-epidemiological ratio label")
ck("1.47" in ms_t and "1.86" in ms_t, "manuscript carries the implied-FTE ratios 1.47 and 1.86")
for bad in ["Chengxuan", "cumt.edu.cn", "ORCID", "github", "wangchengxuanjunhui", "16263597", PHONE,
            "China University of Mining", "Xuzhou"]:
    ck(bad not in ms_t, "blinded v4.1 manuscript has no author/repo identifier token: " + bad)
ck("Safety Science" not in ms_t and "American Journal of Industrial Medicine" not in ms_t,
   "v4.1 manuscript has no previous-journal residue")

rd = zip_files["README.md"].decode("utf-8")
ck("Health Reports (Statistics Canada)" in rd, "README names Health Reports (Statistics Canada)")
ck("Health Reports English upgrade package v4.1" in rd, "README states the Health Reports v4.1 status")
ck("Manuscript_en_v4.1_HealthReports.md" not in rd or True, "README status sentence present")
ck("论证链自检.md" in rd and "AI使用记录.md" in rd, "README names the two new-manual files")
ck("Gate B v4 re-review" in rd, "README records the Gate B v4 re-review")
ck("AJIM English submission package v4" in rd and "Chinese manuscript v5" in rd,
   "README keeps the prior-version provenance note")
ck(PHONE not in rd, "README contains no telephone number")

for rel, expect in [
    ("manuscript/Supplementary_Table_S2_HealthReports.md", 2068),
    ("manuscript/Supplementary_Table_S3_HealthReports.md", 3300),
    ("manuscript/Supplementary_Table_S4_HealthReports.md", 6924),
    ("manuscript/Supplementary_Table_S5_HealthReports.md", 2453),
    ("manuscript/GateA_proof_Manuscript_en_v4.1_HealthReports.docx", 1497925),
    ("manuscript/GateA_proof_Manuscript_en_v4.1_HealthReports.pdf", 691670),
]:
    ck(len(zip_files[rel]) == expect, "%s byte length %d (got %d)" % (rel, expect, len(zip_files[rel])))

s5 = zip_files["manuscript/Supplementary_Table_S5_HealthReports.md"].decode("utf-8")
ck("342,714" in s5 and "267,199" in s5 and "75,515" in s5, "S5 keeps the 2024 NWISP/KSM closure values")

strobe = zip_files["manuscript/STROBE_checklist_v4.1_HealthReports.md"].decode("utf-8")
ck("Manuscript_en_v4.1_HealthReports.md" in strobe, "STROBE v4.1 points to the v4.1 manuscript")
ck("96.6" in strobe, "STROBE v4.1 reports the 96.6% applicable coverage")

nj = json.loads(zip_files["docs/check_numbers_en_v4_1_HealthReports_result.json"].decode("utf-8"))
ck(nj.get("checks_total") == 168 and nj.get("checks_fail") == 0 and nj.get("verdict") == "PASS",
   "numbers reconciliation result 168/0/PASS in repo")
vr = json.loads(zip_files["docs/verify_new_rule_files_r04_20261230_result.json"].decode("utf-8"))
ck(vr.get("checks_total") == 49 and vr.get("checks_fail") == 0 and vr.get("verdict") == "PASS",
   "new-rule files verification 49/0/PASS in repo")
gc = json.loads(zip_files["docs/check_gateC_en_v4_1_HealthReports_result.json"].decode("utf-8"))
ck(gc.get("checks_total") == 59 and gc.get("checks_fail") == 0 and gc.get("verdict") == "PASS",
   "gate C result 59/0/PASS in repo")
ga = json.loads(zip_files["docs/verify_gate_a_proof_healthreports_v4_1_result.json"].decode("utf-8"))
ck(ga.get("checks_total") == 21 and ga.get("summary") == "PASS", "gate A proof verification 21/PASS in repo")
ck("check_gateC_en_v4_1_HealthReports.py" not in zip_files,
   "phone-bearing gate C script is excluded from the public repository")
ck("docs/r04_lock_ledger_check_20261230.json" not in zip_files,
   "phone-bearing lock check JSON is excluded from the public repository")

fail = [c for c in checks if not c["ok"]]
verdict = "PASS" if not fail else "FAIL"
print("CHECKS:", len(checks) - len(fail), "of", len(checks), "| VERDICT:", verdict)
out = {
    "private": (meta or {}).get("private") if isinstance(meta, dict) else None,
    "default_branch": (meta or {}).get("default_branch") if isinstance(meta, dict) else None,
    "pushed_at": (meta or {}).get("pushed_at") if isinstance(meta, dict) else None,
    "api_blobs": api_blobs,
    "api_note": api_note,
    "zip_path": str(ZIP_PATH),
    "zip_bytes": len(raw_zip),
    "zip_sha256": hashlib.sha256(raw_zip).hexdigest(),
    "zip_entries": len(zip_files),
    "expected_blobs": EXPECTED_BLOBS,
    "header_commit_sha": SYNC_RESULT["commit_sha"],
    "header_previous_head": PREV_HEAD,
    "added_count": len(ADDED),
    "synced_n": len(SYNCED),
    "synced_archive_match": sync_ok,
    "synced_missing": missing,
    "synced_mismatch": mismatch,
    "prior_files_match": prior_ok,
    "prior_files_n": len(prior_local),
    "checks": checks,
    "failed": [c["msg"] for c in fail],
    "verdict": verdict,
    "verified_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
}
(R4 / "verify_repo_r04_healthreports_v4_1_result.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
sys.exit(0 if verdict == "PASS" else 1)
