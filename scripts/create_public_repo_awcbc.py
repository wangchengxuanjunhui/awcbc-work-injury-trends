# -*- coding: utf-8 -*-
"""Create public GitHub repo for round-015 candidate 3 (AWCBC NWISP trends),
public, with initial README. Idempotent: if repo already exists, report and exit 0.
"""
import base64
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

OWNER = "wangchengxuanjunhui"
NAME = "awcbc-work-injury-trends"
TOKEN = json.loads(Path(r"C:\Users\ThinkBook\.dsh\secrets\github.json").read_text(encoding="utf-8"))["token"]
API = "https://api.github.com"
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round015_awcbc")


def req(method, path, body=None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    r = urllib.request.Request(API + path, data=data, method=method)
    r.add_header("Authorization", f"Bearer {TOKEN}")
    r.add_header("Accept", "application/vnd.github+json")
    r.add_header("User-Agent", "dsh-agent")
    if data is not None:
        r.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8") or "{}")


st, info = req("GET", f"/repos/{OWNER}/{NAME}")
if st == 200:
    print("EXISTS", info["html_url"], info["private"])
    out = {"repo_url": info["html_url"], "private": info["private"], "created": False, "readme_commit": ""}
    (SRC / "create_public_repo_awcbc.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    sys.exit(0)

st, info = req("POST", "/user/repos", {
    "name": NAME,
    "description": "Long-term trends, jurisdictional divergence and structural mismatch of accepted lost-time claims and accepted fatalities across 12 Canadian workers' compensation jurisdictions, AWCBC NWISP 1982-2025 (reproducibility archive)",
    "private": False,
    "has_issues": False,
    "has_wiki": False,
    "has_projects": False,
    "auto_init": False,
})
print("CREATE", st, info.get("html_url"), info.get("message"))
if st != 201:
    sys.exit(1)

readme = """# awcbc-work-injury-trends

Long-term trends, jurisdictional divergence and structural mismatch of accepted lost-time claims and accepted fatalities across 12 Canadian workers' compensation jurisdictions, based on the Association of Workers' Compensation Boards of Canada (AWCBC) National Work Injury, Disease and Fatality Statistics (NWISP) 2023-2025 annual report, its 2025 dimension workbooks, and the 2024 AWCBC Key Statistical Measures (KSM) cross-check.

- Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China (ORCID 0009-0002-9609-2968).
- Target journal: China Safety Science Journal (中国安全科学学报).
- Status: repository initialised; full reproducibility materials are being synchronised.
"""
st, res = req("PUT", f"/repos/{OWNER}/{NAME}/contents/README.md", {
    "message": "Initialise README",
    "content": base64.b64encode(readme.encode("utf-8")).decode("ascii"),
    "branch": "main",
})
print("README", st, res.get("commit", {}).get("sha", res.get("message")))
out = {
    "repo_url": f"https://github.com/{OWNER}/{NAME}",
    "private": False,
    "created": st == 201,
    "readme_commit": res.get("commit", {}).get("sha", ""),
}
(SRC / "create_public_repo_awcbc.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False))
