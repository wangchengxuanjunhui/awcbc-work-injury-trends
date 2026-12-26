# Supplementary Material · Table S1. Data screening and reconciliation flow (STROBE item 13c)

- **Corresponding manuscript:** `论文流水线/阶段3-AWCBC索赔死亡趋势/Manuscript_en_v1_AJIM.md` (blinded main document for American Journal of Industrial Medicine, 272 lines, SHA-256 18498adbe4accb7477ed99423b7a9bdda1ff39cf9f297d8f95e681b1e11efa77).
- **Purpose:** To document, in a structured screening table and a flow diagram, the inclusion, exclusion, suppression, and reconciliation steps from public aggregate statistics to the main and sensitivity analyses, in place of an individual-level participant flow diagram (STROBE item 13c). Values were taken from `阶段2-AWCBC索赔死亡趋势/build_meta.json`, `results_stage2.json`, and `阶段3-AWCBC索赔死亡趋势/bootstrap_v3_results.json`.
- **Scope:** This is a descriptive ecological analysis of aggregate national-year and jurisdiction-year counts. There were no individual participants, no individual follow-up, and no sampling weights.

## 1. Structured screening table

| Step | Data object | Units | Numeric values included | Excluded or suppressed | Handling and use |
|---|---|---|---:|---|---|
| 1 | NWISP Table 1 accepted lost-time claims, 1982–2025 | 12 jurisdictions × 44 years = 528 cells | 528 cells | 0 X-suppressed cells | All values are integers and annual row sums equal the Total column in 44/44 years. The 44-year national series was used for trends and sensitivity analyses. Jurisdictional change is defined for 11 jurisdictions only, because YT has 9 zero cells in 1982–1990 and a starting value of 0. Sigma convergence was run with YT included (12 jurisdictions) and excluded (11 jurisdictions). Beta convergence included 11 jurisdictions. |
| 2 | NWISP Table 22 accepted fatalities, 1993–2025 | 12 jurisdictions × 33 years = 396 cells | 341 cells | 55 X-suppressed cells (PE 21, YT 25, NT/NU 9) | X cells were treated as missing, not interpolated, and not counted as zero. Visible-cell sums met the Total constraints in 33/33 years. The 33-year national series was used for trends and the fatality-to-lost-time-claim count ratio. Both endpoints are comparable for 10 jurisdictions, because PE and YT had X in 1993 and were excluded from change comparisons. Beta convergence included 10 jurisdictions. |
| 3 | 2024 NWISP and KSM cross-source check | 12 jurisdictions | 9 identical and 2 different (ON and NL each 2.000 times) | 1 not in KSM (YT) | The difference 71,781 + 2,960 + 774 equals 75,515. Fatalities were 1,046 in NWISP versus 1,042 in KSM, a difference of 4 equal to the Yukon 2024 fatality count. Public sources were also searched for explanations of the jumps in QC in 2022 and in ON, NL, and YT in 2024. No official explanation was found, so these years were recorded as unexplained breakpoints. |
| 4 | Trend sensitivity analyses | 10 lost-time claim scenarios and 4 accepted fatality scenarios, 14 in total | All 14 scenarios reported | 0 | Lost-time claim scenarios cover published-value windows, KSM correction for 2024, adjacent-year mean replacement for QC 2022 and ON 2024, and their combinations. Accepted fatality scenarios cover 1993–2019, 1993–2023, and KSM correction for 2024. The 2025 published value was treated as provisional, and the through-2023 subseries served as the main sensitivity to the 2024 breakpoint. |
| 5 | 2025 four-dimensional structure workbooks (age, event, industry, occupation) | 4 dimensions, 54 categories in total | 48 categories with both fatality and lost-time claim values | 4 categories with fatality values suppressed as X (1 in age, 2 in industry, 1 in occupation) and 2 categories not listed on the fatality tab (1 in industry: management of companies and enterprises; 1 in occupation: art, culture, recreation and sport) | All four workbooks summed to 273,076 lost-time claims and 970 fatalities. Category shares are count shares and were not standardized by employment or labor force composition. Spearman rank correlations were reported for all categories and for categories excluding unclassified groups. The numbers of categories with both values were 11 for age, 9 for event, 18 for industry, and 10 for occupation. |
| 6 | Interval estimates | 5 national trend windows, 3 sigma trend series, 3 beta convergence regressions, 4 years of the fatality-to-lost-time-claim count ratio and the ratio change | All reported | 0 | Trend slopes used paired moving-block bootstrap (block length 4 years, 10,000 resamples, random seed 20261226) and Newey-West (3-year lag). Sigma trends used moving-block bootstrap, and beta slopes used bootstrap resampling of jurisdictions with replacement (10,000 resamples). The count ratio used a Poisson log-normal approximation. |

## 2. Data screening flow diagram

```
NWISP Table 1 (lost-time claims)
12 jurisdictions x 44 years = 528 cells -> 528 numeric values (0 X cells)
├─ National series, 44 years (row sums consistent in 44/44 years) -> main trend, 14-scenario sensitivity, fatality-to-lost-time-claim count ratio
├─ Jurisdictional change: 11 defined jurisdictions (YT 1982-1990 has 9 zero cells and a starting value of 0, excluded)
├─ Sigma convergence: 12 jurisdictions including YT / 11 jurisdictions excluding YT
└─ Beta convergence: 11 jurisdictions

NWISP Table 22 (accepted fatalities)
12 jurisdictions x 33 years = 396 cells -> 341 numeric values + 55 X cells (PE 21, YT 25, NT/NU 9; X treated as missing)
├─ National series, 33 years (visible-cell sums met Total constraints in 33/33 years) -> main trend, fatality-to-lost-time-claim count ratio
├─ Comparable jurisdictions at both endpoints: 10 (PE and YT had X in 1993 and were excluded from change comparisons)
└─ Beta convergence: 10 jurisdictions

2024 cross-source check: 12 jurisdictions -> 9 identical + 2 different (ON and NL, 2.000 times) + 1 missing (YT)
2025 four-dimensional structure: 4 dimensions, 54 categories -> 48 with both values + 4 fatality X + 2 not listed on the fatality tab
Interval estimates: moving-block bootstrap / jurisdiction bootstrap / Poisson interval, seed 20261226, 10,000 resamples
```

## 3. Corresponding STROBE subitems

- 13a Number of units at each stage: see steps 1 to 6 above for cell counts, numeric value counts, and missing counts.
- 13b Reasons for non-inclusion or exclusion: X suppression, the zero-value starting point for YT, X in 1993 for PE and YT, and 2025 fatality X categories and unlisted categories are all stated.
- 13c Flow diagram: this table and flow diagram serve as the aggregate-unit equivalent of a participant flow record. No individual inclusion or follow-up flow applies.
