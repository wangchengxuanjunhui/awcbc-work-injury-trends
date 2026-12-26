# -*- coding: utf-8 -*-
"""round-015 候选 3（AWCBC NWISP）阶段 2 数据准备：只读阶段 1 _cache 原始文件，
生成阶段 2 派生面板 CSV 与 build_meta.json。

输入：阶段1-AWCBC索赔死亡趋势/_cache/ 下
  National-Work-Injury-Disease-and-Fatality-Statistics-2023-2025.pdf
  Lost-Time-Claims-and-Fatalities-2025-by-{Age,Event,Industry,Occupation}.xlsx
  2026ReportonWorkplaceFatalitiesandInjuriesApril27.pdf
输出：阶段2-AWCBC索赔死亡趋势/
  ltc_jurisdiction_year_panel.csv
  fatality_jurisdiction_year_panel.csv
  national_series_1982_2025.csv
  ksm_2024_crosswalk.csv
  structure_2025_long.csv
  build_meta.json
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

import pymupdf
import openpyxl

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S1 = ROOT / "阶段1-AWCBC索赔死亡趋势"
CACHE = S1 / "_cache"
S2 = ROOT / "阶段2-AWCBC索赔死亡趋势"
S2.mkdir(parents=True, exist_ok=True)

JURS = ["NL", "PE", "NS", "NB", "QC", "ON", "MB", "SK", "AB", "BC", "NT/NU", "YT"]
JUR_FULL = {
    "NL": "Newfoundland and Labrador",
    "PE": "Prince Edward Island",
    "NS": "Nova Scotia",
    "NB": "New Brunswick",
    "QC": "Quebec",
    "ON": "Ontario",
    "MB": "Manitoba",
    "SK": "Saskatchewan",
    "AB": "Alberta",
    "BC": "British Columbia",
    "NT/NU": "Northwest Territories and Nunavut",
    "YT": "Yukon",
}
TUCKER_NAME = {
    "Alberta": "AB",
    "British Columbia": "BC",
    "Manitoba": "MB",
    "New Brunswick": "NB",
    "Newfoundland and Labrador": "NL",
    "Nova Scotia": "NS",
    "NWT/Nunavut": "NT/NU",
    "Ontario": "ON",
    "Prince Edward Island": "PE",
    "Quebec": "QC",
    "Saskatchewan": "SK",
    "Yukon*": "YT",
}
DIMS = [
    ("age", "Lost-Time-Claims-and-Fatalities-2025-by-Age.xlsx"),
    ("event", "Lost-Time-Claims-and-Fatalities-2025-by-Event.xlsx"),
    ("industry", "Lost-Time-Claims-and-Fatalities-2025-by-Industry.xlsx"),
    ("occupation", "Lost-Time-Claims-and-Fatalities-2025-by-Occupation.xlsx"),
]


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_num(s):
    s = s.strip().replace(",", "")
    if re.fullmatch(r"\d+", s):
        return int(s)
    return None


def parse_table(doc, pages, n_jur=12):
    rows = {}
    for pi in pages:
        toks = [t.strip() for t in doc[pi].get_text().split("\n") if t.strip()]
        i = 0
        while i + 15 < len(toks):
            if re.fullmatch(r"(19|20)\d{2}", toks[i]):
                total = parse_num(toks[i + 1])
                if total is not None:
                    parsed = []
                    ok = True
                    for v in toks[i + 2 : i + 2 + n_jur]:
                        if v == "X":
                            parsed.append("X")
                        else:
                            n = parse_num(v)
                            if n is None:
                                ok = False
                                break
                            parsed.append(n)
                    if ok and len(parsed) == n_jur:
                        tot2 = parse_num(toks[i + 2 + n_jur])
                        yr2 = toks[i + 3 + n_jur]
                        if tot2 == total and yr2 == toks[i]:
                            year = int(toks[i])
                            if year in rows:
                                raise SystemExit(f"duplicate year {year} page {pi + 1}")
                            rows[year] = {"total": total, "vals": parsed}
                            i += 16
                            continue
            i += 1
    return rows


def parse_tucker_table2(pdf_path):
    """解析 Tucker 与 Keefe 2026 报告第 16 页 Table 2（2024 年 KSM 口径）。"""
    doc = pymupdf.open(pdf_path)
    lines = [l.strip() for l in doc[15].get_text().split("\n") if l.strip()]
    doc.close()
    out = {}
    idx = 0
    for name, code in TUCKER_NAME.items():
        # 找该辖区名所在行（从当前位置向后）
        pos = None
        for k in range(idx, len(lines)):
            if lines[k] == name:
                pos = k
                break
        if pos is None:
            raise SystemExit(f"tucker row not found: {name}")
        vals = []
        for t in lines[pos + 1 : pos + 4]:
            t2 = t.replace(",", "")
            vals.append(int(t2) if t2.isdigit() else None)
        out[code] = {
            "ltc": vals[0],
            "injury_fatalities": vals[1],
            "disease_fatalities": vals[2],
        }
        idx = pos + 4
    # Total 行
    total = None
    for k in range(idx, len(lines)):
        if lines[k] == "Total":
            total = lines[k + 1 : k + 4]
            break
    if total is None:
        raise SystemExit("tucker total row not found")
    total_vals = [int(t.replace(",", "")) if t.replace(",", "").isdigit() else None for t in total]
    return out, total_vals


def parse_structure_xlsx(path):
    """读一个 2025 维度工作簿，返回 {'ltc': {label: int|None}, 'fat': {...}, 'totals': {...}}"""
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    res = {}
    for sheet_key, sn in [("fat", "Accepted Fatalities"), ("ltc", "Accepted Lost Time Claims")]:
        ws = wb[sn]
        rows = list(ws.iter_rows(values_only=True))
        cats = {}
        total = None
        started = False
        for r in rows:
            if not r or len(r) < 3:
                continue
            if r[0] is None:
                continue
            label = str(r[0]).replace("\xa0", " ").strip()
            label = re.sub(r"\s+", " ", label)
            if not started:
                # 表头行：第一列为维度名（Age/Event/Industry/Occupation），第三列为 Total
                if r[2] is not None and str(r[2]).strip() == "Total" and label in (
                    "Age", "Event", "Industry", "Occupation",
                ):
                    started = True
                continue
            if label == "Total":
                tv = str(r[2]).replace(",", "").strip()
                total = int(tv) if tv.isdigit() else None
                continue
            if label == "" or label in ("Year",):
                continue
            if r[2] is None:
                continue
            raw = str(r[2]).replace(",", "").strip()
            if raw == "X":
                cats[label] = None  # 抑制（<=3）
            elif raw.isdigit():
                cats[label] = int(raw)
            else:
                continue
        res[sheet_key] = cats
        res.setdefault("totals", {})[sheet_key] = total
    wb.close()
    return res


def main():
    doc = pymupdf.open(CACHE / "National-Work-Injury-Disease-and-Fatality-Statistics-2023-2025.pdf")
    assert doc.page_count == 569, doc.page_count
    ltc = parse_table(doc, [23, 24])
    fat = parse_table(doc, [294, 295])
    doc.close()

    # ---------- 校验
    assert len(ltc) == 44 and min(ltc) == 1982 and max(ltc) == 2025, len(ltc)
    assert len(fat) == 33 and min(fat) == 1993 and max(fat) == 2025, len(fat)
    for y, r in ltc.items():
        assert all(isinstance(v, int) for v in r["vals"]), (y, r)
        assert sum(r["vals"]) == r["total"], (y, sum(r["vals"]), r["total"])
    fat_x_cells = 0
    for y, r in fat.items():
        vis = sum(v for v in r["vals"] if isinstance(v, int))
        nx = sum(1 for v in r["vals"] if v == "X")
        fat_x_cells += nx
        assert vis <= r["total"] <= vis + 3 * nx, (y, vis, r["total"], nx)
    assert fat_x_cells == 55, fat_x_cells

    # ---------- 长面板：失时索赔
    rows_ltc = []
    for y in range(1982, 2026):
        tot = ltc[y]["total"]
        for j, code in enumerate(JURS):
            v = ltc[y]["vals"][j]
            rows_ltc.append({
                "jurisdiction": code,
                "jurisdiction_full": JUR_FULL[code],
                "year": y,
                "lost_time_claims": v,
                "share_of_national_pct": round(v / tot * 100, 4),
            })
    with open(S2 / "ltc_jurisdiction_year_panel.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_ltc[0].keys()))
        w.writeheader()
        w.writerows(rows_ltc)

    # ---------- 长面板：受理死亡（X 记空 + suppressed 标记）
    rows_fat = []
    for y in range(1993, 2026):
        for j, code in enumerate(JURS):
            v = fat[y]["vals"][j]
            rows_fat.append({
                "jurisdiction": code,
                "jurisdiction_full": JUR_FULL[code],
                "year": y,
                "fatalities": "" if v == "X" else v,
                "suppressed_x": 1 if v == "X" else 0,
            })
    with open(S2 / "fatality_jurisdiction_year_panel.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_fat[0].keys()))
        w.writeheader()
        w.writerows(rows_fat)

    # ---------- 2024 KSM 交叉核对
    tucker, tucker_total = parse_tucker_table2(
        CACHE / "2026ReportonWorkplaceFatalitiesandInjuriesApril27.pdf"
    )
    assert tucker_total == [267199, 381, 661], tucker_total
    assert sum(v["ltc"] for v in tucker.values() if v["ltc"]) == 267199
    assert sum(v["injury_fatalities"] for v in tucker.values() if v["injury_fatalities"]) == 381
    assert sum(v["disease_fatalities"] for v in tucker.values() if v["disease_fatalities"]) == 661

    nwisp_fat_2024 = fat[2024]["vals"]
    rows_ksm = []
    for j, code in enumerate(JURS):
        nw = ltc[2024]["vals"][j]
        kv = tucker[code]["ltc"]
        fv = nwisp_fat_2024[j]
        f_nw = fv if isinstance(fv, int) else None
        f_ksm = (
            tucker[code]["injury_fatalities"] + tucker[code]["disease_fatalities"]
            if tucker[code]["injury_fatalities"] is not None
            else None
        )
        rows_ksm.append({
            "jurisdiction": code,
            "jurisdiction_full": JUR_FULL[code],
            "nwisp_2024_ltc": nw,
            "ksm_2024_ltc": "" if kv is None else kv,
            "ltc_difference_nwisp_minus_ksm": "" if kv is None else nw - kv,
            "ratio_nwisp_to_ksm": "" if not kv else round(nw / kv, 4),
            "nwisp_2024_fatalities": "" if f_nw is None else f_nw,
            "ksm_2024_injury_fatalities": "" if tucker[code]["injury_fatalities"] is None else tucker[code]["injury_fatalities"],
            "ksm_2024_disease_fatalities": "" if tucker[code]["disease_fatalities"] is None else tucker[code]["disease_fatalities"],
            "ksm_2024_fatalities_total": "" if f_ksm is None else f_ksm,
        })
    with open(S2 / "ksm_2024_crosswalk.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_ksm[0].keys()))
        w.writeheader()
        w.writerows(rows_ksm)

    # KSM 校正的 2024 全国序列（ON 71,781、NL 2,960、YT 缺失 → 全国 267,199）
    ltc_ksm_adj = {y: ltc[y]["total"] for y in ltc}
    ltc_ksm_adj[2024] = 267199
    fat_ksm_adj = {y: fat[y]["total"] for y in fat}
    fat_ksm_adj[2024] = 1042

    # ---------- 全国年度序列
    rows_nat = []
    for y in range(1982, 2026):
        row = {
            "year": y,
            "ltc_total": ltc[y]["total"],
            "ltc_ksm_adj_total": ltc_ksm_adj[y],
            "ltc_yoy_pct": "",
            "fatalities_total": "",
            "fatalities_ksm_adj_total": "",
            "fatalities_x_cells": "",
            "fatalities_visible_sum": "",
            "fatalities_yoy_pct": "",
            "fatalities_per_10000_ltc": "",
            "fatalities_per_10000_ltc_ksm": "",
        }
        if y >= 1983:
            row["ltc_yoy_pct"] = round((ltc[y]["total"] / ltc[y - 1]["total"] - 1) * 100, 2)
        if y >= 1993:
            fv = fat[y]["vals"]
            vis = sum(v for v in fv if isinstance(v, int))
            nx = sum(1 for v in fv if v == "X")
            row["fatalities_total"] = fat[y]["total"]
            row["fatalities_ksm_adj_total"] = fat_ksm_adj[y]
            row["fatalities_x_cells"] = nx
            row["fatalities_visible_sum"] = vis
            row["fatalities_per_10000_ltc"] = round(fat[y]["total"] / ltc[y]["total"] * 10000, 3)
            row["fatalities_per_10000_ltc_ksm"] = round(fat_ksm_adj[y] / ltc_ksm_adj[y] * 10000, 3)
            if y >= 1994:
                row["fatalities_yoy_pct"] = round((fat[y]["total"] / fat[y - 1]["total"] - 1) * 100, 2)
        rows_nat.append(row)
    with open(S2 / "national_series_1982_2025.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_nat[0].keys()))
        w.writeheader()
        w.writerows(rows_nat)

    # ---------- 2025 结构（四维度）
    struct_rows = []
    struct_meta = {}
    for dim, fn in DIMS:
        d = parse_structure_xlsx(CACHE / fn)
        ltc_cats, fat_cats = d["ltc"], d["fat"]
        assert d["totals"]["ltc"] == ltc[2025]["total"], (dim, d["totals"])
        assert d["totals"]["fat"] == fat[2025]["total"], (dim, d["totals"])
        labels = []
        for lab in list(ltc_cats.keys()) + list(fat_cats.keys()):
            if lab not in labels:
                labels.append(lab)
        total_l = ltc[2025]["total"]
        total_f = fat[2025]["total"]
        n_x_f = sum(1 for v in fat_cats.values() if v is None)
        n_x_l = sum(1 for v in ltc_cats.values() if v is None)
        struct_meta[dim] = {
            "sheet_ltc_total": d["totals"]["ltc"],
            "sheet_fat_total": d["totals"]["fat"],
            "n_categories": len(labels),
            "n_suppressed_fat": n_x_f,
            "n_suppressed_ltc": n_x_l,
            "categories_missing_from_fat_sheet": [l for l in ltc_cats if l not in fat_cats],
            "categories_missing_from_ltc_sheet": [l for l in fat_cats if l not in ltc_cats],
        }
        for lab in labels:
            l_val = ltc_cats.get(lab)
            f_val = fat_cats.get(lab)
            share_l = round(l_val / total_l * 100, 3) if l_val is not None else ""
            share_f = round(f_val / total_f * 100, 3) if f_val is not None else ""
            fshare = (
                round(f_val / (f_val + l_val) * 100, 3)
                if (f_val is not None and l_val is not None and (f_val + l_val) > 0)
                else ""
            )
            per10k = (
                round(f_val / l_val * 10000, 2)
                if (f_val is not None and l_val not in (None, 0))
                else ""
            )
            struct_rows.append({
                "dimension": dim,
                "category": lab,
                "lost_time_claims": "" if l_val is None else l_val,
                "fatalities": "" if f_val is None else f_val,
                "ltc_suppressed": 1 if (lab in ltc_cats and l_val is None) else 0,
                "fat_suppressed": 1 if (lab in fat_cats and f_val is None) else 0,
                "fat_present_in_sheet": 1 if lab in fat_cats else 0,
                "share_ltc_pct": share_l,
                "share_fatalities_pct": share_f,
                "fatality_share_pct": fshare,
                "fat_to_ltc_per_10000": per10k,
            })
    with open(S2 / "structure_2025_long.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(struct_rows[0].keys()))
        w.writeheader()
        w.writerows(struct_rows)

    # ---------- build_meta
    src_files = [
        "National-Work-Injury-Disease-and-Fatality-Statistics-2023-2025.pdf",
        "2026ReportonWorkplaceFatalitiesandInjuriesApril27.pdf",
        "Lost-time-claims-2025.xlsx",
    ] + [fn for _, fn in DIMS]
    meta = {
        "stage": "阶段2-AWCBC索赔死亡趋势",
        "built_utc": "2026-12-26",
        "jurisdictions": JURS,
        "ltc_years": [1982, 2025],
        "fatality_years": [1993, 2025],
        "ltc_x_cells": 0,
        "fatality_x_cells": fat_x_cells,
        "zero_ltc_cells": [
            {"jurisdiction": JURS[j], "year": y}
            for y in range(1982, 2026)
            for j in range(12)
            if ltc[y]["vals"][j] == 0
        ],
        "panel_rows_ltc": len(rows_ltc),
        "panel_rows_fatality": len(rows_fat),
        "structure_rows": len(struct_rows),
        "structure_meta": struct_meta,
        "tucker_table2_total_2024": tucker_total,
        "ksm_corrected_2024_national_ltc": 267199,
        "ksm_corrected_2024_national_fatalities": 1042,
        "sources_sha256": {fn: sha256(CACHE / fn) for fn in src_files},
        "outputs": [
            "ltc_jurisdiction_year_panel.csv",
            "fatality_jurisdiction_year_panel.csv",
            "national_series_1982_2025.csv",
            "ksm_2024_crosswalk.csv",
            "structure_2025_long.csv",
        ],
    }
    (S2 / "build_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    print("OK")
    print("ltc panel rows", len(rows_ltc), "fat panel rows", len(rows_fat))
    print("structure rows", len(struct_rows))
    print("fat_x_cells", fat_x_cells)
    print("zero ltc cells", len(meta["zero_ltc_cells"]))
    print("tucker total", tucker_total)
    print("structure meta", json.dumps(struct_meta, ensure_ascii=False))


if __name__ == "__main__":
    main()
