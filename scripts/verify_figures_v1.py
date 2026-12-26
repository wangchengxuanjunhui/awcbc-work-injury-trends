import json, sys, io, hashlib
from pathlib import Path
from PIL import Image
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
base = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
ms = (base / "阶段3-AWCBC索赔死亡趋势" / "Manuscript_zh_v1_中国安全科学学报.md").read_text(encoding="utf-8")
caps = (base / "阶段3-AWCBC索赔死亡趋势" / "figures" / "figure_captions.md").read_text(encoding="utf-8")
caplines = [l for l in caps.splitlines() if l.startswith("**Figure")]
mslines = [l.strip() for l in ms.splitlines() if l.strip().startswith("**Figure")]
print("caption lines in caps:", len(caplines), "in manuscript:", len(mslines))
print("exact match:", caplines == mslines)
for a,b in zip(caplines, mslines):
    print(a == b, a[:40])
# check image metadata
fig = base / "阶段3-AWCBC索赔死亡趋势" / "figures"
for f in sorted(fig.iterdir()):
    print(f.name, f.stat().st_size)
# verify sha256 in figure_sources
meta = json.loads((fig/"figure_sources.json").read_text(encoding="utf-8"))
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
ok = True
for stem, d in meta["figures"].items():
    for kind in ("png","tif","source_csv"):
        p = fig / d[kind]["name"]
        good = sha(p) == d[kind]["sha256"] and p.stat().st_size == d[kind]["bytes"]
        ok = ok and good
        print(stem, kind, "hash_ok", good)
print("all hashes ok:", ok)
print("results sha in meta:", meta["results_sha256"][:16])
print("verify:", (fig/"verify_figures.json").read_text(encoding="utf-8")[:300])
