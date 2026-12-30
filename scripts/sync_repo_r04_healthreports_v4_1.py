# -*- coding: utf-8 -*-
"""Sync the Health Reports English upgrade package v4.1 (R-04, round-015 candidate 3,
AWCBC) to the public repository
https://github.com/wangchengxuanjunhui/awcbc-work-injury-trends

Transport: GitHub Git Data REST API (blobs -> tree -> commit -> ref), one commit,
then every file is read back anonymously (no token) and compared byte for byte.

Privacy rules applied (consistent with the AJIM v4 repository precedent):
- Title Page files, the signed Conflict of Interest Disclosure Form, and any local
  file whose text embeds the author's telephone number stay out of the public
  repository. No file synced here may contain the telephone number; that is
  asserted before upload.
- The Health Reports manuscript and supplementary tables are double-anonymised;
  the blinded manuscript is asserted to contain no author identity token.
"""
import base64
import hashlib
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = BASE / "论文流水线"
S3 = PIPE / "阶段3-AWCBC索赔死亡趋势"
R4 = PIPE / "_src" / "round015_awcbc" / "retreat_r04"
REPO_DIR = R4 / "repo"

REPO_OWNER = "wangchengxuanjunhui"
REPO_NAME = "awcbc-work-injury-trends"
API = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}"
RAWBASE = f"https://raw.githubusercontent.com/{REPO_OWNER}/{REPO_NAME}/main/"
TOKEN = json.loads(Path(r"C:\Users\ThinkBook\.dsh\secrets\github.json").read_text(encoding="utf-8"))["token"]
PHONE = "".join(["1590", "5213607"])
PREV_HEAD_EXPECTED = "020887d9a94b50b441716f4a46fb0ffca12e0031"

COMMIT_MSG = (
    "Sync Health Reports English upgrade package v4.1: manuscript en v4.1 (double-anonymised), "
    "Supplementary Tables S2-S5, STROBE checklist v4.1, Gate A proof DOCX/PDF and page record, "
    "Gate C record and gate logs, Gate B v3/v4 multi-vendor replies, reconciliation and revision "
    "records, argument-chain self-check and AI-use record"
)


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def git_blob_sha(b: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def api(method, url, payload=None, raw=False, tries=3, auth=True):
    last = None
    for i in range(tries):
        try:
            data = None if payload is None else json.dumps(payload).encode("utf-8")
            headers = {"User-Agent": "dsh-agent",
                       "Accept": "application/vnd.github.raw" if raw else "application/vnd.github+json"}
            if auth:
                headers["Authorization"] = f"Bearer {TOKEN}"
            if data is not None:
                headers["Content-Type"] = "application/json"
            req = urllib.request.Request(url, data=data, method=method, headers=headers)
            with urllib.request.urlopen(req, timeout=90) as r:
                body = r.read()
            if raw:
                return body
            return json.loads(body.decode("utf-8")) if body else {}
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 + 2 * i)
    raise last


# ---------------- build copy list (src Path, repo rel path) ----------------
COPY = []


def add(src: Path, rel: str):
    assert src.exists(), f"missing source: {src}"
    COPY.append((src, rel))


# 1) updated files at existing paths
add(REPO_DIR / "README_R04_HealthReports_v4_1.md", "README.md")
add(S3 / "Quality_gate_report.md", "manuscript/Quality_gate_report.md")
add(S3 / "创新性评估.md", "manuscript/创新性评估.md")

# 2) Health Reports manuscripts and records under manuscript/
for name in [
    "Manuscript_en_v1_HealthReports.md",
    "Manuscript_en_v2_HealthReports.md",
    "Manuscript_en_v3_HealthReports.md",
    "Manuscript_en_v4_HealthReports.md",
    "Manuscript_en_v4.1_HealthReports.md",
    "Supplementary_Table_S2_HealthReports.md",
    "Supplementary_Table_S3_HealthReports.md",
    "Supplementary_Table_S4_HealthReports.md",
    "Supplementary_Table_S5_HealthReports.md",
    "STROBE_checklist_v4.1_HealthReports.md",
    "数字对账_en_v4.1_HealthReports_2026-12-30.md",
    "门A_逐页目检记录_en_v4.1_HealthReports_2026-12-30.md",
    "门C_机械检查记录_en_v4.1_HealthReports_2026-12-30.md",
    "对抗自审_en_v3_HealthReports.md",
    "对抗自审_en_v4_HealthReports.md",
    "修订记录_en_v4_HealthReports_2026-12-30.md",
    "修订记录_en_v4.1_HealthReports_2026-12-30.md",
    "论证链自检.md",
    "AI使用记录.md",
    "目标刊推荐_改投_HealthReports_20261230.md",
    "退稿处理记录_R-04_20261230.md",
    "upgrade_U1_positioning_healthreports.md",
    "upgrade_U2_tables_references_healthreports.md",
    "upgrade_U3_external_validation.md",
    "GateA_proof_Manuscript_en_v4.1_HealthReports.docx",
    "GateA_proof_Manuscript_en_v4.1_HealthReports.pdf",
]:
    add(S3 / name, "manuscript/" + name)

# 3) docs/ (verification JSONs, metadata, self-citation and source notes)
for name in [
    "verify_en_v1_healthreports.json",
    "verify_en_v2_healthreports.json",
    "verify_en_v3_healthreports.json",
    "verify_en_v4_healthreports.json",
    "verify_en_v4_1_healthreports.json",
    "build_en_v4_healthreports_meta.json",
    "build_en_v4_1_healthreports_meta.json",
    "check_numbers_en_v4_1_HealthReports_result.json",
    "build_strobe_v4_1_healthreports_result.json",
    "verify_gate_a_proof_healthreports_v4_1_result.json",
    "gate_a_proof_healthreports_v4_1_meta.json",
    "check_gateC_en_v4_1_HealthReports_result.json",
    "verify_new_rule_files_r04_20261230_result.json",
    "health_reports_selfcite_20261230.json",
    "health_reports_sources_20261230.md",
    "upgrade_U3_external_validation.json",
]:
    add(R4 / name, "docs/" + name)

# 4) docs/gateB_HealthReports/ (valid vendor replies only; Kimi read-timeout attempt is
#    summarised in the meta JSON and not uploaded as an empty text file)
for name in [
    "gateB_en_v3_HealthReports_deepseek_raw.json", "gateB_en_v3_HealthReports_deepseek_text.txt",
    "gateB_en_v3_HealthReports_glmsf_raw.json", "gateB_en_v3_HealthReports_glmsf_text.txt",
    "gateB_en_v3_HealthReports_qwen_raw.json", "gateB_en_v3_HealthReports_qwen_text.txt",
    "gateB_en_v3_HealthReports_ling_raw.json", "gateB_en_v3_HealthReports_ling_text.txt",
    "gateB_en_v3_HealthReports_meta.json",
    "gateB_en_v4_HealthReports_deepseek_raw.json", "gateB_en_v4_HealthReports_deepseek_text.txt",
    "gateB_en_v4_HealthReports_glmsf_raw.json", "gateB_en_v4_HealthReports_glmsf_text.txt",
    "gateB_en_v4_HealthReports_qwen_raw.json", "gateB_en_v4_HealthReports_qwen_text.txt",
    "gateB_en_v4_HealthReports_seed_raw.json", "gateB_en_v4_HealthReports_seed_text.txt",
    "gateB_en_v4_HealthReports_meta.json",
]:
    add(S3 / name, "docs/gateB_HealthReports/" + name)

# 5) docs/gates_HealthReports/ (gate logs for the v4.1 files and records)
for name in [
    "writing_check_en_v4_1_gateC_manuscript.txt",
    "writing_check_en_v4_1_gateC_S2.txt",
    "writing_check_en_v4_1_gateC_S3.txt",
    "writing_check_en_v4_1_gateC_S4.txt",
    "writing_check_en_v4_1_gateC_S5.txt",
    "gate_text_en_v4_1_gateC_Manuscript_en_v4.1_HealthReports.md.txt",
    "gate_text_en_v4_1_gateC_Supplementary_Table_S2_HealthReports.md.txt",
    "gate_text_en_v4_1_gateC_Supplementary_Table_S3_HealthReports.md.txt",
    "gate_text_en_v4_1_gateC_Supplementary_Table_S4_HealthReports.md.txt",
    "gate_text_en_v4_1_gateC_Supplementary_Table_S5_HealthReports.md.txt",
    "writing_gate_en_v4_1_HealthReports_manuscript.txt",
    "writing_gate_en_v4_1_S2_HealthReports.txt",
    "writing_gate_en_v4_1_S3_HealthReports.txt",
    "writing_gate_en_v4_1_S4_HealthReports.txt",
    "writing_gate_en_v4_1_S5_HealthReports.txt",
    "writing_check_gateC_record_v4_1_healthreports.txt",
    "gate_text_gateC_record_v4_1_healthreports.txt",
    "writing_gate_gateC_record_v4_1_healthreports.txt",
    "writing_check_logic_v4_1_gateC.txt",
    "writing_check_aiuse_v4_1_gateC.txt",
    "writing_check_en_v4_1_numbers.txt",
    "gate_text_en_v4_1_numbers.txt",
    "writing_check_strobe_v4_1_healthreports.txt",
    "gate_text_strobe_v4_1_healthreports.txt",
    "writing_check_gateA_record_v4_1_healthreports.txt",
    "gate_text_gateA_record_v4_1_healthreports.txt",
    "writing_check_gateB_v4_healthreports.txt",
    "gate_text_gateB_v4_healthreports.txt",
    "writing_check_gateB_v3_healthreports.txt",
    "gate_text_gateB_v3_healthreports.txt",
    "writing_check_revision_v4_1.txt",
    "gate_text_revision_v4_1.txt",
    "writing_check_revision_v4.txt",
    "gate_text_revision_v4.txt",
    "writing_check_innovation_assessment.txt",
    "gate_text_innovation_assessment.txt",
    "paper_quality_gate_en_v4_1.txt",
]:
    add(R4 / name, "docs/gates_HealthReports/" + name)

# 6) scripts/
for name in [
    "build_en_v1_healthreports.py",
    "build_en_v2_healthreports.py",
    "build_en_v3_healthreports.py",
    "build_en_v4_healthreports.py",
    "build_en_v4_1_healthreports.py",
    "verify_en_v1_healthreports.py",
    "verify_en_v2_healthreports.py",
    "verify_en_v3_healthreports.py",
    "verify_en_v4_healthreports.py",
    "verify_en_v4_1_healthreports.py",
    "check_numbers_en_v3_HealthReports.py",
    "check_numbers_en_v4_HealthReports.py",
    "check_numbers_en_v4_1_HealthReports.py",
    "build_strobe_v3_healthreports.py",
    "build_strobe_v4_healthreports.py",
    "build_strobe_v4_1_healthreports.py",
    "build_gate_a_proof_healthreports_v4_1.py",
    "verify_gate_a_proof_healthreports_v4_1.py",
    "build_gateB_en_v3_HealthReports_prompt.py",
    "build_gateB_en_v4_HealthReports_prompt.py",
    "run_gateB_en_v3_HealthReports_all.py",
    "run_gateB_en_v4_HealthReports_all.py",
    "collect_gateB_en_v3_HealthReports_meta.py",
    "collect_gateB_en_v4_HealthReports_meta.py",
    "upgrade_U3_external_validation.py",
    "verify_new_rule_files_r04_20261230.py",
]:
    add(R4 / name, "scripts/" + name)
add(Path(__file__).resolve(), "scripts/sync_repo_r04_healthreports_v4_1.py")
add(R4 / "verify_repo_r04_healthreports_v4_1.py", "scripts/verify_repo_r04_healthreports_v4_1.py")

# ---------------- pre-upload safety assertions ----------------
blobs = {}
records = []
for srcp, rel in COPY:
    b = srcp.read_bytes()
    assert PHONE.encode() not in b, f"telephone number leaked in {rel}"
    blobs[rel] = (srcp, b, git_blob_sha(b))
    records.append({"path": rel, "bytes": len(b), "sha256": sha256_bytes(b)})

blind = (S3 / "Manuscript_en_v4.1_HealthReports.md").read_text(encoding="utf-8")
for tok in ["Chengxuan", "cumt.edu.cn", "ORCID", "github", "wangchengxuanjunhui", "16263597", PHONE,
            "China University of Mining", "Xuzhou"]:
    assert tok not in blind, f"identity token in blinded manuscript: {tok}"

# ---------------- remote state ----------------
ref = api("GET", f"{API}/git/ref/heads/main")
head_sha = ref["object"]["sha"]
print("remote head:", head_sha, "| expected:", PREV_HEAD_EXPECTED)
commit = api("GET", f"{API}/git/commits/{head_sha}")
tree_sha = commit["tree"]["sha"]
tree = api("GET", f"{API}/git/trees/{tree_sha}?recursive=1")
remote = {e["path"]: e for e in tree["tree"] if e["type"] == "blob"}
blob_count_before = len(remote)

resume = False
if head_sha == PREV_HEAD_EXPECTED:
    resume = False
else:
    cur = commit
    chain_len = 1
    while True:
        if not cur.get("message", "").startswith("Sync Health Reports English upgrade package v4.1"):
            break
        par = cur.get("parents", [])
        if not par:
            break
        if par[0]["sha"] == PREV_HEAD_EXPECTED:
            resume = True
            break
        if chain_len >= 3:
            break
        cur = api("GET", f"{API}/git/commits/{par[0]['sha']}")
        chain_len += 1
    if not resume:
        raise AssertionError("remote head differs from the recorded AJIM v4 head and is not our sync commit")
    print("resume mode: the v4.1 sync commit already exists; skipping unchanged files (%d commit(s) in chain)" % chain_len)

# ---------------- upload blobs for new/changed paths ----------------
tree_entries = []
uploaded = []
added = []
updated = []
unchanged = []
if resume:
    parent_commit = api("GET", f"{API}/git/commits/{PREV_HEAD_EXPECTED}")
    old_tree = api("GET", f"{API}/git/trees/{parent_commit['tree']['sha']}?recursive=1")
    old_remote = {e["path"]: e["sha"] for e in old_tree["tree"] if e["type"] == "blob"}
    blob_count_before = len(old_remote)
    new_sha = head_sha
    pending_entries = []
    for rel, (srcp, b, bsha) in blobs.items():
        old_sha = old_remote.get(rel)
        if remote.get(rel, {}).get("sha") == bsha:
            if old_sha == bsha:
                unchanged.append(rel)
            else:
                uploaded.append(rel)
                (updated if old_sha is not None else added).append(rel)
        else:
            resp = api("POST", f"{API}/git/blobs",
                       {"content": base64.b64encode(b).decode("ascii"), "encoding": "base64"})
            assert resp["sha"] == bsha, (rel, resp["sha"], bsha)
            pending_entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": bsha})
            uploaded.append(rel)
            (updated if old_sha is not None else added).append(rel)
    if pending_entries:
        new_tree = api("POST", f"{API}/git/trees", {"base_tree": tree_sha, "tree": pending_entries})
        now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        new_commit = api("POST", f"{API}/git/commits", {
            "message": COMMIT_MSG + " (follow-up: refresh updated files)",
            "tree": new_tree["sha"],
            "parents": [head_sha],
            "author": {"name": REPO_OWNER, "email": REPO_OWNER + "@users.noreply.github.com", "date": now},
            "committer": {"name": REPO_OWNER, "email": REPO_OWNER + "@users.noreply.github.com", "date": now},
        })
        new_sha = new_commit["sha"]
        api("PATCH", f"{API}/git/refs/heads/main", {"sha": new_sha, "force": False})
        for e in pending_entries:
            remote[e["path"]] = e
        print("follow-up commit uploaded", len(pending_entries), "changed file(s):", new_sha)
else:
    for rel, (srcp, b, bsha) in blobs.items():
        if rel in remote and remote[rel]["sha"] == bsha:
            unchanged.append(rel)
            continue
        resp = api("POST", f"{API}/git/blobs",
                   {"content": base64.b64encode(b).decode("ascii"), "encoding": "base64"})
        assert resp["sha"] == bsha, (rel, resp["sha"], bsha)
        tree_entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": bsha})
        uploaded.append(rel)
        (updated if rel in remote else added).append(rel)
    new_sha = head_sha
    if tree_entries:
        new_tree = api("POST", f"{API}/git/trees", {"base_tree": tree_sha, "tree": tree_entries})
        now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        new_commit = api("POST", f"{API}/git/commits", {
            "message": COMMIT_MSG,
            "tree": new_tree["sha"],
            "parents": [head_sha],
            "author": {"name": REPO_OWNER, "email": REPO_OWNER + "@users.noreply.github.com", "date": now},
            "committer": {"name": REPO_OWNER, "email": REPO_OWNER + "@users.noreply.github.com", "date": now},
        })
        new_sha = new_commit["sha"]
        api("PATCH", f"{API}/git/refs/heads/main", {"sha": new_sha, "force": False})
    else:
        print("nothing to upload")

# ---------------- anonymous readback (no token): codeload archive channel ----------------
# raw.githubusercontent.com is unreachable from this host (connection reset) and the
# anonymous REST quota is shared, so the public codeload archive of main is the
# byte-exact anonymous readback channel. One anonymous REST call still confirms
# the public metadata and the head commit.
time.sleep(6)
repo_info = api("GET", API, auth=False)
anon_commit = api("GET", f"{API}/commits/main?t={int(time.time())}", auth=False)
anon_sha = anon_commit["sha"]

zip_url = f"https://codeload.github.com/{REPO_OWNER}/{REPO_NAME}/zip/refs/heads/main?t={int(time.time())}"
import io
import zipfile


def fetch_archive():
    raw = None
    last = None
    for i in range(5):
        try:
            req = urllib.request.Request(zip_url, headers={"User-Agent": "dsh-anon", "Cache-Control": "no-cache"})
            with urllib.request.urlopen(req, timeout=180) as r:
                raw = r.read()
            break
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(3 + 2 * i)
    if raw is None:
        raise last
    z = zipfile.ZipFile(io.BytesIO(raw))
    ents = [n for n in z.namelist() if not n.endswith("/")]
    rt = ents[0].split("/")[0] + "/"
    return raw, {n[len(rt):]: z.read(n) for n in ents}


raw_zip, zip_files = fetch_archive()
for attempt in range(3):
    pre_ok = sum(1 for srcp, rel in COPY
                 if rel in zip_files and zip_files[rel] == srcp.read_bytes())
    if pre_ok == len(COPY):
        break
    print("archive not fully fresh yet (%d/%d), waiting and retrying" % (pre_ok, len(COPY)))
    time.sleep(12)
    raw_zip, zip_files = fetch_archive()
blob_count = len(zip_files)
print("codeload zip bytes:", len(raw_zip), "| entries:", len(zip_files))

readback = {}
for srcp, rel in COPY:
    b = srcp.read_bytes()
    rb = zip_files.get(rel)
    readback[rel] = {
        "anon_bytes_match": rb is not None and len(rb) == len(b),
        "anon_sha256_match": rb is not None and sha256_bytes(rb) == sha256_bytes(b),
        "tree_sha_match": rb is not None and git_blob_sha(rb) == git_blob_sha(b),
    }

anon_readme = zip_files["README.md"].decode("utf-8")
readme_checks = {
    "mentions_Health_Reports": "Health Reports (Statistics Canada)" in anon_readme,
    "mentions_v4_1_status": "Health Reports English upgrade package v4.1" in anon_readme,
    "mentions_analysis_chain_file": "论证链自检.md" in anon_readme,
    "mentions_ai_use_file": "AI使用记录.md" in anon_readme,
    "mentions_S2_S5": "Supplementary Tables S2 to S5" in anon_readme,
    "mentions_gateB_v4": "Gate B v4 re-review" in anon_readme,
    "mentions_privacy_note": "Title Page" in anon_readme and "signed Conflict of Interest Disclosure Form" in anon_readme,
    "keeps_AJIM_v4_prior_note": "AJIM English submission package v4" in anon_readme,
    "keeps_Chinese_v5_prior_note": "Chinese manuscript v5" in anon_readme,
    "no_old_AJIM_status": "the AJIM English submission package v4 and the full reproducibility materials have been synchronised" not in anon_readme,
    "no_phone_in_readme": PHONE not in anon_readme,
}

anon_manu = zip_files["manuscript/Manuscript_en_v4.1_HealthReports.md"].decode("utf-8")
anon_blind = {tok: (tok not in anon_manu) for tok in
              ["Chengxuan", "cumt.edu.cn", "ORCID", "github", "wangchengxuanjunhui", "16263597", PHONE,
               "China University of Mining", "Xuzhou"]}
anon_readme_blind = {tok: (tok not in anon_readme) for tok in [PHONE]}

all_ok = (
    anon_sha == new_sha
    and all(all(v.values()) for v in readback.values())
    and all(readme_checks.values())
    and all(anon_blind.values())
    and all(anon_readme_blind.values())
)
result = {
    "ok": all_ok,
    "repo_url": f"https://github.com/{REPO_OWNER}/{REPO_NAME}",
    "private": repo_info.get("private"),
    "pushed_at": repo_info.get("pushed_at"),
    "previous_head": PREV_HEAD_EXPECTED,
    "head_before_followup": head_sha if resume else None,
    "commit_sha": new_sha,
    "commit_message": COMMIT_MSG,
    "repo_blob_count_before": blob_count_before,
    "uploaded_count": len(uploaded),
    "added_count": len(added),
    "updated_count": len(updated),
    "unchanged_count": len(unchanged),
    "uploaded": sorted(uploaded),
    "added": sorted(added),
    "updated": sorted(updated),
    "unchanged": sorted(unchanged),
    "files": sorted(records, key=lambda r: r["path"]),
    "total_bytes": sum(r["bytes"] for r in records),
    "repo_blob_count_after": blob_count,
    "readback_channel": "codeload zip archive of main (anonymous, no token)",
    "readback_zip_bytes": len(raw_zip),
    "readback_zip_sha256": sha256_bytes(raw_zip),
    "resume_mode": resume,
    "readback": readback,
    "readme_checks": readme_checks,
    "anonymous_blind_manuscript_checks": anon_blind,
    "privacy_excluded_from_repo": [
        "Health Reports Title Page and the signed Conflict of Interest Disclosure Form",
        "Title_Page_AJIM_v1/v2/v3 .md/.docx/.pdf",
        "投稿资料_AJIM/Conflict_of_Interest_Disclosure_Form_AJIM_Chengxuan_Wang.docx/.pdf (signed)",
        "Title_Page_AJIM_v1_制作与核验记录.md",
        "排版核验_AJIM_v4.md",
        "scripts/build_title_page_ajim_v1..v3.py, scripts/verify_title_page_ajim_v1..v3.py, scripts/verify_submission_ajim_v4.py",
        "scripts/check_gateC_en_v4_1_HealthReports.py and docs/r04_lock_ledger_check_20261230.json (their assertion lists embed the author's telephone number)",
    ],
}
out = R4 / "sync_repo_r04_healthreports_v4_1_result.json"
out.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK:", all_ok)
print("commit:", new_sha, "| prior AJIM v4 head:", PREV_HEAD_EXPECTED)
print("uploaded:", len(uploaded), "added:", len(added), "updated:", len(updated), "unchanged:", len(unchanged),
      "total_bytes:", result["total_bytes"])
print("repo blobs:", blob_count_before, "->", blob_count)
print("readback all match:", all(all(v.values()) for v in readback.values()), "n=", len(readback))
print("readme_checks:", readme_checks)
print("anon_blind:", anon_blind)
sys.exit(0 if all_ok else 1)
