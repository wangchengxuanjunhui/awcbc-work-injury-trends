# 数字对账 · Manuscript_en_v4.1_HealthReports.md（R-04 U4 v4.1，2026-12-30）

- 稿件：`阶段3-AWCBC索赔死亡趋势/Manuscript_en_v4.1_HealthReports.md`（194 行，37,048 字节，SHA-256 `5171907856628aabe9016fcc93ab0c1daf79550e09a6fe0288aff13d17b44daa`）。
- 对账脚本：`_src/round015_awcbc/retreat_r04/check_numbers_en_v4_1_HealthReports.py`。结果 JSON：`_src/round015_awcbc/retreat_r04/check_numbers_en_v4_1_HealthReports_result.json`。
- 真源：`阶段2-AWCBC索赔死亡趋势/results_stage2.json`（SHA-256 `3de6ee35…`）、阶段 2 五件派生 CSV、`bootstrap_v3_results.json`（`b05888d7…`）、`upgrade_U3_external_validation.json`（`8d8e88f6…`）、Supplementary Table S2 至 S5（SHA-256 逐件核对）、Manuscript_en_v4_AJIM.md 溯源集与两件 Statistics Canada LFS 原始 CSV（含 zip 与 CSV 哈希逐项核对）。
- 检查项：168 项，PASS 168，FAIL 0，结论 **PASS**。

## 一、检查范围与口径

1. 输入冻结：v4.1 稿、S2、S3、S4、S5、Manuscript_en_v4_AJIM.md、阶段 2 结果 JSON、bootstrap JSON、U3 JSON、LFS 原始 CSV 与 zip 的 SHA-256 全部与冻结值一致。
2. 原始面板：失时索赔 528 格（12 辖区 × 44 年）逐年行和等于全国合计 44/44，零值 9 格均为 YT 1982–1990。死亡面板 396 格，X 抑制 55 格（PE 21、YT 25、NT/NU 9），可见值与全国合计约束 33/33 年成立。结构表 54 行四维失时索赔合计均为 273,076，可见死亡格合计 969、970、968、969 并与 970 的 X 抑制口径一致。
3. 主表与补充表：Table 1 至 Table 4 与 S2、S3、S4、S5 的每个数值单元格均由原始 CSV 独立复算后与 JSON 及稿件逐格比对，不使用稿件自身数字作为真源。
4. 外部验证：LFS 省级病伤缺勤与就业、KSM 率与隐含 FTE 由两件 Statistics Canada 原始 CSV 与 NWISP 面板独立复算，与 S4 四个面板、S5 全辖区表及 U3 JSON 逐项比对。
5. 数字溯源：正文全部非年份数字 token 均可回溯到 v4-AJIM 稿、阶段 2 结果、U3 JSON、bootstrap JSON、S3、S4 或 S5，1.47 与 1.86 由隐含 FTE 与 LFS 就业复算得到。摘要全部数字均在正文出现。
6. v4.1 修订专项：对照 v4 稿核验 19 处行内改写。既有结果数字全部保持，修订仅涉及措辞、冗余删减与风险边界表述。新增的 2 个数为死亡 σ 斜率 95% CI 下限 −0.00435 与上限 +0.00605，取自 S3 第 14 行与 bootstrap JSON。另核验隐含残差 +8（212 减 204）与 EV2 倍数 1.47 与 1.86（由未舍入值计算）及 11 条 v4 旧表述清零。

## 二、分组检查结果

### I. 输入冻结与哈希校验（17 项，PASS 17）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| I1 | Manuscript_en_v4.1_HealthReports.md SHA-256 matches frozen expected hash | PASS |
| I2 | Supplementary_Table_S2_HealthReports.md SHA-256 matches frozen expected hash | PASS |
| I3 | Supplementary_Table_S3_HealthReports.md SHA-256 matches frozen expected hash | PASS |
| I4 | Supplementary_Table_S4_HealthReports.md SHA-256 matches frozen expected hash | PASS |
| I5 | results_stage2.json SHA-256 matches frozen expected hash | PASS |
| I6 | bootstrap_v3_results.json SHA-256 matches frozen expected hash | PASS |
| I7 | upgrade_U3_external_validation.json SHA-256 matches frozen expected hash | PASS |
| I8 | 14100463.csv SHA-256 matches frozen expected hash | PASS |
| I9 | 14100327.csv SHA-256 matches frozen expected hash | PASS |
| I10 | 14100463-eng.zip SHA-256 matches frozen expected hash | PASS |
| I11 | 14100327-eng.zip SHA-256 matches frozen expected hash | PASS |
| I12 | v4.1 manuscript is 194 lines and 37,048 bytes | PASS |
| I13 | U3 external validation JSON has 39/39 assertions PASS and 0 failed | PASS |
| I14 | U3 meta input hashes equal the actual LFS CSV/zip hashes | PASS |
| I15 | S5 SHA-256 matches frozen expected hash | PASS |
| I16 | Manuscript_en_v4_AJIM.md provenance trace file SHA-256 unchanged | PASS |
| I17 | No v4 manuscript or v4-AJIM hash is used as the v4.1 target; v4.1 title line names v4.1 | PASS |

### A. 阶段 2 原始面板完整性（7 项，PASS 7）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| A1 | LTC panel has 528 rows = 12 jurisdictions x 44 years, all integer, 9 zero cells all YT 1982-1990 | PASS |
| A2 | LTC yearly row sums equal national ltc_total for 44/44 years | PASS |
| A3 | Fatality panel has 396 rows = 12 x 33; 55 X cells (PE 21, YT 25, NT/NU 9), 341 numeric | PASS |
| A4 | Fatality visible-cell sums satisfy Total constraints in 33/33 years | PASS |
| A5 | National series has 44 years 1982-2025; 2025 LTC 273,076 and fatalities 970 | PASS |
| A6 | Structure long table has 54 rows: age 12, event 9, industry 21, occupation 12; each dimension sums to 273,076 LTC; numeric fatality sums 969/970/968/969 with X cells omitted | PASS |
| A7 | KSM crosswalk: 12 rows, 9 identical; ON 143,562 vs 71,781 (2.0), NL 5,920 vs 2,960 (2.0), YT 774 vs blank | PASS |

### B. Table 1 全国趋势与计数比（20 项，PASS 20）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| B1 | Table 1 has 3 data rows with the three expected series | PASS |
| B2a | Lost-time claims, 1982–2025: recomputed from national CSV equals results_stage2 JSON | PASS |
| B2b | Lost-time claims, 1982–2025: Table 1 row cells equal recomputed values and JSON | PASS |
| B3a | Lost-time claims, 1993–2025: recomputed from national CSV equals results_stage2 JSON | PASS |
| B3b | Lost-time claims, 1993–2025: Table 1 row cells equal recomputed values and JSON | PASS |
| B4a | Accepted fatalities, 1993–2025: recomputed from national CSV equals results_stage2 JSON | PASS |
| B4b | Accepted fatalities, 1993–2025: Table 1 row cells equal recomputed values and JSON | PASS |
| B5 | LTC 1982-2025: Table 1 bootstrap 95% CI equals bootstrap_v3_results mbb95_annual_pct | PASS |
| B6 | LTC 1993-2025: Table 1 bootstrap 95% CI equals bootstrap_v3_results mbb95_annual_pct | PASS |
| B7 | Fatalities 1993-2025: Table 1 bootstrap 95% CI equals bootstrap_v3_results mbb95_annual_pct | PASS |
| B8 | Table 1 note Newey-West 95% CIs equal bootstrap_v3_results (-2.73 to -1.36; -2.28 to -0.72; +0.39 to +1.23) | PASS |
| B9 | Count ratio recomputed from counts: 1993 17.842 and 2025 35.521; 2024 published 30.521 and KSM 38.997 | PASS |
| B10 | Ratio peak 2010 = 40.569 in JSON, and ratio rise 99.09% (81.02 to 118.96) equals Poisson ratio JSON | PASS |
| B11 | Pearson log-level correlation -0.484 and year-to-year log-change correlation 0.094 recomputed | PASS |
| B12 | Results paragraph 1 or Table 1 note contains: Accepted lost-time claims fell from 479,558 in 1982 to 273,0... | PASS |
| B13 | Results paragraph 1 or Table 1 note contains: Over the shared window starting in 1993, lost-time claims fe... | PASS |
| B14 | Results paragraph 1 or Table 1 note contains: accepted fatalities rose in point estimates from 758 in 1993... | PASS |
| B15 | Results paragraph 1 or Table 1 note contains: The pre-specified bootstrap interval for fatalities includes... | PASS |
| B16 | Results paragraph 1 or Table 1 note contains: The ratio rose from 17.842 (95% CI, 16.615 to 19.159) in 199... | PASS |
| B17 | Results paragraph 1 or Table 1 note contains: The Pearson correlation of log levels of the two series for ... | PASS |

### C. Supplementary Table S2 敏感性场景与 2025 端点（14 项，PASS 14）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| C1 | S2 has 14 scenario rows (10 LTC, 4 fatalities) | PASS |
| C2 | S2 14 rows match results_stage2 sensitivity_ltc/fat annual_pct and r2 cell by cell | PASS |
| C3 | Scenario ranges recomputed: LTC all negative (-2.24 to -2.05 for 1982 start), fatalities all positive (+0.81 to +0.91) | PASS |
| C4 | S2 note bootstrap CIs: through-2023 LTC -3.32 to -1.81; 1993-2023 fatality -0.28 to +1.62 | PASS |
| C5 | Results sensitivity paragraph contains: Scenarios starting in 1982 gave annual changes between ... | PASS |
| C6 | Results sensitivity paragraph contains: The subseries ending in 2023 gave −2.24% (95% CI, −3.32... | PASS |
| C7 | Results sensitivity paragraph contains: KSM correction for 2024 gave −2.12% (R² = 0.7978), repl... | PASS |
| C8 | Results sensitivity paragraph contains: All four fatality scenarios had positive point estimate... | PASS |
| C9 | Results sensitivity paragraph contains: In 2025, national lost-time claims were 273,076 (−0.35%... | PASS |
| C10 | Results sensitivity paragraph contains: ON reported 76,912 (72,027 in 2023), NL 2,910 (3,176) a... | PASS |
| C11 | Results sensitivity paragraph contains: The 2025 count ratio was 35.521, compared with 38.574 i... | PASS |
| C12 | Results sensitivity paragraph contains: The 2025 values were provisional, with the through-2023... | PASS |
| C13 | 2025 endpoint numbers equal bootstrap_v3_results endpoint_2025 (national -0.35%, ON/NL/YT, ratio -7.91%) | PASS |
| C14 | National 2024 published/KSM values in 2025-endpoint checks match panels (342,714 published, 267,199 KSM) | PASS |

### D. Table 2 辖区长期变化（15 项，PASS 15）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| D1 | Table 2 has 12 jurisdiction rows in expected order | PASS |
| D2 | Table 2 all 12 rows x cells match results_stage2 jurisdiction JSON | PASS |
| D3 | Table 2 endpoint cells equal the raw jurisdiction-year panels directly | PASS |
| D4 | LTC declined in all 11 defined jurisdictions; range BC -16.75% to NL -62.53%; annual -0.87% to -2.66% | PASS |
| D5 | Fatalities rose in 5 (NL QC ON AB BC) and fell in 5 (NS NB MB SK NT/NU); PE and YT 1993 = X | PASS |
| D6 | Fatality change values match: NL +54.55, QC +91.79, ON +8.56, AB +87.01, BC +11.29; NS -32.50, NB -7.14, MB -40.00, SK -18.18, NT/NU -20.00 | PASS |
| D7 | 2025 count ratio range MB 10.72 to PE 76.27 (~7-fold) matches JSON | PASS |
| D8 | National fatality net +212: QC +123 and AB +67 = 190 (89.62%), other 8 +14, PE/YT non-comparable +8 | PASS |
| D9 | ON LTC annual change full-period -2.66% vs through-2023 -3.10% (0.44 pp lower) | PASS |
| D10 | Results jurisdiction paragraph contains: Lost-time claims declined in all 11 jurisdictions with ... | PASS |
| D11 | Results jurisdiction paragraph contains: Among the 10 jurisdictions with numeric fatality endpoi... | PASS |
| D12 | Results jurisdiction paragraph contains: PE and YT had X-suppressed 1993 fatalities and were exc... | PASS |
| D13 | Results jurisdiction paragraph contains: The 2025 count ratio ranged from 10.72 in MB to 76.27 i... | PASS |
| D14 | Results jurisdiction paragraph contains: National accepted fatalities rose by a net 212: QC (+12... | PASS |
| D15 | Results jurisdiction paragraph contains: The full-period annual change in ON claims was −2.66% c... | PASS |

### E. Table 3 2024 年 NWISP 与 KSM 对照（10 项，PASS 10）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| E1 | Table 3 has 5 rows: ON, NL, YT, Other 9, National | PASS |
| E2 | Table 3 cells: ON 143,562/71,781/71,781/2.000; NL 5,920/2,960/2,960/2.000; YT 774/No data/774; Other 9 identical; National 342,714/267,199/75,515/1.283 | PASS |
| E3 | Exact closure: 71,781 + 2,960 + 774 = 75,515 and 342,714 - 267,199 = 75,515; ratio 342,714/267,199 = 1.283 | PASS |
| E4 | 2024 fatalities NWISP 1,046 vs KSM 1,042 = 381 injury + 661 disease; difference 4 = YT 2024 fatality count | PASS |
| E5 | KSM correction raises 2024 ratio 30.521 -> 38.997 (recomputed from counts and JSON agrees) | PASS |
| E6 | KSM crosswalk exact: 9 zero-difference jurisdictions, two 2.000-fold jurisdictions, YT 774 with no KSM value | PASS |
| E7 | Results KSM paragraph contains: NWISP lost-time claims totalled 342,714 and KSM reporte... | PASS |
| E8 | Results KSM paragraph contains: The differences were concentrated in ON (143,562 vs 71,... | PASS |
| E9 | Results KSM paragraph contains: For fatalities, NWISP reported 1,046 and KSM 1,042 (381... | PASS |
| E10 | Results KSM paragraph contains: Because KSM correction raises the 2024 ratio from 30.52... | PASS |

### F. Supplementary Table S3 收敛与集中度（25 项，PASS 25）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| F1 | S3 has 11 indicator rows | PASS |
| F2 | Sigma LTC incl YT: early 1.626, late 1.811, slope +0.00205 (CI -0.00375 to +0.00465), R2 0.1078 | PASS |
| F3 | Sigma LTC excl YT: 1.626 to 1.660, slope -0.00079 (CI -0.00341 to +0.00101), R2 0.0461 | PASS |
| F4 | Sigma fatality: early 1.231 late 1.422 slope +0.00313 (CI -0.00435 to +0.00605) R2 0.0621 | PASS |
| F5 | Beta slopes and bootstrap CIs: LTC 0.0025 (-0.0782 to +0.1633); 1982-2023 0.0104 (-0.0501 to +0.1555); fat 0.1206 (-0.0508 to +0.3567) | PASS |
| F6 | Top-three share 76.8 -> 76.1% and HHI 0.2300 -> 0.2119 | PASS |
| F7 | S3 table contains value 1.626 | PASS |
| F8 | S3 table contains value 1.811 | PASS |
| F9 | S3 table contains value +0.00205 | PASS |
| F10 | S3 table contains value 0.1078 | PASS |
| F11 | S3 table contains value 1.660 | PASS |
| F12 | S3 table contains value −0.00079 | PASS |
| F13 | S3 table contains value 1.231 | PASS |
| F14 | S3 table contains value 1.422 | PASS |
| F15 | S3 table contains value +0.00313 | PASS |
| F16 | S3 table contains value 0.0025 | PASS |
| F17 | S3 table contains value 0.0104 | PASS |
| F18 | S3 table contains value 0.1206 | PASS |
| F19 | S3 table contains value 76.8%, 76.1% | PASS |
| F20 | S3 table contains value 0.2300, 0.2119 | PASS |
| F21 | Results convergence paragraph contains: its rise from 1.626 in 1982–1984 to 1.811 in 2023–2025 ... | PASS |
| F22 | Results convergence paragraph contains: Excluding YT, sigma was close to flat (1.626 to 1.660; ... | PASS |
| F23 | Results convergence paragraph contains: Fatality sigma rose from 1.231 in 1993–1995 to 1.422 in... | PASS |
| F24 | Results convergence paragraph contains: Beta slopes were 0.0025 (95% CI, −0.0782 to 0.1633) for... | PASS |
| F25 | Results convergence paragraph contains: Between 1982 and 2025, the top-three share changed from... | PASS |

### G. Table 4 2025 年结构失配（14 项，PASS 14）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| G1 | Table 4 has 4 dimension rows Age, Event, Industry, Occupation | PASS |
| G2 | Age top fatality 65+ (560, 57.73%) and LTC 25-29 (32,536, 11.91%); ranks 10 and 9; Spearman -0.218; overlap 1 | PASS |
| G3 | Event top fatality 620 (63.92%) with 23,654 LTC and 262.11 per 10,000; LTC top 101,179 (37.05%); Spearman 0.583/0.452; overlap 4; 18 (1.86%) unclassified | PASS |
| G4 | Industry top fatality unclassified 198 (20.41%); agriculture 183 (18.87%), 6,205 LTC, 2.865%, 294.92; mining 216.76 (45, 2,076); utilities 105.68 (8, 757); construction 58.44; LTC top health care 64,281 (23.54%); Spearman 0.528/0.498; overlap 3 | PASS |
| G5 | Industry mining/utilities/construction ratios and counts match JSON | PASS |
| G6 | Occupation top both trades 469 (48.35%) and 85,488 (31.31%), 0.546%, 54.86; natural resources 1.349% and 136.72 (85, 6,217); Spearman 0.273/0.317; overlap 3; 43 (4.43%) unclassified | PASS |
| G7 | Occupation natural resources 1.349% (85/6,217) and 136.72 per 10,000 match JSON | PASS |
| G8 | Four-dimension overlap counts 1, 4, 3, 3; totals 273,076 LTC and 970 fatalities; unclassified industry ranks | PASS |
| G9 | Results structure paragraph contains: 65 years and older, with 560 fatalities (57.73% of fata... | PASS |
| G10 | Results structure paragraph contains: exposure to harmful substances or environments (620, 63... | PASS |
| G11 | Results structure paragraph contains: unclassified (198, 20.41%). Among coded industries, the... | PASS |
| G12 | Results structure paragraph contains: trades, transport and equipment operators and related o... | PASS |
| G13 | Industry paragraph adds information and finance X suppression and management not listed on fatality tab | PASS |
| G14 | Occupation paragraph closes with four-dimension overlaps 1, 4, 3, 3, inverse age dimension and no employment standardization | PASS |

### S. Supplementary Table S5 2024 年 NWISP 与 KSM 全辖区表（6 项，PASS 6）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| S1 | S5 has 13 data rows: 12 jurisdictions in ALL_JUR order plus National | PASS |
| S2 | S5 12 jurisdiction x 10 cells match ksm_2024_crosswalk.csv (YT no KSM data, difference 4 for fatalities) | PASS |
| S3 | S5 National row: 342,714 / 267,199 / 75,515 / 1.283; fatalities 1,046 / 381 / 661 / 1,042 / 4 / 1.004 | PASS |
| S4 | S5 National totals recomputed from the 12 jurisdiction rows exactly | PASS |
| S5 | S5 table note states 9 identical, two exactly twice, Yukon only in NWISP, closure sum and fatality difference 4 | PASS |
| S6 | S5 companion pointer names v4.1 manuscript with matching SHA-256 and S5 is cited in the main text | PASS |

### U. 外部验证（S4、Statistics Canada LFS 原始 CSV 与 U3 JSON）（25 项，PASS 25）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| U1 | LFS raw CSV coverage: education employment 44 years 1982-2025, 10 provinces 2024; absence 2011-2025 for 10 provinces | PASS |
| U2 | S4 Panel A has 11 rows: 10 provinces + Canada | PASS |
| U3 | S4 Panel A 10 provinces x 9 cells match recomputation from raw CSVs and NWISP panel | PASS |
| U4 | EV1 primary summary: NWISP fell 5/10 median -1.11%, LFS days rose 9/10 median +13.40%, Spearman -0.176, Pearson -0.316 | PASS |
| U5 | EV1 primary ranges and inactivity: NWISP -32.39% to +26.66%; LFS days -2.41% to +30.77%; inactivity rose 9/10 median +13.99% | PASS |
| U6 | S4 Panel A Canada row: 249,511 / 267,199 / +7.09%, LFS days 7.8 / 9.0 / +15.38%, inactivity 3.1 / 3.6 / +16.13% | PASS |
| U7 | S4 Panel B has 4 window rows | PASS |
| U8 | S4 Panel B four windows match recomputed counts, medians, ranges, correlations | PASS |
| U9 | EV1 window sensitivities: 2011-2023 days 10/10 + Spearman -0.200; published 2024 median +5.04% Spearman +0.152; 2011-2025 days 10/10 + Spearman +0.115 | PASS |
| U10 | S4 Panel C has 12 rows matching ALL_JUR | PASS |
| U11 | NWISP 2024 vs 2023 published changes: ON +99.32%, NL +86.40%, YT +110.90%; all 11 KSM rates fell (-24% to -1%) | PASS |
| U12 | S4 Panel C 12 rows match recomputed KSM rates, NWISP changes, implied FTE and LFS employment | PASS |
| U13 | EV2 ON implied FTE 11.96 (11.48-12.48) vs LFS 8.15; KSM 5.98 (5.74-6.24) vs 0.73 | PASS |
| U14 | EV2 NL implied FTE 0.46 (0.44-0.47) vs LFS 0.25; KSM 0.23 (0.22-0.24) vs 0.93 | PASS |
| U15 | Other 8 provinces implied FTE / LFS employment <= 1.00 (max PE 0.99) | PASS |
| U16 | U3 JSON values match recomputation for EV1 primary, EV2 implied FTE and EV3 | PASS |
| U17 | S4 Panel D has 6 rows | PASS |
| U18 | EV3 recomputed: 4,382.0 (1982) and 1,298.6 (2025) per 100,000 employed; -70.37% cumulative; -3.43% annual; employment 10.94 -> 21.03 million | PASS |
| U19 | S4 Panel D rows equal recomputation (4,382.0; 3,321.0; 1,347.6; 1,653.2; 1,288.9; 1,298.6) | PASS |
| U20 | S4 Panel A note and Panel D note state NWISP/LFS sources and person vs FTE boundary | PASS |
| U21 | Results external-comparison paragraph contains: From 2011 to 2024, LFS days lost per worker for illness... | PASS |
| U22 | Results external-comparison paragraph contains: With LFS employment as the denominator, accepted lost-t... | PASS |
| U23 | Results external-comparison paragraph contains: In 2024 the KSM lost-time injury rate fell from its 202... | PASS |
| U23b | Results external-comparison paragraph contains: Based on one-decimal KSM rates, the implied FTE interva... | PASS |
| U24 | Methods names Statistics Canada LFS tables 15 and 16, 2011-2025 work absence, 1982-2025 employment and 2021-2023 KSM average | PASS |

### T. 数字溯源、摘要与结构计数（5 项，PASS 5）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| T1 | Every non-year numeric token in v4.1 main text traces to v4-AJIM manuscript, results_stage2, S3, S4, S5, U3 JSON, bootstrap JSON or recomputed 1.47/1.86 ratios | PASS |
| T2 | Every numeric value in the abstract also appears in the main text | PASS |
| T3 | Main text 3,232 words plus 167-word box = 3,399 <= 3,400 and <= 3,500; abstract 238 words without labels / 244 with labels <= 245 | PASS |
| T4 | Section word counts match v4.1 recomputation (Intro 290, Methods 914, Results 1,335, Discussion 693) | PASS |
| T5 | 17 references numbered 1-17; 4 main tables and 3 figure legends; S2, S3, S4 and S5 all cited | PASS |

### H. v4.1 修订专项对账（10 项，PASS 10）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| H1 | v4 manuscript frozen unchanged at SHA-256 a60fe674... (v4.1 built from it) | PASS |
| H2 | v4.1 companion pointers in S2-S5 name v4.1 manuscript with matching SHA-256 | PASS |
| H3 | v4.1 compression: net 93 words removed from 3,325 to 3,232 (box 167, total 3,399, headroom 101 to 3,500) | PASS |
| H4 | Fatality sigma CI -0.00435 to +0.00605 equals bootstrap_v3_results and S3 row | PASS |
| H5 | Implied residual +8 reconciles: national net +212 minus comparable +204 leaves +8 for PE and YT | PASS |
| H6 | EV2 multiples 1.47 and 1.86 reproduced from unrounded implied FTE / LFS employment | PASS |
| H7 | Concentration endpoints 1982 and 2025, top-three 76.8 to 76.1 and HHI 0.2300 to 0.2119 match JSON | PASS |
| H8 | EV1 primary uses KSM-corrected 2024 (5 of 10 claims fell, 9 of 10 LFS days rose) and names both correlations | PASS |
| H9 | v4.1 removes 11 superseded v4 phrases and hanging variables (0 matches in manuscript) | PASS |
| H10 | v4.1 P1-2 and P2-1 to P2-8 revision phrases are present (8 phrases) | PASS |

## 三、关键复算结果

- Table 1 三行由 `national_series_1982_2025.csv` 复算：失时索赔 1982–2025 由 479,558 降至 273,076（−43.06%），对数线性年变化 −2.05%（bootstrap 95% CI −3.21% 至 −1.47%），R² 0.7600，峰 1989 年 620,979，谷 2015 年 232,629。1993–2025 行 −35.72%、−1.50%、R² 0.5528。受理死亡 1993–2025 由 758 升至 970（+27.97%、+0.81%、R² 0.4572、峰 2005 年 1,098、谷 1996 年 703），Newey-West 区间 +0.39% 至 +1.23% 与 bootstrap 区间跨零的口径差异已在正文写明。
- 计数比由计数直接复算：1993 年 17.842、2025 年 35.521（升幅 99.09%，95% CI 81.02% 至 118.96%），峰 2010 年 40.569，2024 年发布值 30.521 与 KSM 校正值 38.997。对数水平相关 −0.484、逐年对数变化相关 0.094。
- S2 的 14 个敏感性场景逐格与 `results_stage2.json` 一致。失时索赔 10 个场景年变化全部为负，1982 起点 −2.05% 至 −2.24%，1993 起点 −1.50% 至 −1.79%。死亡 4 个场景 +0.81% 至 +0.91% 且 bootstrap 区间全部含零。2025 年全国 273,076 较 2023 年 274,022 低 0.35%，ON、NL、YT 三个 2024 年跳变均未延续（76,912、2,910、373）。
- Table 2 的 12 个辖区 × 10 列逐格与 `results_stage2.json` 及原始面板一致：11 个有定义辖区失时索赔全部下降（BC −16.75% 至 NL −62.53%），死亡 5 升 5 降，全国净增 212 例中 QC +123 与 AB +67 合计 190 例（89.62%），其余 8 个可比辖区 +14 例、PE 与 YT 不可比部分 +8 例。
- Table 3 的 2024 年来源差精确闭合：71,781 + 2,960 + 774 = 75,515 = 342,714 − 267,199，ON 与 NL 均为 2.000 倍。死亡差 4 例等于 YT 2024 年死亡 4 例（1,046 对 1,042 = 381 + 661）。
- S3 收敛值逐行与 JSON 及 `bootstrap_v3_results.json` 一致：σ 含 YT 1.626 至 1.811（斜率 +0.00205）、剔除 YT 1.626 至 1.660（斜率 −0.00079，95% CI −0.00341 至 +0.00101）、死亡 σ 1.231 至 1.422（+0.00313），β 斜率 0.0025、0.0104、0.1206 的区间全部含零。前三大辖区份额 76.8% 至 76.1%，HHI 0.2300 至 0.2119。
- Table 4 与 2025 年结构段由 `results_stage2.json` 的 54 个类目复算一致：年龄维度 65 岁及以上 560 例（57.73%）、失时索赔 25–29 岁 32,536 例（11.91%），Spearman −0.218、前五重合 1。事件维度 620 例（63.92%）对 101,179 例（37.05%），Spearman 0.583（0.452）、重合 4。行业维度未分类 198 例（20.41%）、农林渔 183 例（18.87%，294.92 每万例）对医疗与社会救助 64,281 例（23.54%），Spearman 0.528（0.498）、重合 3。职业维度两个首位均为技工与运输操作（469 例 48.35% 对 85,488 例 31.31%），Spearman 0.273（0.317）、重合 3。
- 外部验证由 Statistics Canada 原始 CSV 独立复算：2011–2024 年 LFS 病伤缺勤天数 9/10 省上升（中位 +13.40%）而受理失时索赔 5/10 省下降（中位 −1.11%），Spearman −0.176、Pearson −0.316。以 LFS 就业为外部分母，每十万就业者索赔由 4,382.0（1982）降至 1,298.6（2025），累计 −70.37%、年变化 −3.43%。2024 年 KSM 率在全部 11 个有数据辖区下降（−24% 至 −1%），NWISP 公布值 ON +99.32%、NL +86.40% 反推隐含 FTE 11.96 百万（11.48 至 12.48）与 0.46 百万（0.44 至 0.47），分别为 LFS 就业 8.15 百万的 1.47 倍与 0.25 百万的 1.86 倍，KSM 校正后为 5.98 百万与 0.23 百万。
- Supplementary Table S5 的 13 行（12 辖区加 National）与 `ksm_2024_crosswalk.csv` 逐格一致：失时索赔 9 个辖区相同、ON 143,562 对 71,781、NL 5,920 对 2,960 均为 2.000 倍、YT 774 无 KSM 数据，全国 342,714 对 267,199 差 75,515 比值 1.283。死亡 11 个辖区相同、YT 4 例无 KSM 数据，全国 1,046 对 1,042（381 例伤害死亡加 661 例职业病死亡）差 4 比值 1.004。
- 结构与字数：正文 3,232 词加 167 词 What this paper adds 框合计 3,399 词不超过 3,400 词与 3,500 词上限，摘要 238 词不含标签、244 词含标签均不超过 245 词，分节 Introduction 290、Data and methods 914、Results 1,335、Discussion 693 词，4 个主表与 3 个图注，17 条文献按首现顺序 1 至 17 编号，S2 至 S5 均在正文被引。
- v4.1 修订专项复核（H1 至 H10）：v4 稿冻结未变（a60fe674…），S2 至 S5 伴随稿指针统一指向 v4.1 且哈希一致，正文由 3,325 词压至 3,232 词（净减 93 词，框 167 词合计 3,399 词，距 3,500 词上限余 101 词）。死亡 σ 斜率补 95% CI −0.00435 至 +0.00605 与 S3 及 bootstrap JSON 一致。非可比 PE 与 YT 改 implied residual +8 与 212 减 204 闭合。EV2 倍数 1.47 与 1.86 由未舍入值复算一致。集中度补 1982 与 2025 端点年份。EV1 主窗口 KSM-corrected 2024 标注与 Pearson 和 Spearman 相关口径一致。11 条 v4 旧表述清零，8 条修订表述在位。

## 四、发现与处理

全部 168 项检查通过（0 FAIL），未发现数字不一致，稿件无需改动，v4.1 稿 SHA-256 保持 `51719078…`。

## 五、边界

1. 本脚本只读稿件、原始数据与结果文件，未改 `Manuscript_en_v4.1_HealthReports.md`、v4 及更早 Health Reports 稿、S2 至 S5、v1 至 v4 AJIM 稿、中文 v5 稿、原始数据与阶段 2 结果、STROBE、门 A 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。
2. 未投稿、未上锁，R-04 保持未完成。下一步 STROBE v4.1、门 A v4.1 逐页校样与逐页目检，随后门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读与投稿包。
