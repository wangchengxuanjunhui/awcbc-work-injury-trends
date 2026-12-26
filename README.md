# awcbc-work-injury-trends

Long-term trends, jurisdictional divergence and structural mismatch of accepted lost-time claims and accepted fatalities across 12 Canadian workers' compensation jurisdictions, based on the Association of Workers' Compensation Boards of Canada (AWCBC) National Work Injury, Disease and Fatality Statistics (NWISP) 2023-2025 annual report, its 2025 age/event/industry/occupation workbooks, and the 2024 AWCBC Key Statistical Measures (KSM) cross-check.

- Author: Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China (ORCID 0009-0002-9609-2968).
- Target journal: China Safety Science Journal (中国安全科学学报).
- Status: Manuscript v5 and the full reproducibility package have been synchronised. Gate B v4 re-review (four independent vendors: DeepSeek, Qwen3.6-27B, Zhipu glm-4-flash, Kimi-K2.6) confirmed no P0 remained and ruled four P1 and three P2 items into v5. v5 corrects the structure fatality-share definition to f/(f+l), labels death sigma as a positive-jurisdiction unbalanced sample (n=9-12 per year), attributes the +8 residual to the incomparable PE/YT parts only, unifies the English term as accepted fatality-to-lost-time-claim count ratio, adds a China work-injury statistics reference sentence, expands the Table 3 header, updates the Figure 1 caption, and compresses the Chinese abstract to 399 characters (211 CJK) and the English abstract to 294 words. Typesetting (two-column 7-8 pages), Gate A and Gate C checks on the typeset journal version are pending.

## Repository contents

| Path | Content |
|---|---|
| `manuscript/` | Chinese submission manuscript v5, STROBE checklist (Chinese, 29/29 reported), numeric traceability document, supplementary Table S1 (data screening flow), v5 revision and verification record, quality gate report, innovation assessment, journal selection and scope alignment, journal self-citation verification, and Gate B adversarial review records v1, v3 and v4 |
| `figures/` | Main figures 1 to 3 (PNG, 600 dpi) with source CSVs, bilingual captions, source manifest and figure verification JSON |
| `data/` | Derived panels: lost-time claims 1982-2025 (528 rows), fatalities 1993-2025 (396 rows with 55 X cells), national series, 2024 KSM crosswalk, 2025 four-dimension structure (54 rows), `results_stage2.json`, Stage 2 analysis plan, data dictionary, results summary, Stage 2 verification JSON, Stage 1 feasibility check JSON and brief, and `bootstrap_v3_results.json` (moving-block bootstrap, Newey-West, Poisson intervals, 2025 endpoint check, flow counts) |
| `scripts/` | Stage 1 feasibility check, Stage 2 panel build, analysis and verification, figure generation, v3 interval and endpoint analysis, number reconciliation v3, v4 and v5, manuscript v3, v4 and v5 builders, gate runners, Gate B prompt builder and vendor runner, repository creation and sync scripts |
| `docs/` | Number reconciliation JSON (v3 93 checks, v4 97 checks, v5 106 checks) and Gate B v1, v3 and v4 vendor raw/text replies |

Print-ready 600 dpi TIFF copies of the figures are kept in the submission package and omitted here to keep the repository small. The PNG files carry the same 600 dpi content.

## Data sources

- AWCBC, National Work Injury, Disease and Fatality Statistics 2023-2025 (Tables 1 and 22, PDF 569 pages; Table 1 on pages 24-25, Table 22 on pages 295-296).
- AWCBC, Lost-Time Claims and Fatalities 2025 workbooks by age, event, industry and occupation (four XLSX files).
- Tucker S, Keefe A. 2026 Report on Work Fatality and Injury Rates in Canada (2026-04-27), Table 2 (2024 KSM values, injury and occupational disease split), page 11 (40% under-reporting estimate), page 24 Table 10 (2024 lost-time injury rates per 100 FTE).

Only published aggregate statistics are used. No individual-level data are included.

## Key data rules

- 12 jurisdictions (NL, PE, NS, NB, QC, ON, MB, SK, AB, BC, NT/NU, YT); lost-time claims 1982-2025 (528 jurisdiction-year cells, 0 X cells, YT 0 in 1982-1990); fatalities 1993-2025 (396 cells, 55 X cells: PE 21, YT 25, NT/NU 9; X treated as missing, no imputation).
- Main national trend uses log-linear OLS; 95% CI uses pairwise moving-block bootstrap (block length 4 years, 10,000 resamples, seed 20261226) with Newey-West HAC (lag 3) as a cross-check.
- Count-ratio 95% CI uses Poisson log-normal approximation. The ratio's numerator (accepted fatalities in a year) and denominator (accepted lost-time claims in the same year) are not the same claims; the ratio is an administrative count ratio, not a case-fatality probability or a rate per 100,000 workers. Beta convergence uses jurisdiction-level bootstrap (10,000 resamples, seed 20261226). Sigma with Yukon is an unbalanced sample (11 jurisdictions 1982-1990, 12 from 1991) and is reported only as a sensitivity; the 11-jurisdiction balanced series excluding Yukon is the main reference. Death sigma is likewise computed only over jurisdictions with a positive fatal count in that year (n=9-12; 10/11/10 in 1993-1995, 9/12/11 in 2023-2025), and the category-level structure fatality share is f/(f+l).
- 14 sensitivity scenarios (10 lost-time claims and 4 fatalities), including 2024 KSM correction, neighbouring-year mean replacement for QC 2022 and ON 2024, and the 2023 endpoint; the 2025 published value is treated as provisional.
- 2024 NWISP exceeds KSM by 75,515 claims (ON and NL at 2.000 times plus Yukon 774); fatality difference 4 equals Yukon 2024 fatalities.
- 2025 structure shares are count shares, not standardised by employment or labour-force composition.
- STROBE checklist: 29 of 29 applicable subitems reported (5 not applicable with reasons); 13c closed by supplementary Table S1, 16a closed by bootstrap/Newey-West/Poisson intervals.

## Reproducibility note

The scripts were run in the author's local pipeline. They use absolute paths rooted at the local project directory and read inputs from the Stage 1 and Stage 2 directories; corresponding files are collected here under `data/`, `figures/` and `manuscript/`. Reported tables, figures and numbers match `data/results_stage2.json`, `data/bootstrap_v3_results.json` and the derived panels, as documented in `manuscript/Numbers_traceability.md` and `docs/check_numbers_v05.json` (106 checks, 106 PASS, 0 FAIL).
