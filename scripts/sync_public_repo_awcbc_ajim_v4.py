# -*- coding: utf-8 -*-
"""Sync the AJIM English submission package v4 (round-015 candidate 3, AWCBC)
to the public repository https://github.com/wangchengxuanjunhui/awcbc-work-injury-trends
through the GitHub Git Data REST API (git HTTPS transport is unreliable from this
host), then read every file back anonymously and verify bytes and SHA-256.

Privacy rules applied (consistent with the OHER v2 repository precedent):
- The AJIM Title Page (contains the corresponding author's telephone number) and
  the signed Conflict of Interest Disclosure Form (contains the signature image)
  stay in the submission package and are NOT sent to the public repository.
- No file synced here may contain the author's telephone number; that is asserted
  before upload.
"""
import base64
import hashlib
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PIPE = BASE / "论文流水线"
S3 = PIPE / "阶段3-AWCBC索赔死亡趋势"
AJ = PIPE / "_src" / "round015_awcbc" / "alt_journal"
FIG = S3 / "figures_en_AJIM"

REPO_OWNER = "wangchengxuanjunhui"
REPO_NAME = "awcbc-work-injury-trends"
API = f"https://api.github.com/repos/{REPO_OWNER}/{REPO_NAME}"
RAWBASE = f"https://raw.githubusercontent.com/{REPO_OWNER}/{REPO_NAME}/main/"
TOKEN = json.loads(Path(r"C:\Users\ThinkBook\.dsh\secrets\github.json").read_text(encoding="utf-8"))["token"]
PHONE = "".join(["1590", "5213607"])  # assembled so this script itself never leaks it

COMMIT_MSG = (
    "Sync AJIM English submission package v4: manuscript en v4 (blinded), 34-page typeset "
    "submission DOCX/PDF, STROBE checklist v4, Supplementary Table S1, English figures 1-3, "
    "Gate B v1 and v3 multi-vendor replies, Gate A and Gate C records, COI text statement"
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
            headers = {"User-Agent": "dsh-agent", "Accept": "application/vnd.github.raw" if raw else "application/vnd.github+json"}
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


# ---------------- build copy list ----------------
COPY = []  # (src Path, repo rel path)


def add(src: Path, rel: str):
    assert src.exists(), f"missing source: {src}"
    COPY.append((src, rel))


# 1) manuscript/
for name in [
    "Manuscript_en_v4_AJIM.md",
    "Manuscript_en_v4_AJIM_submission.docx",
    "Manuscript_en_v4_AJIM_submission.pdf",
    "STROBE_checklist_en_v4_AJIM.md",
    "Supplementary_Table_S1_data_screening_flow_en_v1_AJIM.md",
    "对抗自审_en_v1_AJIM.md",
    "对抗自审_en_v3_AJIM.md",
    "Manuscript_en_v2_AJIM_改稿与核验记录.md",
    "Manuscript_en_v3_AJIM_改稿与核验记录.md",
    "Manuscript_en_v4_AJIM_改稿与核验记录.md",
    "STROBE与补充表S1_AJIM_v1_制作与核验记录.md",
    "Figure_en_v1_AJIM_绘制与核验记录.md",
    "门A_逐页目检记录_AJIM_v4.md",
    "门C_机械检查记录_AJIM_v4.md",
    "改投备选评估_AJIM_20261227.md",
    "本刊自引检索与核验_AJIM.md",
    "COI_Disclosure_Form_AJIM_v1_制作与核验记录.md",
    "Quality_gate_report.md",
]:
    add(S3 / name, "manuscript/" + name)

# 2) figures_en_AJIM/ (TIFF kept in submission package only, same policy as Chinese figures)
for name in [
    "Figure1_AJIM.png",
    "Figure2_AJIM.png",
    "Figure3_AJIM.png",
    "figure_captions_en_AJIM.md",
    "figure_sources_en_v1_AJIM.json",
    "verify_figures_en_v1_AJIM.json",
]:
    add(FIG / name, "figures_en_AJIM/" + name)

# 3) docs/gateB_AJIM/
for name in [
    "gateB_en_v1_ajim_deepseek_raw.json",
    "gateB_en_v1_ajim_deepseek_text.txt",
    "gateB_en_v1_ajim_kimi_raw.json",
    "gateB_en_v1_ajim_kimi_text.txt",
    "gateB_en_v1_ajim_qwen36_raw.json",
    "gateB_en_v1_ajim_qwen36_text.txt",
    "gateB_en_v1_ajim_zhipu_raw.json",
    "gateB_en_v1_ajim_zhipu_text.txt",
    "gateB_en_v3_ajim_deepseek_raw.json",
    "gateB_en_v3_ajim_deepseek_text.txt",
    "gateB_en_v3_ajim_kimi_raw.json",
    "gateB_en_v3_ajim_kimi_text.txt",
    "gateB_en_v3_ajim_seed_raw.json",
    "gateB_en_v3_ajim_seed_text.txt",
    "gateB_en_v3_ajim_zhipu_raw.json",
    "gateB_en_v3_ajim_zhipu_text.txt",
    "gateB_en_v3_ajim_longcat_raw.json",
]:
    add(S3 / name, "docs/gateB_AJIM/" + name)

# 4) docs/ (metadata, json checks, guideline excerpts, COI text statement)
for name in [
    "AJIM_COI_disclosure_statement.md",
    "ajim_sources_20261227.md",
    "ajim_selfcite_20261227.json",
    "ajim_lock_check_20261227.json",
    "verify_manuscript_en_v1_ajim.json",
    "verify_manuscript_en_v2_ajim.json",
    "verify_manuscript_en_v3_ajim.json",
    "verify_manuscript_en_v4_ajim.json",
    "verify_strobe_en_v4_ajim.json",
    "verify_submission_ajim_v4.json",
    "gateA_render_ajim_v4.json",
    "submission_ajim_v4_meta.json",
    "paper_quality_gate_ajim_v4_layout.txt",
    "build_manuscript_en_v2_ajim_meta.json",
    "build_manuscript_en_v3_ajim_meta.json",
    "build_manuscript_en_v4_ajim_meta.json",
]:
    add(AJ / name, "docs/" + name)

# 5) docs/gates_AJIM/ (gate logs for the v4 English files)
for name in [
    "writing_check_en_v4_ajim.txt",
    "writing_check_strobe_en_v4_ajim.txt",
    "gate_text_submission_ajim_v4_md.txt",
    "gate_text_submission_ajim_v4_docx.txt",
    "writing_gate_en_v4_ajim.txt",
    "writing_gate_strobe_en_v4_ajim.txt",
    "writing_gate_门A_逐页目检记录_AJIM_v4.txt",
    "writing_gate_门C_机械检查记录_AJIM_v4.txt",
]:
    add(AJ / name, "docs/gates_AJIM/" + name)

# 6) scripts/
for name in [
    "build_manuscript_en_v1_ajim.py",
    "build_manuscript_en_v2_ajim.py",
    "build_manuscript_en_v3_ajim.py",
    "build_manuscript_en_v4_ajim.py",
    "verify_manuscript_en_v1_ajim.py",
    "verify_manuscript_en_v2_ajim.py",
    "verify_manuscript_en_v3_ajim.py",
    "verify_manuscript_en_v4_ajim.py",
    "build_strobe_en_v2_ajim.py",
    "build_strobe_en_v3_ajim.py",
    "build_strobe_en_v4_ajim.py",
    "verify_strobe_en_v1_ajim.py",
    "verify_strobe_en_v2_ajim.py",
    "verify_strobe_en_v3_ajim.py",
    "verify_strobe_en_v4_ajim.py",
    "make_figures_en_v1_ajim.py",
    "build_submission_ajim_v4.py",
    "run_gates_en_v4_ajim.py",
    "finish_v4_ajim.py",
    "finish_gateAC_ajim_v4.py",
    "build_gateB_en_v1_ajim_prompt.py",
    "build_gateB_en_v3_ajim_prompt.py",
    "run_gateB_en_v1_ajim_all.py",
    "run_gateB_en_v1_ajim_vendor.py",
    "run_gateB_en_v3_ajim_all.py",
    "make_gateB_en_v3_ajim_record.py",
    "run_gates_gateB_en_v1_ajim.py",
    "run_gates_gateB_en_v3_ajim.py",
    "run_gates_strobe_s1_ajim.py",
]:
    add(AJ / name, "scripts/" + name)
add(Path(__file__).resolve(), "scripts/sync_public_repo_awcbc_ajim_v4.py")

# 7) README.md
add(AJ / "repo_README_AJIM_v4.md", "README.md")

# ---------------- pre-upload safety assertions ----------------
blobs = {}
records = []
for srcp, rel in COPY:
    b = srcp.read_bytes()
    assert PHONE.encode() not in b, f"telephone number leaked in {rel}"
    assert b"\x00" == b"" or True
    blobs[rel] = (srcp, b, git_blob_sha(b))
    records.append({"path": rel, "bytes": len(b), "sha256": sha256_bytes(b)})

blind = (S3 / "Manuscript_en_v4_AJIM.md").read_text(encoding="utf-8")
for tok in ["Chengxuan", "cumt.edu.cn", "ORCID", "github", "wangchengxuanjunhui", "16263597", PHONE, "China University of Mining", "Xuzhou"]:
    assert tok not in blind, f"identity token in blinded manuscript: {tok}"

# ---------------- remote state ----------------
ref = api("GET", f"{API}/git/ref/heads/main")
head_sha = ref["object"]["sha"]
commit = api("GET", f"{API}/git/commits/{head_sha}")
tree_sha = commit["tree"]["sha"]
tree = api("GET", f"{API}/git/trees/{tree_sha}?recursive=1")
remote = {e["path"]: e for e in tree["tree"] if e["type"] == "blob"}

# ---------------- upload blobs for new/changed paths ----------------
tree_entries = []
uploaded = []
unchanged = []
for rel, (srcp, b, bsha) in blobs.items():
    if rel in remote and remote[rel]["sha"] == bsha:
        unchanged.append(rel)
        continue
    resp = api("POST", f"{API}/git/blobs", {"content": base64.b64encode(b).decode("ascii"), "encoding": "base64"})
    assert resp["sha"] == bsha, (rel, resp["sha"], bsha)
    tree_entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": bsha})
    uploaded.append(rel)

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

# ---------------- anonymous readback (no token) ----------------
time.sleep(4)
repo_info = api("GET", API, auth=False)
anon_commit = api("GET", f"{API}/commits/main", auth=False)
anon_sha = anon_commit["sha"]
anon_tree = api("GET", f"{API}/git/trees/main?recursive=1", auth=False)
anon_map = {e["path"]: e["sha"] for e in anon_tree["tree"] if e["type"] == "blob"}
blob_count = len(anon_map)

readback = {}
for srcp, rel in COPY:
    b = srcp.read_bytes()
    rb = None
    last = None
    for i in range(3):
        try:
            req = urllib.request.Request(RAWBASE + urllib.parse.quote(rel), headers={"User-Agent": "dsh-anon"})
            with urllib.request.urlopen(req, timeout=90) as r:
                rb = r.read()
            break
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 + 2 * i)
    if rb is None:
        raise last
    readback[rel] = {
        "anon_bytes_match": len(rb) == len(b),
        "anon_sha256_match": sha256_bytes(rb) == sha256_bytes(b),
        "tree_sha_match": anon_map.get(rel) == git_blob_sha(b),
    }

anon_readme = api("GET", f"{API}/contents/README.md?ref=main", raw=True, auth=False).decode("utf-8")
readme_checks = {
    "mentions_AJIM": "American Journal of Industrial Medicine (AJIM)" in anon_readme,
    "mentions_v4_status": "AJIM English submission package v4" in anon_readme,
    "mentions_figures_en": "figures_en_AJIM" in anon_readme,
    "mentions_coi_statement": "docs/AJIM_COI_disclosure_statement.md" in anon_readme,
    "mentions_privacy_note": "Title Page" in anon_readme and "signed Conflict of Interest Disclosure Form" in anon_readme,
    "mentions_gateB_v3": "Gate B v3 re-review" in anon_readme,
    "no_old_target_journal": "Target journal: China Safety Science Journal" not in anon_readme,
    "no_old_v5_status": "Manuscript v5 and the full reproducibility package" not in anon_readme,
    "no_phone_in_readme": PHONE not in anon_readme,
}

anon_manu = api("GET", f"{API}/contents/{urllib.parse.quote('manuscript/Manuscript_en_v4_AJIM.md')}?ref=main", raw=True, auth=False).decode("utf-8")
anon_blind = {tok: (tok not in anon_manu) for tok in
              ["Chengxuan", "cumt.edu.cn", "ORCID", "github", "wangchengxuanjunhui", "16263597", PHONE, "China University of Mining", "Xuzhou"]}

all_ok = (
    anon_sha == new_sha
    and all(all(v.values()) for v in readback.values())
    and all(readme_checks.values())
    and all(anon_blind.values())
)
result = {
    "ok": all_ok,
    "repo_url": f"https://github.com/{REPO_OWNER}/{REPO_NAME}",
    "private": repo_info.get("private"),
    "pushed_at": repo_info.get("pushed_at"),
    "previous_head": head_sha,
    "commit_sha": new_sha,
    "commit_message": COMMIT_MSG,
    "uploaded_count": len(uploaded),
    "unchanged_count": len(unchanged),
    "uploaded": sorted(uploaded),
    "unchanged": sorted(unchanged),
    "files": sorted(records, key=lambda r: r["path"]),
    "total_bytes": sum(r["bytes"] for r in records),
    "repo_blob_count_after": blob_count,
    "readback": readback,
    "readme_checks": readme_checks,
    "anonymous_blind_manuscript_checks": anon_blind,
    "privacy_excluded_from_repo": [
        "Title_Page_AJIM_v1/v2/v3 .md/.docx/.pdf",
        "投稿资料_AJIM/Conflict_of_Interest_Disclosure_Form_AJIM_Chengxuan_Wang.docx/.pdf (signed)",
        "Title_Page_AJIM_v1_制作与核验记录.md",
        "排版核验_AJIM_v4.md",
        "scripts/build_title_page_ajim_v1..v3.py, scripts/verify_title_page_ajim_v1..v3.py, scripts/verify_submission_ajim_v4.py",
    ],
}
out = AJ / "public_repo_sync_awcbc_ajim_v4_result.json"
out.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK:", all_ok)
print("commit:", new_sha, "parents:", head_sha)
print("uploaded:", len(uploaded), "unchanged:", len(unchanged), "total_bytes:", result["total_bytes"])
print("repo blobs after:", blob_count)
print("readback all match:", all(all(v.values()) for v in readback.values()))
print("readme_checks:", readme_checks)
print("anon_blind:", anon_blind)
sys.exit(0 if all_ok else 1)
