# 英文 STROBE 清单与补充表 S1（AJIM v1）制作与核验记录

> 日期：2026-12-27 ｜ 候选：round-015 候选 3（加拿大 12 个工伤补偿辖区受理失时索赔与受理死亡，1982 至 2025）｜ 拟投 American Journal of Industrial Medicine（AJIM）｜ 主文件：Manuscript_en_v1_AJIM.md（盲审稿，272 行，SHA-256 18498adbe4accb7477ed99423b7a9bdda1ff39cf9f297d8f95e681b1e11efa77，未改）

## 一、交付文件

- `STROBE_checklist_en_v1_AJIM.md`（14,364 字节，74 行，SHA-256 72e7e37fe12500be317e2d23a99092afeb7e7c5c2517c7306712d7d744676424）
- `Supplementary_Table_S1_data_screening_flow_en_v1_AJIM.md`（6,641 字节，43 行，SHA-256 2cbf7589bc5a3a6becd290b59f40b12227e44cec0b446107c7e2c36c4eb12a3f）
- 独立核验脚本：`_src/round015_awcbc/alt_journal/verify_strobe_en_v1_ajim.py`
- 核验结果：`_src/round015_awcbc/alt_journal/verify_strobe_en_v1_ajim.json`（191 项检查 0 失败）
- 门禁执行脚本：`_src/round015_awcbc/alt_journal/run_gates_strobe_s1_ajim.py`

## 二、STROBE 清单结果

- 清单来源：STROBE Statement 观察性研究合并清单，22 个编号条目展开 34 个子项，方法学原始文献为 von Elm 等 2008（DOI 10.1016/j.jclinepi.2007.11.008，主文件参考文献 [19]）。
- 逐项结果：Reported 28、Partial 1、Not applicable 5，全部子项 34。适用子项 29 个，已报告覆盖率 28/29＝96.6%，达到 ≥95% 要求。
- Partial 项为 1a：英文题名 L3 与摘要 L9–L17 描述了长期趋势与结构分析，但未用通用术语标明研究设计。研究设计仅在 Methods L53 表述为 descriptive ecological analysis。下一版应在摘要 Methods L11 补 design 术语，当前摘要 245 词含标签 249 词，上限 250 词，改动须同时压缩以守住上限。
- 5 个不适用子项及理由：6b 非匹配设计，2024 年 NWISP 与 KSM 对照为汇总单元核对。12b 未做亚组或交互检验。12d 使用公开汇总行政统计全量数据，无个体抽样、权重或复杂方差估计。14c 无个体随访，为年度重复横断面汇总。16c 未估计相对风险，无绝对风险换算。
- 行号锚点覆盖主文件 L3 至 L272 与独立 Title Page L21、L33。独立核验逐项核对 34 行表体与关键锚点关键词，191 项 0 失败。

## 三、补充表 S1 结果

- 以结构化筛选表与流程框图替代个体水平入选流程图，对应 STROBE 13a、13b、13c，列明 6 个步骤的单元数、纳入数值数、X 抑制、排除原因与用途。
- 数值与 `阶段2-AWCBC索赔死亡趋势/build_meta.json`、`results_stage2.json` 及 `阶段3-AWCBC索赔死亡趋势/bootstrap_v3_results.json` 的 `flow_counts` 逐项复核：Table 1 为 528 格、528 个数值、0 个 X，Table 22 为 396 格、341 个数值、55 个 X（PE 21、YT 25、NT/NU 9），2024 年双来源核对为 9 一致、2 差异（ON 与 NL 各 2.000 倍）、1 缺失（YT），14 个敏感性场景（失时索赔 10 个、受理死亡 4 个），2025 年结构为 4 维度 54 类目、48 个双数值类目、4 个死亡 X 类目、2 个死亡页签未列类目，区间估计为 5 个全国趋势窗口、3 条 σ 趋势序列、3 个 β 收敛回归、4 个年份计数比及比值变化，随机种子 20261226，10,000 次重抽样，移动块长度 4 年，Newey-West 滞后 3 年。
- 主文件 L35 已引用 Supplementary Table S1，与本表对应，13c 由本表与流程框图闭合。

## 四、门禁与未改范围

- `writing_check`：STROBE 清单与 S1 表均通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）。
- `gate_text`：两件均 FAIL 0 / WARN 0。
- `writing-gate`：STROBE 清单 PASS（AI 率 59.1 low，防御性 4 处均为 limitation 标记，无阻断无警告），S1 表 PASS_WITH_WARN（AI 率 62.5 low，无阻断无 AI 腔，偏高来自纯数值与结构化表格重复行）。
- `paper_quality_gate.py` 复跑 PASS 100/100（创新性 40/40、学术性 30/30、论文质量 30/30）。
- 日志在 `_src/round015_awcbc/alt_journal/`：writing_check_strobe_en_v1_ajim.txt、gate_text_strobe_en_v1_ajim.txt、writing_gate_strobe_en_v1_ajim.txt、writing_check_supp_table_s1_en_v1_ajim.txt、gate_text_supp_table_s1_en_v1_ajim.txt、writing_gate_supp_table_s1_en_v1_ajim.txt、paper_quality_gate_strobe_s1_ajim.txt。
- 未改 `Manuscript_en_v1_AJIM.md`（SHA-256 18498adb…1efa77 未变）、`Title_Page_AJIM_v1.md`、中文 v5、图件、阶段 1 与阶段 2 文件、STROBE 中文清单、数字对账、创新性评估、目标刊推荐、本刊自引核验、公开仓库、投稿台账与投稿锁，未投稿，未推飞书。

## 五、下一步

- 处理 1a Partial：出 Manuscript_en_v2_AJIM.md，在摘要 Methods 补研究设计通用术语并守住 250 词上限，同步重编行号、STROBE 清单与数字对账。
- 随后按源 CSV 重绘英文黑白图 1 至 3，生成 AJIM COI Disclosure Form，再进入门 B 至少 3 家不同厂商独立对抗审稿与复评。
