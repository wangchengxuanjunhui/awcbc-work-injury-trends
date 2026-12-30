# -*- coding: utf-8 -*-
"""Build Manuscript_en_v4_HealthReports.md from v3 + build Supplementary Table S5 + update S2/S3/S4 pointers."""
import io
import re
import csv
import hashlib
import json
from pathlib import Path

V3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势\Manuscript_en_v3_HealthReports.md")
t = io.open(V3, encoding="utf-8").read().replace("\r\n", "\n")

NEW_ABS = """**Background:** Canada's 12 workers' compensation jurisdictions publish accepted lost-time claims and fatalities in one annual report, but what these counts can measure has not been audited.

**Data and methods:** This descriptive ecological analysis used aggregate counts from the Association of Workers' Compensation Boards of Canada (lost-time claims, 1982–2025; fatalities, 1993–2025) and four 2025 workbooks. Log-linear trends with moving-block bootstrap 95% confidence intervals (CIs), 14 sensitivity scenarios including a through-2023 subseries, convergence tests, 2024 cross-source and 2025 structural comparisons with Key Statistical Measures (KSM), and external Labour Force Survey benchmarks were used.

**Results:** Accepted lost-time claims fell from 479,558 in 1982 to 273,076 in 2025 (−43.06%; −2.05% per year; 95% CI, −3.21% to −1.47%), whereas accepted fatalities rose in point estimates from 758 in 1993 to 970 in 2025 (+27.97%; +0.81% per year; 95% CI, −0.12% to +1.34%); the 2025 values were provisional and the through-2023 subseries the main sensitivity. The fatality-to-lost-time-claim ratio rose from 17.842 to 35.521. No evidence of convergence was found, although power was limited. In 2024, NWISP lost-time claims exceeded KSM by 75,515, closing as exact two-fold values for Ontario and Newfoundland and Labrador plus Yukon's count. In 2025, ages 65 or older accounted for 57.73% of fatalities and harmful-substance exposure 63.92%, whereas lost-time claims concentrated at ages 25–29 (11.91%) and bodily reaction and exertion (37.05%).

**Interpretation:** Accepted counts describe compensation acceptance rather than incidence. Version differences, suppression and unexplained breakpoints limit comparison, so these series require reconciliation and explicit definitions."""

PARA = {}

# WTA
PARA["have been noted without quantification."] = "have been noted without jurisdiction-level reconciliation."

# Introduction paragraph 1
PARA["Work-related injuries and diseases are a long-standing concern of population health surveillance in Canada. Each year, the Association of Workers' Compensation Boards of Canada (AWCBC) receives data from the 12 provincial and territorial workers' compensation agencies and publishes two accepted-count series under its National Work Injury, Disease and Fatality Statistics (NWISP) program: accepted lost-time claims from 1982 and accepted fatalities from 1993.<sup>1</sup> These four-decade, jurisdiction-wide series are a rare administrative record, but what they can measure depends on reporting definitions, acceptance practices, data versions and suppression rules that are seldom audited together."] = \
"Work-related injuries and diseases are a long-standing concern of population health surveillance in Canada. Each year, the Association of Workers' Compensation Boards of Canada (AWCBC) publishes two accepted-count series from the 12 provincial and territorial agencies under its National Work Injury, Disease and Fatality Statistics (NWISP) program: accepted lost-time claims from 1982 and accepted fatalities from 1993.<sup>1</sup> These four-decade, jurisdiction-wide series are a rare administrative record, but what they can measure depends on reporting definitions, acceptance practices, data versions and suppression rules that are seldom audited together."

# Intro paragraph 2
PARA["The 2026 report by Tucker and Keefe compared AWCBC and Key Statistical Measures (KSM) data for 2020 to 2024 and cited an estimate that underreporting of work injuries in Canada may reach about 40%.<sup>2</sup> Reporting definitions themselves can dominate apparent trends,<sup>3</sup> so the boundaries of a claims definition need to be explicit before counts are used for surveillance. Previous Canadian research has described an ageing profile of compensated musculoskeletal injuries,<sup>4</sup> declines in lost-time claims,<sup>5-7</sup> low compensation rates and productivity losses for occupational cancer,<sup>8,9</sup> and criticism of lost-time injury rates as institutionally constructed measures.<sup>10</sup> Pension outcomes among injured workers<sup>11</sup> carry the same message: administrative injury statistics are shaped by definitions and institutions. Canadian studies have documented occupational and sex differences in active commuting<sup>12</sup> and in suicide mortality by occupation and industry.<sup>13</sup>"] = \
"The 2026 report by Tucker and Keefe compared AWCBC and Key Statistical Measures (KSM) data for 2020 to 2024 and cited an estimate that underreporting of work injuries in Canada may reach about 40%.<sup>2</sup> Reporting definitions can dominate apparent trends,<sup>3</sup> so the boundaries of a claims definition need to be explicit. Previous Canadian research has described an ageing profile of compensated musculoskeletal injuries,<sup>4</sup> declines in lost-time claims,<sup>5-7</sup> low compensation rates and productivity losses for occupational cancer,<sup>8,9</sup> and criticism of lost-time injury rates as institutionally constructed measures.<sup>10</sup> Pension outcomes among injured workers<sup>11</sup> carry the same message: administrative injury statistics are shaped by definitions and institutions. Canadian studies have documented occupational and sex differences in active commuting<sup>12</sup> and suicide mortality by occupation and industry.<sup>13</sup>"

# Intro paragraph 3
PARA["Three gaps remain. First, the two NWISP series are published side by side, but their aligned trajectories and the year-specific fatality-to-lost-time-claim count ratio have not been compared. Second, the divergence and convergence of the 12 jurisdictions have not been tested formally. Third, in 2024 the NWISP lost-time claims differ from KSM in a way that closes jurisdiction by jurisdiction, while unexplained jumps may affect trend estimates. This methodological audit therefore addresses the measured national trends and jurisdictional divergence, the 2024 cross-source difference and anomalous values, the 2025 four-dimension structure of the two series, and whether independent benchmarks corroborate the counts. The study is reported according to the Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement.<sup>14</sup>"] = \
"Three gaps remain. First, the two NWISP series are published side by side, but their aligned trajectories and the fatality-to-lost-time-claim count ratio have not been compared. Second, the divergence and convergence of the 12 jurisdictions have not been tested formally. Third, in 2024 NWISP lost-time claims differ from KSM in a way that closes jurisdiction by jurisdiction, while unexplained jumps may affect trend estimates. This methodological audit addresses national trends and jurisdictional divergence, the 2024 cross-source difference and anomalous values, the 2025 four-dimension structure, and whether independent benchmarks corroborate the counts. It is reported according to the Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement.<sup>14</sup>"

# D&M main data
PARA["The main data were public aggregate values from the AWCBC report National Work Injury, Disease and Fatality Statistics 2023–2025.<sup>1</sup> The report's Table 1 gives accepted lost-time claims from 1982 to 2025 and its Table 22 gives accepted fatalities from 1993 to 2025 for 12 jurisdictions: Newfoundland and Labrador (NL), Prince Edward Island (PE), Nova Scotia (NS), New Brunswick (NB), Quebec (QC), Ontario (ON), Manitoba (MB), Saskatchewan (SK), Alberta (AB), British Columbia (BC), the Northwest Territories and Nunavut combined (NT/NU), and Yukon (YT). The 2025 structural data came from four workbooks accompanying the report, giving accepted lost-time claim and fatality counts by age, event, industry and occupation."] = \
"The main data were public aggregate values from the AWCBC report National Work Injury, Disease and Fatality Statistics 2023–2025.<sup>1</sup> Table 1 gives accepted lost-time claims from 1982 to 2025 and Table 22 gives accepted fatalities from 1993 to 2025 for 12 jurisdictions: Newfoundland and Labrador (NL), Prince Edward Island (PE), Nova Scotia (NS), New Brunswick (NB), Quebec (QC), Ontario (ON), Manitoba (MB), Saskatchewan (SK), Alberta (AB), British Columbia (BC), Northwest Territories and Nunavut combined (NT/NU), and Yukon (YT). Accepted lost-time claim and fatality counts by age, event, industry and occupation are given in four 2025 workbooks."

# D&M definitions paragraph
PARA["An accepted lost-time claim is a work-related injury or disease claim accepted by a compensation agency that caused lost work time. An accepted fatality is a death accepted and confirmed by a compensation agency, recorded by year of acceptance rather than year of accident or disease onset.<sup>1</sup> Jurisdictions differ in coverage, legislation and exempt industries, NL and ON do not count permanent disability claims without time loss, and historical data may be restated. In the fatality table, cells with values of 3 or less are suppressed as X, and the report's Table 22 contains 55 X cells (PE 21, YT 25, NT/NU 9, none in the other nine jurisdictions). X cells were treated as missing, not interpolated or counted as zero. All 528 Table 1 values (44 years × 12 jurisdictions) are integers and annual row sums match the Total column exactly (44/44); visible-cell sums in Table 22 satisfy the Total constraints in all 33 years (33/33). Yukon lost-time claims were 0 from 1982 to 1990, so the 1982–2025 change is defined only for the 11 jurisdictions with a positive starting value. The four 2025 workbooks each sum to 273,076 lost-time claims and 970 fatalities, matching the two tables. The data screening and reconciliation flow is shown in Supplementary Table S1."] = \
"An accepted lost-time claim is a work-related injury or disease accepted by a compensation agency that caused lost work time. An accepted fatality is a death accepted by a compensation agency and recorded by year of acceptance rather than year of accident or disease onset.<sup>1</sup> Jurisdictions differ in coverage, legislation and exempt industries, NL and ON do not count permanent disability claims without time loss, and historical data may be restated. In the fatality table, cells with values of 3 or less are suppressed as X (55 cells: PE 21, YT 25, NT/NU 9). X cells were treated as missing, not zero. All 528 Table 1 values (44 years × 12 jurisdictions) are integers and annual row sums match the Total column (44/44); visible-cell sums in Table 22 satisfy the Total constraints in all 33 years (33/33). Yukon lost-time claims were 0 in 1982–1990, so the 1982–2025 change covers the 11 jurisdictions with positive starting values. The four 2025 workbooks each sum to 273,076 lost-time claims and 970 fatalities. The screening flow is shown in Supplementary Table S1."

# D&M national trend methods
PARA["National trends used log-linear regression of the log annual count on year, reporting implied annual change, first-to-last percentage change, R², and peak and trough years. The 95% confidence interval (CI) for the annual change came from a paired moving-block bootstrap (block length 4 years, 10,000 resamples, seed 20261226) using the 2.5th and 97.5th percentiles, compared with a Newey-West standard error (3-year lag). The fatality-to-lost-time-claim count ratio was defined as accepted fatalities divided by accepted lost-time claims in the same year, multiplied by 10,000. The numerator and denominator are not the same claims: accepted fatalities are recorded by acceptance year and include occupational disease deaths unrelated to that year's lost-time claims. The ratio therefore describes only the relative magnitude of the two administrative counts and is not a fatality probability, a case-fatality rate or deaths per 100,000 workers. Its 95% CIs used a Poisson log-normal approximation. Pearson correlations of log levels (1993–2025) and year-to-year log changes (1994–2025) were estimated."] = \
"National trends used log-linear regression of log annual count on year, reporting implied annual change, first-to-last percentage change, R², and peak and trough years. The 95% confidence interval (CI) for the annual change came from a paired moving-block bootstrap (block length 4 years, 10,000 resamples, seed 20261226; 2.5th and 97.5th percentiles), compared with a Newey-West standard error (3-year lag). The fatality-to-lost-time-claim ratio was defined as accepted fatalities divided by accepted lost-time claims in the same year, multiplied by 10,000. The numerator and denominator are not the same claims: accepted fatalities are recorded by acceptance year and include occupational disease deaths unrelated to that year's lost-time claims. The ratio is therefore a non-epidemiological administrative ratio, not a fatality probability, a case-fatality rate or deaths per 100,000 workers. Its 95% CIs used a Poisson log-normal approximation. Pearson correlations of log levels (1993–2025) and year-to-year log changes (1994–2025) were also estimated."

# D&M divergence / convergence methods
PARA["Jurisdictional divergence was described by each jurisdiction's endpoint values, percentage change and log-linear annual change, and by the 2025 count ratio. Anomalous years were screened from year-to-year changes, and public sources were searched for explanations of the QC 2022 and ON, NL and YT 2024 jumps. Convergence was assessed as sigma convergence (standard deviation of ln values across positive jurisdictions, balanced 11-jurisdiction sample excluding YT as reference) and beta convergence (regression of log growth on initial log level; 95% CI from 10,000 jurisdiction resamples). Concentration was described by the top-three jurisdiction share and the Herfindahl-Hirschman index (HHI). For the 2025 structure, counts and shares, within-category structural fatality shares (category fatalities divided by category fatalities plus lost-time claims), count ratios per 10,000, Spearman correlations (all and excluding unclassified categories), overlapping top-five categories and cross-ranks were reported. All computations were performed in Python 3.14 using the standard library. The analysis plan was locked before analysis. Because 2025 is the only year with the four workbooks, the structure analysis is a single-year cross-section."] = \
"Jurisdictional divergence was described by endpoint values, percentage change, log-linear annual change and the 2025 count ratio. Anomalous year-to-year changes were screened, and a targeted public-source search, not a systematic review, was conducted for explanations of the QC 2022 and ON, NL and YT 2024 jumps. Convergence was assessed as sigma convergence (standard deviation of ln values across positive jurisdictions, balanced 11-jurisdiction sample excluding YT as reference) and beta convergence (regression of log growth on initial log level; 95% CI from 10,000 jurisdiction resamples). Concentration was described by the top-three jurisdiction share and the Herfindahl-Hirschman index (HHI). For the 2025 structure, counts and shares, within-category structural fatality shares (fatalities divided by fatalities plus lost-time claims), count ratios per 10,000, Spearman correlations (all and excluding unclassified), top-five overlaps and cross-ranks were reported. Computations were performed in Python 3.14. The analysis plan was locked before analysis. Because 2025 is the only year with the workbooks, the structure analysis is a single-year cross-section."

# D&M external comparisons methods
PARA["External comparisons used Statistics Canada Labour Force Survey (LFS) provincial work absence of full-time employees for 2011 to 2025 (days lost per worker and inactivity rate for illness or disability; 10 provinces, territories not covered)<sup>15</sup> and national annual employment for 1982 to 2025.<sup>16</sup> Provincial 2011 to 2024 changes in accepted lost-time claims (KSM-corrected 2024) were compared with LFS absence changes by Spearman correlation (windows ending in 2023 and 2025 as sensitivity analyses), and claims per 100,000 employed persons were calculated. KSM lost-time injury rates per 100 full-time-equivalent (FTE) employees for 2024 and their change from the 2021–2023 average<sup>2</sup> were used to derive implied FTE values."] = \
"External comparisons used Statistics Canada Labour Force Survey (LFS) provincial work absence of full-time employees for 2011 to 2025 (days lost per worker and inactivity rate for illness or disability; 10 provinces, territories not covered)<sup>15</sup> and national annual employment for 1982 to 2025.<sup>16</sup> LFS absence covers all illness or disability, not work injuries specifically, and serves only as a contextual benchmark. Provincial 2011 to 2024 changes in accepted lost-time claims (KSM-corrected 2024) were compared with LFS absence changes (windows ending in 2023, 2024 using published values, and 2025 as sensitivity analyses) by Spearman correlation, and claims per 100,000 employed persons were calculated. KSM lost-time injury rates per 100 full-time-equivalent (FTE) employees for 2024 and their change from the 2021–2023 average<sup>2</sup> were used to derive implied FTE values."

# D&M boundary paragraph
PARA["This study is a descriptive ecological analysis of publicly available aggregate administrative statistics, reported according to the STROBE statement.<sup>14</sup> It does not estimate individual risk, identify causal effects, or interpret changes in accepted counts as changes in true risk. NWISP provides no full-time-equivalent employment denominator, so rates per 100,000 workers are not computed. The interval estimates are unadjusted crude precision estimates expressing series fluctuation and count uncertainty rather than probability-based inference. Data versions, X suppression, the 2024 cross-source difference and anomalous breakpoints are disclosed in the Results and Discussion."] = \
"This study is a descriptive ecological analysis of publicly available aggregate administrative statistics, reported according to the STROBE statement.<sup>14</sup> It does not estimate individual risk, identify causal effects, or interpret changes in accepted counts as changes in true risk. NWISP provides no full-time-equivalent employment denominator, so FTE-based rates are not computed; counts per 100,000 employed persons using LFS employment are reported only as an external benchmark. Interval estimates are unadjusted crude precision estimates of series fluctuation rather than probability-based inference. Data versions, X suppression, the 2024 cross-source difference and anomalous breakpoints are disclosed in the Results and Discussion."

# Results national trends
PARA["National trends and the fatality-to-lost-time-claim count ratio are shown in Table 1 and Figure 1. The ratio is reported only as the relative magnitude of two acceptance counts, not as a risk measure. Accepted lost-time claims fell from 479,558 in 1982 to 273,076 in 2025, a cumulative decline of 43.06%, with a log-linear annual change of −2.05% (moving-block bootstrap 95% CI, −3.21% to −1.47%; R² = 0.7600). The peak was in 1989 (620,979) and the trough in 2015 (232,629). Over the shared window, lost-time claims fell from 424,848 in 1993 to 273,076 in 2025 (−35.72%; −1.50% per year; 95% CI, −2.98% to −0.57%; R² = 0.5528), while accepted fatalities rose in point estimates from 758 in 1993 to 970 in 2025 (+27.97%; +0.81% per year; 95% CI, −0.12% to +1.34%; R² = 0.4572), with a peak in 2005 (1,098) and a trough in 1996 (703). The pre-specified bootstrap interval for fatalities includes zero, whereas the Newey-West 95% CI, +0.39% to +1.23%, excludes zero, so the rise is treated as a point-estimate pattern rather than a confirmed trend. The fatality-to-lost-time-claim count ratio rose from 17.842 (95% CI, 16.615 to 19.159) in 1993 to 35.521 (95% CI, 33.351 to 37.833) in 2025, an increase of 99.09% (95% CI, 81.02% to 118.96%), and peaked at 40.569 in 2010. The Pearson correlation of log levels was −0.484 and that of year-to-year log changes was 0.094."] = \
"National trends and the fatality-to-lost-time-claim count ratio are shown in Table 1 and Figure 1. The ratio is an administrative ratio, not a risk measure. Accepted lost-time claims fell from 479,558 in 1982 to 273,076 in 2025, a cumulative decline of 43.06%, with a log-linear annual change of −2.05% (moving-block bootstrap 95% CI, −3.21% to −1.47%; R² = 0.7600). The peak was in 1989 (620,979) and the trough in 2015 (232,629). Over the shared window, lost-time claims fell from 424,848 in 1993 to 273,076 in 2025 (−35.72%; −1.50% per year; 95% CI, −2.98% to −0.57%; R² = 0.5528), while accepted fatalities rose in point estimates from 758 in 1993 to 970 in 2025 (+27.97%; +0.81% per year; 95% CI, −0.12% to +1.34%; R² = 0.4572), with a peak in 2005 (1,098) and a trough in 1996 (703). The pre-specified bootstrap interval for fatalities includes zero, whereas the Newey-West 95% CI, +0.39% to +1.23%, excludes zero, so the rise is treated as a point-estimate pattern rather than a confirmed trend. The fatality-to-lost-time-claim count ratio rose from 17.842 (95% CI, 16.615 to 19.159) in 1993 to 35.521 (95% CI, 33.351 to 37.833) in 2025, an increase of 99.09% (95% CI, 81.02% to 118.96%), and peaked at 40.569 in 2010."

# Results sensitivity
PARA["All 14 sensitivity scenarios are in Supplementary Table S2. Scenarios starting in 1982 gave annual changes between −2.05% and −2.24%, and those starting in 1993 between −1.50% and −1.79%. The subseries ending in 2023 gave −2.24% (95% CI, −3.32% to −1.81%; R² = 0.8097). KSM correction for 2024 gave −2.12% (R² = 0.7978), replacing QC 2022 or ON 2024 with the adjacent-year mean gave −2.08% and −2.11%, replacing both gave −2.15%, and KSM correction plus QC 2022 replacement gave −2.15%. All four fatality scenarios had positive point estimates between +0.81% and +0.91%, but their block bootstrap intervals included zero. In 2025, national lost-time claims were 273,076, −0.35% different from 274,022 in 2023. ON reported 76,912 (72,027 in 2023), NL 2,910 (3,176) and YT 373 (367), so the 2024 jumps to 143,562, 5,920 and 774 did not continue. The 2025 count ratio was 35.521, compared with 38.574 in 2023 (change, −7.91%; 95% CI, −15.61% to +0.49%). The 2025 value was treated as provisional, with the through-2023 subseries as the main sensitivity (lost-time claim annual change −2.24%; fatality +0.86%, same direction)."] = \
"All 14 sensitivity scenarios are given in Supplementary Table S2. Scenarios starting in 1982 gave annual changes between −2.05% and −2.24%, and those starting in 1993 between −1.50% and −1.79%. The subseries ending in 2023 gave −2.24% (95% CI, −3.32% to −1.81%; R² = 0.8097). KSM correction for 2024 gave −2.12% (R² = 0.7978), replacing QC 2022 or ON 2024 with the adjacent-year mean gave −2.08% and −2.11%, replacing both gave −2.15%, and KSM correction plus QC 2022 replacement gave −2.15%. All four fatality scenarios had positive point estimates between +0.81% and +0.91%, but their block bootstrap intervals included zero. In 2025, national lost-time claims were 273,076 (−0.35% from 274,022 in 2023); ON reported 76,912 (72,027 in 2023), NL 2,910 (3,176) and YT 373 (367), so the 2024 jumps did not continue. The 2025 count ratio was 35.521, compared with 38.574 in 2023 (change, −7.91%; 95% CI, −15.61% to +0.49%). The 2025 values were treated as provisional, with the through-2023 subseries the main sensitivity (lost-time claim annual change −2.24%; fatality +0.86%, same direction)."

# Results jurisdictions
PARA["Changes across the 12 jurisdictions are shown in Table 2 and Figure 2. Lost-time claims declined in all 11 jurisdictions with positive starting values, from −16.75% in BC to −62.53% in NL (annual changes −0.87% to −2.66%). Among the 10 jurisdictions with numeric fatality endpoints, fatalities rose in 5 and fell in 5: NL +54.55%, QC +91.79%, ON +8.56%, AB +87.01% and BC +11.29% increased, whereas NS −32.50%, NB −7.14%, MB −40.00%, SK −18.18% and NT/NU −20.00% decreased. The 1993 fatality counts for PE and YT were suppressed as X and were excluded from the change comparison. The 2025 count ratio ranged from 10.72 in MB to 76.27 in PE, an approximately seven-fold difference. National accepted fatalities rose by a net 212: QC (+123) and AB (+67) contributed 190 (89.62%), the other eight comparable jurisdictions +14, and the non-comparable portion of PE and YT +8. The full-period annual change in ON lost-time claims was −2.66% compared with −3.10% through 2023, so the 2024 outlier lowered the ON slope by about 0.44 percentage points."] = \
"Changes across the 12 jurisdictions are shown in Table 2 and Figure 2. Lost-time claims declined in all 11 jurisdictions with positive starting values, from −16.75% in BC to −62.53% in NL (annual changes −0.87% to −2.66%). Among the 10 jurisdictions with numeric fatality endpoints, fatalities rose in 5 and fell in 5: NL +54.55%, QC +91.79%, ON +8.56%, AB +87.01% and BC +11.29% increased, whereas NS −32.50%, NB −7.14%, MB −40.00%, SK −18.18% and NT/NU −20.00% decreased. PE and YT had X-suppressed 1993 fatalities and were excluded. The 2025 count ratio ranged from 10.72 in MB to 76.27 in PE, about seven-fold. National accepted fatalities rose by a net 212: QC (+123) and AB (+67) contributed 190 (89.62%), the other eight comparable jurisdictions +14, and the non-comparable PE and YT +8. The full-period annual change in ON claims was −2.66% compared with −3.10% through 2023, so the 2024 outlier made the estimated annual decline shallower by about 0.44 percentage points."

# Results Table 3 paragraph
PARA["Table 3 compares the 2024 NWISP and KSM values jurisdiction by jurisdiction. NWISP lost-time claims totalled 342,714 and KSM reported 267,199, a difference of 75,515. Nine of the 12 jurisdictions were identical. The differences were concentrated in ON (143,562 vs 71,781, 2.000 times), NL (5,920 vs 2,960, 2.000 times) and YT (774 vs no data), and 71,781 + 2,960 + 774 equals exactly 75,515. For fatalities, NWISP reported 1,046 and KSM 1,042 (381 injury deaths plus 661 occupational disease deaths). The difference of 4 is exactly the Yukon 2024 fatality count, and after removing YT the two sources agree jurisdiction by jurisdiction. Because KSM correction raises the 2024 ratio from 30.521 to 38.997, the published value was retained and the KSM-corrected 2024 value used as the main sensitivity."] = \
"Table 3 compares the 2024 NWISP and KSM values jurisdiction by jurisdiction, and Supplementary Table S5 gives both-source values for lost-time claims and fatalities in all 12 jurisdictions. NWISP lost-time claims totalled 342,714 and KSM reported 267,199, a difference of 75,515. Nine of the 12 jurisdictions were identical. The differences were concentrated in ON (143,562 vs 71,781, 2.000 times), NL (5,920 vs 2,960, 2.000 times) and YT (774 vs no data), and 71,781 + 2,960 + 774 equals exactly 75,515. For fatalities, NWISP reported 1,046 and KSM 1,042 (381 injury deaths plus 661 occupational disease deaths). The difference of 4 is exactly the Yukon 2024 fatality count, and after removing YT the two sources agree. Because KSM correction raises the 2024 ratio from 30.521 to 38.997, the published value was retained and the KSM-corrected 2024 value used as the main sensitivity."

# Results convergence
PARA["Supplementary Table S3 presents convergence and concentration. The sigma series including YT is unbalanced because YT lost-time claims were 0 in 1982–1990, and its rise from 1.626 in 1982–1984 to 1.811 in 2023–2025 (slope +0.00205) mainly reflects sample composition. Excluding YT, sigma was close to flat (1.626 to 1.660; slope −0.00079; 95% CI, −0.00341 to +0.00101). Fatality sigma rose from 1.231 in 1993–1995 to 1.422 in 2023–2025 (slope +0.00313). Beta slopes were 0.0025 (95% CI, −0.0782 to 0.1633) for lost-time claims, 0.0104 through 2023 and 0.1206 for fatalities (95% CI, −0.0508 to 0.3567); all intervals include zero, so no evidence of convergence was found, although power is limited. The top-three share changed from 76.8% to 76.1% and the HHI from 0.2300 to 0.2119."] = \
"Supplementary Table S3 presents convergence and concentration. The sigma series including YT is unbalanced (YT claims were 0 in 1982–1990), and its rise from 1.626 in 1982–1984 to 1.811 in 2023–2025 (slope +0.00205) mainly reflects sample composition. Excluding YT, sigma was close to flat (1.626 to 1.660; slope −0.00079; 95% CI, −0.00341 to +0.00101). Fatality sigma rose from 1.231 in 1993–1995 to 1.422 in 2023–2025 (slope +0.00313). Beta slopes were 0.0025 (95% CI, −0.0782 to 0.1633) for lost-time claims, 0.0104 through 2023 and 0.1206 for fatalities (95% CI, −0.0508 to 0.3567); all intervals include zero, so no evidence of convergence was found, although power is limited. The top-three share changed from 76.8% to 76.1% and the HHI from 0.2300 to 0.2119."

# Results occupation
PARA["For occupation, the top category was trades, transport and equipment operators and related occupations for both fatalities (469, 48.35%) and lost-time claims (85,488, 31.31%), with a structural fatality share of 0.546% and 54.86 per 10,000. Natural resources, agriculture and related production had the highest structural fatality share (1.349%) and count ratio (136.72 per 10,000, with 85 fatalities and 6,217 lost-time claims). The Spearman correlation was 0.273 (0.317 excluding unclassified categories), with three overlapping top-five categories and 43 unclassified fatalities (4.43%). Across the four dimensions, the numbers of overlapping top-five categories were 1, 4, 3 and 3, and the age dimension was inverse in direction. All shares are shares of compensation acceptance counts and were not standardized by employment, labour force age structure or industry composition."] = \
"For occupation, the top category was trades, transport and equipment operators and related occupations for both fatalities (469, 48.35%) and lost-time claims (85,488, 31.31%), with a structural fatality share of 0.546% and 54.86 per 10,000. Natural resources, agriculture and related production had the highest structural fatality share (1.349%) and count ratio (136.72 per 10,000, with 85 fatalities and 6,217 lost-time claims). The Spearman correlation was 0.273 (0.317 excluding unclassified categories), with three overlapping top-five categories and 43 unclassified fatalities (4.43%). Across the four dimensions, top-five overlaps were 1, 4, 3 and 3, and the age dimension was inverse. All shares are shares of compensation acceptance counts and were not standardized by employment, labour force age structure or industry composition."

# Results external
PARA["External comparisons are shown in Supplementary Table S4. From 2011 to 2024, LFS days lost per worker for illness or disability rose in 9 of 10 provinces (median +13.40%) whereas accepted lost-time claims fell in 5 of 10 (median −1.11%), with no positive provincial correlation (Spearman −0.176; Pearson −0.316). With LFS employment as the denominator, accepted lost-time claims fell from 4,382.0 per 100,000 employed persons in 1982 to 1,298.6 in 2025 (−70.37%; −3.43% per year). In 2024 the KSM lost-time injury rate fell from its 2021–2023 average in all 11 jurisdictions with data (−24% to −1%), whereas published NWISP counts for ON and NL rose 99.32% and 86.40% from 2023 and imply 11.96 million and 0.46 million FTE, exceeding LFS employment (8.15 million and 0.25 million); the KSM-corrected counts imply 5.98 million and 0.23 million."] = \
"External comparisons are shown in Supplementary Table S4. From 2011 to 2024, LFS days lost per worker for illness or disability rose in 9 of 10 provinces (median +13.40%) whereas accepted lost-time claims fell in 5 of 10 (median −1.11%), with no positive provincial correlation (Spearman −0.176; Pearson −0.316). With LFS employment as the denominator, accepted lost-time claims fell from 4,382.0 per 100,000 employed persons in 1982 to 1,298.6 in 2025 (−70.37%; −3.43% per year). In 2024 the KSM lost-time injury rate fell from its 2021–2023 average in all 11 jurisdictions with data (−24% to −1%), whereas published NWISP counts for ON and NL rose 99.32% and 86.40% from 2023 and imply 11.96 million and 0.46 million FTE, 1.47 and 1.86 times LFS employment (8.15 million and 0.25 million); the KSM-corrected counts imply 5.98 million and 0.23 million. Based on one-decimal KSM rates, these implied FTE values have rounding intervals of 11.48 to 12.48 million and 0.44 to 0.47 million and assume that the KSM rate and the NWISP count refer to the same FTE base (Supplementary Table S4)."

# Discussion opening
PARA["This methodological audit examined two official acceptance-count series from 12 Canadian workers' compensation jurisdictions. The two series moved in opposite directions in point estimates over the shared window, while the moving-block bootstrap interval for the rise in accepted fatalities included zero. Jurisdictional divergence was wide and no evidence of convergence was found. In 2024, NWISP lost-time claims exceeded KSM by exact two-fold values for two jurisdictions plus one jurisdiction's count, and the jumps did not continue in 2025. In 2025, the two accepted-count distributions showed structural mismatch across age, event, industry and occupation, most clearly in the inverse age pattern. Taken together, the results indicate that the two series record different aspects of the compensation acceptance process and are not interchangeable indicators of work-related injury risk. Independent benchmarks did not indicate that the claims series tracks underlying work absence: LFS work absence rose across provinces while accepted claims were flat or falling, and KSM rates declined in every jurisdiction in 2024 while two published NWISP counts rose sharply."] = \
"This methodological audit examined two official acceptance-count series from 12 Canadian workers' compensation jurisdictions. The two series moved in opposite directions in point estimates, while the bootstrap interval for the rise in accepted fatalities included zero. Jurisdictional divergence was wide and no evidence of convergence was found. In 2024, NWISP lost-time claims exceeded KSM by exact two-fold values for two jurisdictions plus one jurisdiction's count, and the jumps did not continue in 2025. In 2025, the two distributions showed structural mismatch across age, event, industry and occupation, most clearly in the inverse age pattern. Taken together, the two series record different aspects of the compensation acceptance process and are not interchangeable indicators of work-related injury risk. Independent benchmarks did not indicate that the claims series tracks underlying work absence: LFS work absence rose in most provinces while accepted claims fell in half of provinces, and KSM rates declined in every jurisdiction in 2024 while two published NWISP counts rose sharply. LFS absence covers all illness or disability rather than work injuries specifically and serves as context only, not as a direct validation."

# Discussion previous work
PARA["These findings are consistent with previous work. Canadian studies have reported an ageing profile of compensated musculoskeletal injuries,<sup>4</sup> and the claims decline agrees with declines in Canadian claim series and rate analyses.<sup>5,7</sup> The jurisdictional differences are consistent with evidence that provincial eligibility standards and adjudication policies shape claim counts.<sup>7</sup> The concentration of fatalities among the oldest age group and in harmful-substance exposure events is compatible with occupational disease forming the larger component of accepted fatalities, as indicated by the KSM decomposition into injury deaths and occupational disease deaths,<sup>2</sup> although the two components cannot be separated across the full NWISP fatality series. Reporting definitions have been shown to affect apparent trends.<sup>3</sup> Occupational and sex differences in health behaviours<sup>12</sup> and suicide mortality by occupation and industry<sup>13</sup> indicate that worker health differs across occupational groups, and work precarity and employment characteristics are associated with health among long-term care workers.<sup>17</sup> This audit adds an aligned, jurisdiction-by-jurisdiction account of what the two national series can and cannot support."] = \
"These findings are consistent with previous work. Canadian studies have reported an ageing profile of compensated musculoskeletal injuries,<sup>4</sup> and the claims decline agrees with declines in Canadian claim series and rate analyses.<sup>5,7</sup> The jurisdictional differences are consistent with evidence that provincial eligibility standards and adjudication policies shape claim counts.<sup>7</sup> The concentration of fatalities among the oldest age group and harmful-substance exposure is compatible with occupational disease forming the larger component of accepted fatalities, as indicated by the KSM decomposition,<sup>2</sup> although the two components cannot be separated across the NWISP series. Reporting definitions have been shown to affect apparent trends.<sup>3</sup> Occupational and sex differences in health behaviours<sup>12</sup> and suicide mortality by occupation and industry<sup>13</sup> show that worker health differs across occupational groups, and work precarity is associated with health among long-term care workers.<sup>17</sup> This audit adds an aligned, jurisdiction-by-jurisdiction account of what the two series can and cannot support."

# Discussion competing explanations
PARA["Several competing explanations are compatible with the results. First, occupational disease acceptance may be concentrated among older workers; splitting accepted fatalities into injuries and diseases would then place most deaths in the disease component with a markedly older age profile than lost-time claims, consistent with the KSM decomposition but unverifiable over the full series. Second, changes in coverage, exempt industries, acceptance thresholds or claiming behaviour may explain part of the divergence. The wide jurisdictional heterogeneity in both direction and magnitude is compatible with institutional and definitional explanations. Third, economic cycles and industrial structure may contribute, but using LFS employment as an external denominator left the long-run decline intact and steeper. Fourth, the 2024 cross-source difference is more consistent with a data version, duplication or definitional adjustment than with a change in true risk; its testable implication that anomalous values would return to baseline after revision was consistent with 2025 data, although the two-fold relationship remains unexplained."] = \
"Several competing explanations are compatible with the results. First, occupational disease acceptance may be concentrated among older workers; splitting accepted fatalities into injuries and diseases would then place most deaths in the disease component with a markedly older age profile than lost-time claims, consistent with the KSM decomposition but unverifiable over the full series. Second, changes in coverage, exempt industries, acceptance thresholds or claiming behaviour may explain part of the divergence. The wide heterogeneity is compatible with institutional and definitional explanations. Third, economic cycles and industrial structure may contribute, but using LFS employment as an external denominator left the long-run decline intact and steeper. Fourth, the 2024 cross-source difference is more consistent with a data version, duplication or definitional adjustment than with a change in true risk; its testable implication that the anomalous values would not appear in 2025 data was consistent with the 2025 values, although the two-fold relationship remains unexplained."

# Discussion limitations
PARA["This audit has several limitations. The data are acceptance counts, not incidence rates. NWISP provides no full-time-equivalent employment denominator, and the two components of the count ratio are not the same claims. Underreporting differs across jurisdictions and groups, and the estimate of underreporting in Canada cited by Tucker and Keefe reaches about 40%.<sup>2</sup> The LFS benchmark covers all illness or disability absence rather than work injuries and counts employed persons rather than full-time equivalents, and KSM rates were available only for 2024. The 2022 Quebec and 2024 Ontario, Newfoundland and Labrador and Yukon jumps, the 2024 NWISP–KSM difference and the provisional 2025 values have no official public explanation, and historical data may be restated. The fatality table contains 55 X-suppressed cells and the 1993 counts for PE and YT are suppressed, so small-jurisdiction series are incomplete and the convergence tests are descriptive with low power. Jurisdictions differ in coverage and definitional rules, including the non-counting of permanent disability claims without time loss in NL and ON. Finally, the 2025 structure is a single-year cross-section without employment standardization, and ecological analyses cannot support individual inference."] = \
"This audit has several limitations. The data are acceptance counts, not incidence rates. NWISP provides no full-time-equivalent employment denominator, and the two components of the count ratio are not the same claims. Underreporting differs across jurisdictions and groups, and the estimate of underreporting in Canada cited by Tucker and Keefe reaches about 40%.<sup>2</sup> The LFS benchmark covers all illness or disability absence rather than work injuries and counts employed persons rather than full-time equivalents; KSM rates were available only for 2024. The 2022 Quebec and 2024 Ontario, Newfoundland and Labrador and Yukon jumps, the 2024 NWISP–KSM difference and the provisional 2025 values lack official explanations, and historical data may be restated. The fatality table contains 55 X-suppressed cells and the 1993 counts for PE and YT are suppressed, so small-jurisdiction series are incomplete and the convergence tests are descriptive with low power. Jurisdictions differ in coverage and definitional rules, including the non-counting of permanent disability claims without time loss in NL and ON. Finally, the 2025 structure is a single-year cross-section without employment standardization, and ecological analyses cannot support individual inference."

# Discussion implications
PARA["For researchers and data users, this audit indicates that the two administrative series can support trend description and cross-jurisdiction comparison only when analytic choices match what the data record. Because accepted counts are shaped by acceptance practices and definitions, counts, rates and structure are complementary rather than interchangeable. Cross-jurisdiction comparisons require documented definitional boundaries. Trend analyses require source reconciliation and explicit registration of breakpoints and data versions. Comparisons of the two series require recognition that they count different things. The approach used here, aligning the two series, auditing the cross-source difference cell by cell and testing sensitivity to anomalous values, can be transferred to other administrative injury statistics with similar definitional and versioning problems."] = \
"For researchers and data users, the two administrative series can support trend description and cross-jurisdiction comparison only when analytic choices match what the data record. Because accepted counts are shaped by acceptance practices and definitions, counts, rates and structure are complementary rather than interchangeable. Cross-jurisdiction comparisons require documented definitional boundaries, and trend analyses require source reconciliation and explicit registration of breakpoints and data versions. The two series count different things. The approach used here, aligning the two series, auditing the cross-source difference cell by cell and testing sensitivity to anomalous values, can be transferred to other administrative injury statistics with similar definitional and versioning problems."

old_abs = t.split("## Abstract\n\n", 1)[1].split("\n\n**Keywords:**", 1)[0]
t = t.replace(old_abs, NEW_ABS)
for i, (old, new) in enumerate(PARA.items()):
    n = t.count(old)
    assert n == 1, (i, n, old[:80], old[-50:])
    t = t.replace(old, new)

EXTRA = {}
EXTRA["Pension outcomes among injured workers<sup>11</sup> carry the same message: administrative injury statistics are shaped by definitions and institutions."] = "Pension outcomes among injured workers<sup>11</sup> point the same way."
EXTRA["and criticism of lost-time injury rates as institutionally constructed measures.<sup>10</sup>"] = "and criticism of lost-time injury rates as institutionally constructed measures.<sup>10</sup>"
EXTRA["This methodological audit addresses national trends and jurisdictional divergence, the 2024 cross-source difference and anomalous values, the 2025 four-dimension structure, and whether independent benchmarks corroborate the counts."] = "This audit addresses national trends and jurisdictional divergence, the 2024 cross-source difference and anomalous values, the 2025 four-dimension structure, and independent benchmark corroboration."
EXTRA["In the fatality table, cells with values of 3 or less are suppressed as X (55 cells: PE 21, YT 25, NT/NU 9). X cells were treated as missing, not zero."] = "In the fatality table, cells with values of 3 or less are suppressed as X (55 cells: PE 21, YT 25, NT/NU 9) and treated as missing, not zero."
EXTRA["Pearson correlations of log levels (1993–2025) and year-to-year log changes (1994–2025) were also estimated."] = "Pearson correlations of log levels and log changes were estimated."
EXTRA["Convergence was assessed as sigma convergence (standard deviation of ln values across positive jurisdictions, balanced 11-jurisdiction sample excluding YT as reference) and beta convergence (regression of log growth on initial log level; 95% CI from 10,000 jurisdiction resamples). Concentration was described by the top-three jurisdiction share and the Herfindahl-Hirschman index (HHI)."] = "Convergence was assessed as sigma convergence (standard deviation of ln values across positive jurisdictions, balanced 11-jurisdiction sample excluding YT as reference) and beta convergence (regression of log growth on initial log level; 95% CI from 10,000 jurisdiction resamples). Concentration used the top-three share and the Herfindahl-Hirschman index (HHI)."
EXTRA["Data versions, X suppression, the 2024 cross-source difference and anomalous breakpoints are disclosed in the Results and Discussion."] = "Data versions, X suppression, the 2024 cross-source difference and breakpoints are disclosed in Results and Discussion."
EXTRA["National trends and the fatality-to-lost-time-claim count ratio are shown in Table 1 and Figure 1. The ratio is an administrative ratio, not a risk measure. Accepted lost-time claims fell from 479,558 in 1982 to 273,076 in 2025, a cumulative decline of 43.06%, with a log-linear annual change of −2.05% (moving-block bootstrap 95% CI, −3.21% to −1.47%; R² = 0.7600). The peak was in 1989 (620,979) and the trough in 2015 (232,629). Over the shared window, lost-time claims fell from 424,848 in 1993 to 273,076 in 2025 (−35.72%; −1.50% per year; 95% CI, −2.98% to −0.57%; R² = 0.5528), while accepted fatalities rose in point estimates from 758 in 1993 to 970 in 2025 (+27.97%; +0.81% per year; 95% CI, −0.12% to +1.34%; R² = 0.4572), with a peak in 2005 (1,098) and a trough in 1996 (703)."] = "National trends and the fatality-to-lost-time-claim count ratio are shown in Table 1 and Figure 1. The ratio is an administrative ratio, not a risk measure. Accepted lost-time claims fell from 479,558 in 1982 to 273,076 in 2025, a decline of 43.06%, with a log-linear annual change of −2.05% (moving-block bootstrap 95% CI, −3.21% to −1.47%; R² = 0.7600). Peaks and troughs were 620,979 in 1989 and 232,629 in 2015. Over the shared window starting in 1993, lost-time claims fell to 273,076 in 2025 (−35.72%; −1.50% per year; 95% CI, −2.98% to −0.57%; R² = 0.5528), while accepted fatalities rose in point estimates from 758 in 1993 to 970 in 2025 (+27.97%; +0.81% per year; 95% CI, −0.12% to +1.34%; R² = 0.4572), peaking at 1,098 in 2005 and troughing at 703 in 1996."
EXTRA["Among the 10 jurisdictions with numeric fatality endpoints, fatalities rose in 5 and fell in 5: NL +54.55%, QC +91.79%, ON +8.56%, AB +87.01% and BC +11.29% increased, whereas NS −32.50%, NB −7.14%, MB −40.00%, SK −18.18% and NT/NU −20.00% decreased."] = "Among the 10 jurisdictions with numeric fatality endpoints, fatalities rose in 5 and fell in 5, with the largest increases in QC (+91.79%) and AB (+87.01%) and declines in MB (−40.00%) and NS (−32.50%)."
EXTRA["Because KSM correction raises the 2024 ratio from 30.521 to 38.997, the published value was retained and the KSM-corrected 2024 value used as the main sensitivity."] = "Because KSM correction raises the 2024 ratio from 30.521 to 38.997, the published value was retained and the KSM-corrected value used as the main sensitivity."
EXTRA["Mismatch refers only to rank-order inconsistency of the two acceptance count distributions, not to a difference in risk, and count ratios per 10,000 are not the same claims."] = "Mismatch refers only to rank-order inconsistency of the two acceptance-count distributions, not to risk, and count ratios per 10,000 are not the same claims."
EXTRA["All shares are shares of compensation acceptance counts and were not standardized by employment, labour force age structure or industry composition."] = "Shares are shares of compensation acceptance counts and were not standardized by employment, age structure or industry composition."
EXTRA["This methodological audit examined two official acceptance-count series from 12 Canadian workers' compensation jurisdictions."] = "This audit examined two official acceptance-count series from 12 Canadian jurisdictions."
EXTRA["consistent with the KSM decomposition but unverifiable over the full series."] = "consistent with the KSM decomposition but unverifiable across the series."
EXTRA["The approach used here, aligning the two series, auditing the cross-source difference cell by cell and testing sensitivity to anomalous values, can be transferred to other administrative injury statistics with similar definitional and versioning problems."] = "The approach used here, aligning the two series, auditing the cross-source difference and testing sensitivity to anomalous values, can be transferred to other administrative injury statistics with similar definitional and versioning problems."
for i, (old, new) in enumerate(EXTRA.items()):
    n = t.count(old)
    assert n == 1, ("extra", i, n, old[:80], old[-50:])
    t = t.replace(old, new)

EXTRA2 = {
    "Independent benchmarks did not indicate that the claims series tracks underlying work absence: LFS work absence rose in most provinces while accepted claims fell in half of provinces, and KSM rates declined in every jurisdiction in 2024 while two published NWISP counts rose sharply. LFS absence covers all illness or disability rather than work injuries specifically and serves as context only, not as a direct validation.":
    "Independent benchmarks did not indicate that the claims series tracks underlying work absence: LFS work absence rose in most provinces while accepted claims fell in half of provinces, and KSM rates declined in every jurisdiction in 2024 while two published NWISP counts rose sharply. LFS absence covers all illness or disability, not work injuries, and serves as context only.",
    "Taken together, the two series record different aspects of the compensation acceptance process and are not interchangeable indicators of work-related injury risk.":
    "Taken together, the two series record different aspects of the compensation acceptance process and are not interchangeable indicators of injury risk.",
    "The data are acceptance counts, not incidence rates. NWISP provides no full-time-equivalent employment denominator, and the two components of the count ratio are not the same claims. Underreporting differs across jurisdictions and groups, and the estimate of underreporting in Canada cited by Tucker and Keefe reaches about 40%.<sup>2</sup>":
    "The data are acceptance counts, not incidence rates; NWISP provides no full-time-equivalent employment denominator, and the components of the count ratio are not the same claims. Underreporting differs across jurisdictions and groups, and the Canadian estimate cited by Tucker and Keefe reaches about 40%.<sup>2</sup>",
    "so small-jurisdiction series are incomplete and the convergence tests are descriptive with low power.":
    "so small-jurisdiction series are incomplete and convergence tests are descriptive with low power.",
    "Based on one-decimal KSM rates, these implied FTE values have rounding intervals of 11.48 to 12.48 million and 0.44 to 0.47 million and assume that the KSM rate and the NWISP count refer to the same FTE base (Supplementary Table S4).":
    "Based on one-decimal KSM rates, the implied FTE intervals are 11.48 to 12.48 million and 0.44 to 0.47 million, assuming that the KSM rate and the NWISP count share the same FTE base (Supplementary Table S4).",
    "The concentration of fatalities among the oldest age group and harmful-substance exposure is compatible with occupational disease forming the larger component of accepted fatalities, as indicated by the KSM decomposition,<sup>2</sup> although the two components cannot be separated across the NWISP series.":
    "The concentration of fatalities among the oldest age group and harmful-substance exposure is compatible with occupational disease forming the larger component of accepted fatalities, as indicated by the KSM decomposition,<sup>2</sup> although the two components cannot be separated in NWISP.",
    "would then place most deaths in the disease component with a markedly older age profile than lost-time claims":
    "would then place most deaths in the disease component with a much older age profile than lost-time claims",
    "its testable implication that the anomalous values would not appear in 2025 data was consistent with the 2025 values":
    "its testable implication that the anomalous values would not appear in 2025 was consistent with the 2025 values",
    "Table 3 compares the 2024 NWISP and KSM values jurisdiction by jurisdiction, and Supplementary Table S5 gives both-source values":
    "Table 3 compares the 2024 NWISP and KSM values, and Supplementary Table S5 gives both-source values",
    "For the 2025 structure, counts and shares, within-category structural fatality shares":
    "For the 2025 structure, counts, shares, within-category structural fatality shares",
    "An accepted lost-time claim is a work-related injury or disease accepted by a compensation agency that caused lost work time.":
    "An accepted lost-time claim is a work-related injury or disease accepted by a compensation agency that caused lost time.",
    "Interval estimates are unadjusted crude precision estimates of series fluctuation rather than probability-based inference.":
    "Intervals are unadjusted crude precision estimates of series fluctuation, not probability-based inference.",
    "The 2026 report by Tucker and Keefe compared AWCBC and Key Statistical Measures (KSM) data for 2020 to 2024 and cited an estimate that underreporting of work injuries in Canada may reach about 40%.<sup>2</sup>":
    "The 2026 report by Tucker and Keefe compared AWCBC and Key Statistical Measures (KSM) data for 2020 to 2024 and cited an estimate that underreporting in Canada may reach about 40%.<sup>2</sup>",
    "and the claims decline agrees with declines in Canadian claim series and rate analyses.<sup>5,7</sup>":
    "and the claims decline agrees with Canadian claim series and rate analyses.<sup>5,7</sup>",
    "LFS absence covers all illness or disability, not work injuries specifically, and serves only as a contextual benchmark.":
    "LFS absence covers all illness or disability, not work injuries specifically, and serves only as context.",
    "The fatality-to-lost-time-claim count ratio rose from 17.842 (95% CI, 16.615 to 19.159) in 1993 to 35.521 (95% CI, 33.351 to 37.833) in 2025":
    "The ratio rose from 17.842 (95% CI, 16.615 to 19.159) in 1993 to 35.521 (95% CI, 33.351 to 37.833) in 2025",
    "For occupation, the top category was trades, transport and equipment operators and related occupations for both fatalities (469, 48.35%) and lost-time claims (85,488, 31.31%), with a structural fatality share of 0.546% and 54.86 per 10,000.":
    "For occupation, trades, transport and equipment operators and related occupations ranked first for both fatalities (469, 48.35%) and lost-time claims (85,488, 31.31%), with a structural fatality share of 0.546% and 54.86 per 10,000.",
    "NL and ON do not count permanent disability claims without time loss":
    "NL and ON exclude permanent disability claims without time loss",
    "For researchers and data users, the two administrative series can support trend description and cross-jurisdiction comparison only when analytic choices match what the data record.":
    "For researchers and data users, the two series support trend description and cross-jurisdiction comparison only when analytic choices match what the data record.",
    "can be transferred to other administrative injury statistics with similar definitional and versioning problems.":
    "transfers to other administrative injury statistics with similar definitional and versioning problems.",
}
for i, (old, new) in enumerate(EXTRA2.items()):
    n = t.count(old)
    assert n == 1, ("extra2", i, n, old[:80], old[-50:])
    t = t.replace(old, new)


# ---------------------------------------------------------------- build v4 manuscript
D3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势")
D2 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-AWCBC索赔死亡趋势")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round015_awcbc\retreat_r04")
V3 = D3 / "Manuscript_en_v3_HealthReports.md"
OUT = D3 / "Manuscript_en_v4_HealthReports.md"
META = SRC / "build_en_v4_healthreports_meta.json"

V3_SHA_EXPECTED = "28d0188343b9e09ccbfd61994e798f37845de38b6a41bb3bb26b45ff1a2491df"
assert hashlib.sha256(V3.read_bytes()).hexdigest() == V3_SHA_EXPECTED

HEADER_OLD = "> English manuscript v3 (Health Reports, Methodological Insights; U3 external validation)"
HEADER_NEW = "> English manuscript v4 (Health Reports, Methodological Insights; U4 gate revisions after v3)"
assert t.count(HEADER_OLD) == 1
t = t.replace(HEADER_OLD, HEADER_NEW)
t = t.replace("\r\n", "\n")
OUT.write_text(t, encoding="utf-8", newline="\n")
sha_v4 = hashlib.sha256(OUT.read_bytes()).hexdigest()

# ---------------------------------------------------------------- Supplementary Table S5
crosswalk = list(csv.DictReader(io.open(D2 / "ksm_2024_crosswalk.csv", encoding="utf-8")))
ltc_panel = list(csv.DictReader(io.open(D2 / "ltc_jurisdiction_year_panel.csv", encoding="utf-8")))
fat_panel = list(csv.DictReader(io.open(D2 / "fatality_jurisdiction_year_panel.csv", encoding="utf-8")))
assert len(crosswalk) == 12
ltc2024 = {r["jurisdiction"]: int(r["lost_time_claims"]) for r in ltc_panel if r["year"] == "2024"}
fat2024 = {r["jurisdiction"]: int(r["fatalities"]) for r in fat_panel if r["year"] == "2024"}
ORDER = ["NL", "PE", "NS", "NB", "QC", "ON", "MB", "SK", "AB", "BC", "NT/NU", "YT"]
assert all(c["jurisdiction"] in ORDER for c in crosswalk)
rows = []
for j in ORDER:
    c = next(x for x in crosswalk if x["jurisdiction"] == j)
    nw_ltc = int(c["nwisp_2024_ltc"])
    assert nw_ltc == ltc2024[j], (j, nw_ltc, ltc2024[j])
    nw_fat = int(c["nwisp_2024_fatalities"])
    assert nw_fat == fat2024[j], (j, nw_fat, fat2024[j])
    rows.append(c)

# checks on lost-time claims
ksm_ltc = [int(c["ksm_2024_ltc"]) for c in rows if c["ksm_2024_ltc"]]
assert len(ksm_ltc) == 11
nat_nw_ltc = sum(int(c["nwisp_2024_ltc"]) for c in rows)
assert nat_nw_ltc == 342714
nat_ksm_ltc = sum(ksm_ltc)
assert nat_ksm_ltc == 267199
assert nat_nw_ltc - nat_ksm_ltc == 75515
identical_ltc = [c["jurisdiction"] for c in rows if c["ksm_2024_ltc"] and int(c["ksm_2024_ltc"]) == int(c["nwisp_2024_ltc"])]
assert len(identical_ltc) == 9, identical_ltc
assert sorted(identical_ltc) == sorted(["PE", "NS", "NB", "QC", "MB", "SK", "AB", "BC", "NT/NU"])
diff_ltc = [c for c in rows if c["ksm_2024_ltc"] and int(c["ksm_2024_ltc"]) != int(c["nwisp_2024_ltc"])]
assert [(c["jurisdiction"], int(c["ltc_difference_nwisp_minus_ksm"]), float(c["ratio_nwisp_to_ksm"])) for c in diff_ltc] == [("NL", 2960, 2.0), ("ON", 71781, 2.0)]
yt = next(c for c in rows if c["jurisdiction"] == "YT")
assert yt["ksm_2024_ltc"] == "" and int(yt["nwisp_2024_ltc"]) == 774
assert 71781 + 2960 + 774 == 75515

# checks on fatalities
assert len(fat2024) == 12 and fat2024["YT"] == 4
assert sum(fat2024.values()) == 1046
assert sum(int(c["nwisp_2024_fatalities"]) for c in rows) == 1046
ksm_inj = sum(int(c["ksm_2024_injury_fatalities"]) for c in rows if c["ksm_2024_injury_fatalities"])
ksm_dis = sum(int(c["ksm_2024_disease_fatalities"]) for c in rows if c["ksm_2024_disease_fatalities"])
ksm_fat = sum(int(c["ksm_2024_fatalities_total"]) for c in rows if c["ksm_2024_fatalities_total"])
assert (ksm_inj, ksm_dis, ksm_fat) == (381, 661, 1042)
assert 1046 - 1042 == 4
identical_fat = [c["jurisdiction"] for c in rows if c["ksm_2024_fatalities_total"] and int(c["ksm_2024_fatalities_total"]) == int(c["nwisp_2024_fatalities"])]
assert len(identical_fat) == 11 and "YT" not in identical_fat and "YT" in yt["jurisdiction"]
assert yt["ksm_2024_fatalities_total"] == "" and yt["ksm_2024_injury_fatalities"] == "" and yt["ksm_2024_disease_fatalities"] == ""
assert round(342714 / 267199, 3) == 1.283
assert round(1046 / 1042, 3) == 1.004

def fmt_int(v):
    return "{:,}".format(v)

s5_lines = []
s5_lines.append("# Supplementary Material · Health Reports · Table S5")
s5_lines.append("")
s5_lines.append("**Companion manuscript:** `Manuscript_en_v4_HealthReports.md` (Health Reports, Methodological Insights; R-04 U4 v4; SHA-256 `%s`)." % sha_v4)
s5_lines.append("")
s5_lines.append("Supplementary Table S5 Jurisdiction-level comparison of 2024 lost-time claims and fatalities in NWISP and KSM across all 12 jurisdictions")
s5_lines.append("")
s5_lines.append("| Jurisdiction | NWISP 2024 lost-time claims | KSM 2024 lost-time claims | Difference | Ratio | NWISP 2024 fatalities | KSM 2024 injury fatalities | KSM 2024 occupational disease fatalities | KSM 2024 fatalities, total | Difference | Ratio |")
s5_lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
for c in rows:
    j = c["jurisdiction"]
    nw_ltc = int(c["nwisp_2024_ltc"])
    ksm_l = c["ksm_2024_ltc"]
    d_l = c["ltc_difference_nwisp_minus_ksm"]
    r_l = c["ratio_nwisp_to_ksm"]
    nw_f = int(c["nwisp_2024_fatalities"])
    kf_i = c["ksm_2024_injury_fatalities"]
    kf_d = c["ksm_2024_disease_fatalities"]
    kf_t = c["ksm_2024_fatalities_total"]
    if ksm_l:
        diff_l_s = fmt_int(int(d_l))
        if int(d_l) == 0:
            ratio_l_s = "1.000"
        else:
            ratio_l_s = "%.3f" % float(r_l)
        ltc_ksm_s = fmt_int(int(ksm_l))
    else:
        diff_l_s = fmt_int(nw_ltc)
        ratio_l_s = "Not applicable"
        ltc_ksm_s = "No data"
    if kf_t:
        kft_s = fmt_int(int(kf_t))
        kfi_s = fmt_int(int(kf_i))
        kfd_s = fmt_int(int(kf_d))
        diff_f_s = "0"
        ratio_f_s = "1.000"
    else:
        kft_s = kfi_s = kfd_s = "No data"
        diff_f_s = str(nw_f)
        ratio_f_s = "Not applicable"
    s5_lines.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
        j, fmt_int(nw_ltc), ltc_ksm_s, diff_l_s, ratio_l_s, str(nw_f), kfi_s, kfd_s, kft_s, diff_f_s, ratio_f_s))
s5_lines.append("| National | %s | %s | %s | 1.283 | %s | %s | %s | %s | %d | 1.004 |" % (
    fmt_int(nat_nw_ltc), fmt_int(nat_ksm_ltc), fmt_int(nat_nw_ltc - nat_ksm_ltc),
    fmt_int(1046), fmt_int(ksm_inj), fmt_int(ksm_dis), fmt_int(ksm_fat), 1046 - 1042))
s5_lines.append("")
s5_lines.append("Note: NWISP 2024 values are from AWCBC NWISP Table 1 (lost-time claims) and Table 22 (fatalities); KSM 2024 values are from Table 2 (page 16) of the 2026 report by Tucker and Keefe, with injury and occupational disease fatality components. KSM values for Yukon are not reported. Difference is NWISP minus KSM; ratio is NWISP divided by KSM. For lost-time claims, 9 of the 12 jurisdictions had identical values in both sources, Ontario and Newfoundland and Labrador published exactly twice the KSM values, and Yukon appeared only in NWISP, so 71,781 + 2,960 + 774 = 75,515. For fatalities, 11 jurisdictions had identical values and the difference of 4 equals the Yukon 2024 NWISP fatality count (4). National ratios are 1.283 for lost-time claims and 1.004 for fatalities (1,046 vs 1,042).")
s5_lines.append("")

S5 = D3 / "Supplementary_Table_S5_HealthReports.md"
S5.write_text("\n".join(s5_lines), encoding="utf-8", newline="\n")
sha_s5 = hashlib.sha256(S5.read_bytes()).hexdigest()

# ---------------------------------------------------------------- update S2/S3/S4
PTR_OLD_S2 = "**Companion manuscript:** `Manuscript_en_v3_HealthReports.md` (Health Reports, Methodological Insights; R-04 U2 tables, companion pointer updated in U3; SHA-256 `%s`)." % V3_SHA_EXPECTED
PTR_OLD_S3 = "**Companion manuscript:** `Manuscript_en_v3_HealthReports.md` (Health Reports, Methodological Insights; R-04 U2 tables, companion pointer updated in U3; SHA-256 `%s`)." % V3_SHA_EXPECTED
PTR_NEW = "**Companion manuscript:** `Manuscript_en_v4_HealthReports.md` (Health Reports, Methodological Insights; R-04 U4 v4; SHA-256 `%s`)." % sha_v4

def update_sup(path, old_ptr=None):
    txt = io.open(path, encoding="utf-8").read().replace("\r\n", "\n")
    lines = txt.splitlines()
    ptr_idx = [i for i, l in enumerate(lines) if l.startswith("**Companion manuscript:**")]
    assert len(ptr_idx) == 1, (path, ptr_idx)
    lines[ptr_idx[0]] = PTR_NEW
    return "\n".join(lines) + "\n"

S2 = D3 / "Supplementary_Table_S2_HealthReports.md"
s2 = update_sup(S2, PTR_OLD_S2)
old_s2_note = "and for the 1993–2023 fatality scenario it was −0.28% to +1.62%."
assert s2.count(old_s2_note) == 1
if "The 1993–2019 scenario is a pre-pandemic window." not in s2:
    s2 = s2.replace(old_s2_note, old_s2_note + " The 1993–2019 scenario is a pre-pandemic window.")
S2.write_text(s2, encoding="utf-8", newline="\n")

S3 = D3 / "Supplementary_Table_S3_HealthReports.md"
s3 = update_sup(S3, PTR_OLD_S3)
S3.write_text(s3, encoding="utf-8", newline="\n")

S4 = D3 / "Supplementary_Table_S4_HealthReports.md"
v3_sha_s4 = V3_SHA_EXPECTED
s4 = io.open(S4, encoding="utf-8").read().replace("\r\n", "\n")
old_ptr_s4 = [l for l in s4.splitlines() if l.startswith("**Companion manuscript:**")]
assert len(old_ptr_s4) == 1
s4 = s4.replace(old_ptr_s4[0], PTR_NEW)
old_s4_note = "Provincial changes are calculated within jurisdiction from unrounded published values; medians and ranges are across the 10 provinces."
assert s4.count(old_s4_note) == 1
if "LFS absence covers all illness or disability, not work injuries specifically, and serves as context only." not in s4:
    s4 = s4.replace(old_s4_note, old_s4_note + " LFS absence covers all illness or disability, not work injuries specifically, and serves as context only.")
S4.write_text(s4, encoding="utf-8", newline="\n")

sup_hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
              for p in (S2, S3, S4, S5)}

# ---------------------------------------------------------------- counts + meta
def cw(text):
    text = re.sub(r"<sup>[^<]+</sup>", " 1 ", text)
    return len(re.findall(r"[A-Za-z0-9][^\s]*", text))

ab = t.split("## Abstract\n\n", 1)[1].split("\n\n**Keywords:**", 1)[0]
labs = ["**Background:**", "**Data and methods:**", "**Results:**", "**Interpretation:**"]
ab_clean = ab
for l in labs:
    ab_clean = ab_clean.replace(l, "")
wta = t.split("## What this paper adds", 1)[1].split("## Introduction", 1)[0]
main = t.split("## Introduction", 1)[1].split("## Data Availability Statement", 1)[0]
kept = []
for l in main.splitlines():
    s = l.strip()
    if not s or s.startswith("#") or s.startswith("|") or s.startswith("Note:"):
        continue
    if re.match(r"^Table \d+ [A-Z]", s):
        continue
    kept.append(s)
main_words = cw(" ".join(kept))
wta_words = cw(wta)
meta = {
    "output": str(OUT),
    "output_bytes": OUT.stat().st_size,
    "output_sha256": sha_v4,
    "lines": len(t.splitlines()),
    "chars_lf": len(t),
    "abstract_words_without_labels": cw(ab_clean),
    "abstract_words_with_labels": cw(ab),
    "manuscript_word_limit_3500_excl_abstract_keywords_tables_refs_plus_wta_box": main_words + wta_words,
    "main_text_words": main_words,
    "what_this_paper_adds_words": wta_words,
    "main_tables": len(re.findall(r"^Table \d+ [A-Z]", t, flags=re.M)),
    "figures": len(re.findall(r"^\*\*Figure \d\*\*", t, flags=re.M)),
    "references": len([l for l in t.split("## References", 1)[1].split("## Figure Legends", 1)[0].splitlines() if re.match(r"^\d+\.\s", l.strip())]),
    "v3_sha256": V3_SHA_EXPECTED,
    "supplementary_hashes": sup_hashes,
    "s5_sha256": sha_s5,
}
META.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(meta, ensure_ascii=False, indent=2))
