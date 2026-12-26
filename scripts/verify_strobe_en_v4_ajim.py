# -*- coding: utf-8 -*-
"""Independent verification of the English STROBE checklist v4, Manuscript_en_v4
and Supplementary Table S1 v1 for the AJIM submission (round-015 candidate 3)."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
D3 = BASE / "论文流水线" / "阶段3-AWCBC索赔死亡趋势"
D2 = BASE / "论文流水线" / "阶段2-AWCBC索赔死亡趋势"
HERE = Path(__file__).resolve().parent

MS = D3 / "Manuscript_en_v4_AJIM.md"
TP = D3 / "Title_Page_AJIM_v3.md"
S1 = D3 / "Supplementary_Table_S1_data_screening_flow_en_v1_AJIM.md"
STROBE = D3 / "STROBE_checklist_en_v4_AJIM.md"
OUT = HERE / "verify_strobe_en_v4_ajim.json"

EXPECTED_MS_SHA = "a742030ca619412689ab6caf1cdbaea65a1df09889f9e17cfc444c8b0d3bfa23"
EXPECTED_TP_SHA = "e8afdd7188c271b001fb51e25e77d898e5848e5e5373b51addeb68a8e71fa8d4"

checks = []
failures = []


def check(name, cond, detail=""):
    ok = bool(cond)
    checks.append({"check": name, "ok": ok, "detail": str(detail)})
    if not ok:
        failures.append({"check": name, "detail": str(detail)})


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


ms_text = MS.read_text(encoding="utf-8")
tp_text = TP.read_text(encoding="utf-8")
s1_text = S1.read_text(encoding="utf-8")
strobe_text = STROBE.read_text(encoding="utf-8")
ms_lines = ms_text.splitlines()
tp_lines = tp_text.splitlines()
s1_lines = s1_text.splitlines()
strobe_lines = strobe_text.splitlines()

check("manuscript_sha256", sha256(MS) == EXPECTED_MS_SHA, sha256(MS))
check("title_page_sha256", sha256(TP) == EXPECTED_TP_SHA, sha256(TP))
check("manuscript_line_count", len(ms_lines) == 272, len(ms_lines))
check("title_page_line_count", len(tp_lines) == 37, len(tp_lines))

# ---------- STROBE table structure ----------
expected_ids = [
    "1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11",
    "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b",
    "14c", "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22",
]
rows = []
for ln, line in enumerate(strobe_lines, 1):
    if line.startswith("|"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and re.fullmatch(r"\d+[a-z]?", cells[0]):
            rows.append({"line": ln, "cells": cells})

check("strobe_row_count", len(rows) == 34, len(rows))
check("strobe_ids_and_order", [r["cells"][0] for r in rows] == expected_ids,
      [r["cells"][0] for r in rows])
check("strobe_every_row_5_cols", all(len(r["cells"]) == 5 for r in rows),
      [len(r["cells"]) for r in rows])

status_counts = {"Reported": 0, "Partial": 0, "Not applicable": 0, "Other": 0}
status_by_id = {}
for r in rows:
    st = r["cells"][3]
    status_by_id[r["cells"][0]] = st
    if st in status_counts:
        status_counts[st] += 1
    else:
        status_counts["Other"] += 1

check("status_counts", status_counts == {"Reported": 29, "Partial": 0,
                                         "Not applicable": 5, "Other": 0},
      status_counts)
check("item_1a_reported", status_by_id.get("1a") == "Reported", status_by_id.get("1a"))
check("na_items_exact",
      sorted([k for k, v in status_by_id.items() if v == "Not applicable"]) ==
      sorted(["6b", "12b", "12d", "14c", "16c"]),
      [k for k, v in status_by_id.items() if v == "Not applicable"])
check("coverage_text_100", "29/29 = 100%" in strobe_text and "29/34 = 85.3%" in strobe_text,
      "29/29 = 100% / 29/34 = 85.3%")
check("coverage_summary_row_counts",
      all(s in strobe_text for s in ["| Reported | 29 |", "| Partial | 0 |",
                                     "| Applicable subitems total | 29 |",
                                     "| Not applicable (with reason) | 5 |",
                                     "| All subitems | 34 |"]),
      "summary table rows")

# ---------- Line anchors and token checks ----------
TOKEN_CHECKS = {
    "1a": [(MS, 3, "Long-term trends"), (MS, 11, "This descriptive ecological analysis used"),
           (MS, 53, "descriptive ecological analysis")],
    "1b": [(MS, 9, "**Background:**"), (MS, 11, "**Methods:**"),
           (MS, 13, "**Results:**"), (MS, 15, "**Conclusions:**"),
           (MS, 17, "**Keywords:**")],
    "2": [(MS, 21, "The National Work Injury"), (MS, 23, "International research"),
          (MS, 25, "Three gaps remain")],
    "3": [(MS, 25, "five questions"), (MS, 49, "analysis plan was locked before analysis")],
    "4": [(MS, 33, "The main data came"), (MS, 53, "descriptive ecological analysis")],
    "5": [(MS, 33, "12 jurisdictions"), (MS, 37, "2024")],
    "6a": [(MS, 33, "Table 1"), (MS, 35, "Table 22"), (MS, 37, "KSM")],
    "7": [(MS, 41, "log-linear regression"), (MS, 47, "sigma convergence"),
          (MS, 49, "within-category fatality share")],
    "8": [(MS, 35, "X cells were treated as missing"), (MS, 69, "Note:"),
          (MS, 94, "Note:"), (MS, 117, "Note:"), (MS, 133, "Note:"),
          (MS, 155, "Note:"), (MS, 176, "Note:")],
    "9": [(MS, 35, "historical data may be restated"), (MS, 37, "KSM"),
          (MS, 43, "Sensitivity analyses"), (MS, 45, "Anomalous years"),
          (MS, 204, "seven main limitations")],
    "10": [(MS, 33, "four workbooks"), (MS, 35, "44/44"),
           (MS, 49, "analysis plan was locked before analysis")],
    "11": [(MS, 41, "natural logarithm"), (MS, 47, "natural log values"),
           (MS, 49, "multiplied by 10,000")],
    "12a": [(MS, 41, "moving-block bootstrap"), (MS, 49, "Python 3.14"),
            (MS, 53, "unadjusted crude precision estimates")],
    "12c": [(MS, 35, "treated as missing, not interpolated"), (MS, 45, "X"),
            (MS, 47, "n ranging from 9 to 12")],
    "12e": [(MS, 43, "10 scenarios"), (MS, 43, "4 scenarios"),
            (MS, 73, "14 sensitivity scenarios"), (MS, 121, "Table 4"),
            (MS, 204, "sensitivity analyses")],
    "13a": [(MS, 35, "Supplementary Table S1"), (MS, 176, "273,076"),
            (S1, 1, "STROBE item 13c")],
    "13b": [(MS, 45, "PE and YT are X"), (MS, 163, "suppressed as X"),
            (MS, 165, "unclassified fatalities"), (MS, 35, "55 X cells")],
    "13c": [(MS, 35, "Supplementary Table S1"), (S1, 1, "STROBE item 13c"),
            (S1, 18, "Data screening flow diagram")],
    "14a": [(MS, 59, "Table 1 and Figure 1"), (MS, 159, "Table 6 and Figure 3"),
            (MS, 176, "Note:")],
    "14b": [(MS, 35, "55 X cells (PE 21, YT 25, NT/NU 9"),
            (MS, 117, "X marks NWISP suppression"), (MS, 176, "Note:"),
            (MS, 204, "55 X-suppressed cells")],
    "15": [(MS, 59, "479,558"), (MS, 176, "273,076"),
           (MS, 210, "479,558")],
    "16a": [(MS, 41, "95% confidence interval"), (MS, 47, "95% CI"),
            (MS, 59, "95% CI"), (MS, 69, "95% CIs"), (MS, 137, "95% CI"),
            (MS, 155, "95% CI"), (MS, 182, "95% CI"), (MS, 210, "95% CI")],
    "16b": [(MS, 33, "age, event, industry, and occupation"),
            (MS, 41, "natural logarithm"), (MS, 49, "multiplied by 10,000")],
    "17": [(MS, 43, "Sensitivity analyses"), (MS, 73, "Table 2 presents all 14"),
           (MS, 121, "Table 4 compares"), (MS, 137, "Table 5 presents")],
    "18": [(MS, 13, "**Results:**"), (MS, 182, "four findings"),
           (MS, 210, "1) Across"), (MS, 216, "4) In 2025")],
    "19": [(MS, 204, "seven main limitations"), (MS, 35, "historical data may be restated"),
           (MS, 37, "KSM"), (MS, 53, "Data versions")],
    "20": [(MS, 53, "does not estimate individual risk, identify causal effects"),
           (MS, 182, "four findings"), (MS, 198, "three competing explanations"),
           (MS, 206, "Policy implications require cautious wording")],
    "21": [(MS, 53, "not directly equivalent"), (MS, 194, "not extrapolated to China"),
           (MS, 204, "cannot be extrapolated across years")],
    "22": [(TP, 21, "**Funding:** The author received no funding"),
           (TP, 33, "STROBE"), (MS, 220, "public repository"),
           (TP, 29, "https://github.com/wangchengxuanjunhui/awcbc-work-injury-trends"),
           (MS, 224, "ethics approval was not required")],
}
FILE_TEXT = {MS: ms_lines, TP: tp_lines, S1: s1_lines}
for item, refs in TOKEN_CHECKS.items():
    for path, ln, token in refs:
        lines = FILE_TEXT[path]
        ok = 1 <= ln <= len(lines) and token in lines[ln - 1]
        check(f"anchor_{item}_{path.name}_L{ln}", ok,
              f"{path.name} L{ln} missing {token!r}")

# every L number in the location column must exist in the manuscript
for r in rows:
    loc = r["cells"][2]
    nums = [int(n) for n in re.findall(r"L(\d+)", loc)]
    if nums:
        check(f"location_range_{r['cells'][0]}", max(nums) <= len(ms_lines),
              f"{r['cells'][0]} max={max(nums)}")
    else:
        check(f"location_na_{r['cells'][0]}", r["cells"][3] == "Not applicable",
              f"{r['cells'][0]} has no L anchor and is {r['cells'][3]}")

# ---------- Supplementary Table S1 against source JSON ----------
meta = json.loads((D2 / "build_meta.json").read_text(encoding="utf-8"))
results = json.loads((D2 / "results_stage2.json").read_text(encoding="utf-8"))
boot = json.loads((D3 / "bootstrap_v3_results.json").read_text(encoding="utf-8"))
fc = boot["flow_counts"]

check("src_table1_cells", fc["table1_ltc_cells"] == 528 and meta["panel_rows_ltc"] == 528,
      (fc["table1_ltc_cells"], meta["panel_rows_ltc"]))
check("src_table22_cells", fc["table22_fat_cells"] == 396 and meta["panel_rows_fatality"] == 396,
      (fc["table22_fat_cells"], meta["panel_rows_fatality"]))
check("src_x_55", fc["table22_fat_suppressed_x"] == 55 and meta["fatality_x_cells"] == 55,
      (fc["table22_fat_suppressed_x"], meta["fatality_x_cells"]))
check("src_x_breakdown", fc["table22_fat_x_by_jur"]["PE"] == 21 and
      fc["table22_fat_x_by_jur"]["YT"] == 25 and
      fc["table22_fat_x_by_jur"]["NT/NU"] == 9,
      {k: fc["table22_fat_x_by_jur"][k] for k in ("PE", "YT", "NT/NU")})
check("src_fat_numeric_341", fc["table22_fat_numeric"] == 341, fc["table22_fat_numeric"])
check("src_zero_yt_9", fc["table1_ltc_zero_cells"] == 9 and len(meta["zero_ltc_cells"]) == 9,
      (fc["table1_ltc_zero_cells"], len(meta["zero_ltc_cells"])))
check("src_ksm_counts", fc["ksm_identical"] == 9 and fc["ksm_differing"] == 2 and
      fc["ksm_not_in_ksm"] == 1,
      (fc["ksm_identical"], fc["ksm_differing"], fc["ksm_not_in_ksm"]))
check("src_structure_counts", fc["structure_2025_categories"] == 54 and
      sum(v["both_numeric"] for v in fc["structure_by_dim"].values()) == 48 and
      fc["structure_by_dim"] == {"age": {"categories": 12, "both_numeric": 11},
                                 "event": {"categories": 9, "both_numeric": 9},
                                 "industry": {"categories": 21, "both_numeric": 18},
                                 "occupation": {"categories": 12, "both_numeric": 10}},
      fc["structure_by_dim"])
check("src_sensitivity_14", len(results["national"]["sensitivity_ltc"]) == 10 and
      len(results["national"]["sensitivity_fat"]) == 4,
      (len(results["national"]["sensitivity_ltc"]), len(results["national"]["sensitivity_fat"])))
check("src_bootstrap_5_windows", len(boot["trend_slope_ci"]) == 5, list(boot["trend_slope_ci"]))
check("src_sigma_3", len(boot["sigma_ci"]) >= 3 and
      all(k in boot["sigma_ci"] for k in ("sigma_ltc_all_1982_2025",
                                          "sigma_ltc_excl_yt_1982_2025",
                                          "sigma_fat_1993_2025")), list(boot["sigma_ci"]))
check("src_beta_3", len(boot["beta_boot_ci"]) == 3, list(boot["beta_boot_ci"]))
check("src_seed_and_resamples", boot["meta"]["seed"] == 20261226 and
      boot["meta"]["bootstrap_resamples"] == 10000 and
      boot["meta"]["block_length_years"] == 4 and boot["meta"]["newey_west_lag"] == 3,
      boot["meta"])
check("src_2024_ksm", meta["ksm_corrected_2024_national_ltc"] == 267199 and
      meta["ksm_corrected_2024_national_fatalities"] == 1042 and
      meta["tucker_table2_total_2024"] == [267199, 381, 661],
      (meta["ksm_corrected_2024_national_ltc"], meta["ksm_corrected_2024_national_fatalities"]))
check("src_structure_totals", all(v["sheet_ltc_total"] == 273076 and
                                 v["sheet_fat_total"] == 970
                                 for v in meta["structure_meta"].values()),
      meta["structure_meta"])

S1_STRINGS = [
    "528 cells", "396 cells", "341 cells",
    "55 X-suppressed cells (PE 21, YT 25, NT/NU 9)",
    "71,781 + 2,960 + 774 equals 75,515",
    "1,046 in NWISP versus 1,042 in KSM",
    "14 in total", "54 categories in total", "48 categories with both",
    "273,076 lost-time claims and 970 fatalities",
    "11 for age, 9 for event, 18 for industry, and 10 for occupation",
    "5 national trend windows", "3 sigma trend series",
    "3 beta convergence regressions",
    "random seed 20261226", "10,000 resamples", "block length 4 years",
    "Newey-West (3-year lag)",
]
for s in S1_STRINGS:
    check(f"s1_string_{s[:30]}", s in s1_text, s)
check("s1_mentions_english_manuscript", "Manuscript_en_v1_AJIM.md" in s1_text, "")
check("s1_does_not_refer_to_chinese_v3_only",
      "Manuscript_zh_v3" not in s1_text, "")
check("s1_has_13a_13b_13c",
      all(k in s1_text for k in ["13a Number of units", "13b Reasons", "13c Flow diagram"]), "")

# ---------- cross-file consistency ----------
check("strobe_cites_s1_filename",
      "Supplementary_Table_S1_data_screening_flow_en_v1_AJIM.md" in strobe_text, "")
check("strobe_1a_revision_note",
      "Abstract Methods L11" in strobe_text and "No subitem is Partial." in strobe_text
      and "245 words, 249 with labels" in strobe_text, "")
check("strobe_mentions_250_word_limit", "250-word limit" in strobe_text, "")
check("strobe_mentions_100", "29/29 = 100%" in strobe_text, "")
check("ms_v4_design_term_L11",
      "This descriptive ecological analysis used" in ms_lines[10], ms_lines[10][:80])
check("ms_v4_abstract_245_249", "245 words, 249 with labels" in strobe_text, "")
check("ms_v4_no_url_in_main_text",
      "github" not in ms_text.lower() and "wangchengxuanjunhui" not in ms_text.lower(), "")
check("ms_v4_das_points_to_title_page",
      "public repository" in ms_lines[219] and "separate title page" in ms_lines[219], ms_lines[219][:120])
check("strobe_v4_change_log", "Change log from v1 to v4" in strobe_text and "P1-A" in strobe_text, "")
check("strobe_v4_mentions_title_page_v3", "Title_Page_AJIM_v3.md" in strobe_text, "")
check("strobe_v4_uses_v4_manuscript", "Manuscript_en_v4_AJIM.md" in strobe_text, "")
check("strobe_v4_table3_note_sentence",
      "endpoint change and the log-linear annual change can have opposite signs" in strobe_text, "")
check("strobe_v4_abstract_evidence_245_249",
      "The structured abstract is 245 words (249 with labels), within the 250-word limit." in strobe_text, "")
check("change_log_present", "Change log from v1" in strobe_text and "272 lines" in strobe_text, "")

result = {
    "ok": len(failures) == 0,
    "checks_total": len(checks),
    "checks_passed": sum(1 for c in checks if c["ok"]),
    "failures": failures,
    "artifacts": {
        "strobe": {"path": str(STROBE), "bytes": STROBE.stat().st_size,
                   "sha256": sha256(STROBE), "lines": len(strobe_lines)},
        "s1": {"path": str(S1), "bytes": S1.stat().st_size,
               "sha256": sha256(S1), "lines": len(s1_lines)},
        "manuscript_sha256": sha256(MS),
        "title_page_sha256": sha256(TP),
    },
    "status_counts": status_counts,
    "failed_checks": failures,
    "all_checks": checks,
}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print("checks_total=%d passed=%d failed=%d" % (len(checks), result["checks_passed"], len(failures)))
print("STROBE bytes=%d lines=%d sha256=%s" % (STROBE.stat().st_size, len(strobe_lines), sha256(STROBE)))
print("S1 bytes=%d lines=%d sha256=%s" % (S1.stat().st_size, len(s1_lines), sha256(S1)))
print("status_counts=%s" % status_counts)
for f in failures:
    print("FAIL:", f["check"], "|", f["detail"])
print("RESULT:", "PASS" if not failures else "FAIL")
sys.exit(0 if not failures else 1)
