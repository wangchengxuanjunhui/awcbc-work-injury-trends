# R-04 内容升级 U3：独立外部验证与稳健性汇总（2026-12-30）

- 对象：退稿处理车道 R-04，阶段 3-AWCBC索赔死亡趋势（AWCBC NWISP 受理失时索赔 1982–2025 与受理死亡 1993–2025 测量审计），改投首选 Health Reports（Methodological Insights），R-04 第③步内容升级 U3。
- 新稿：阶段3-AWCBC索赔死亡趋势/Manuscript_en_v3_HealthReports.md（194 行、38,749 字节、SHA-256 `28d0188343b9e09ccbfd61994e798f37845de38b6a41bb3bb26b45ff1a2491df`）。
- 新增补充表：阶段3-AWCBC索赔死亡趋势/Supplementary_Table_S4_HealthReports.md（6,744 字节、SHA-256 `ef99f6ec9a0f031a80c8641141660eb36b7f180e6ea0c52638b25649daadb560`），Panel A 至 Panel D 四个面板。
- 外部数据与脚本：`_src/round015_awcbc/retreat_r04/external_lfs/14100463.csv` 与 `14100327.csv`，脚本 `_src/round015_awcbc/retreat_r04/upgrade_U3_external_validation.py`，结果 `upgrade_U3_external_validation.json`（SHA-256 `8d8e88f6de671372a0b43dfd08a61f9e8a2ad1ef0b672b475982782dc13f29bd`）。
- 构建与核验：`make_draft_v3_healthreports.py`、`build_en_v3_healthreports.py`（meta `build_en_v3_healthreports_meta.json`）、`verify_en_v3_healthreports.py`（`verify_en_v3_healthreports.json`）。
- 核验结果：升级外部验证脚本 39 项断言 0 失败 PASS，v3 稿件核验 55 项断言 0 失败 PASS，创新性重评 36/40，writing_check 与 gate_text 均通过（日志见 `_src/round015_awcbc/retreat_r04/`）。

## 一、外部数据来源与核验

1. Statistics Canada Table 14-10-0463-01，Work absence of full-time employees by geography, annual，2011–2025，DOI 10.25318/1410046301-eng，2026-12-30 从 `https://www150.statcan.gc.ca/n1/tbl/csv/14100463-eng.zip` 下载（282,457 字节，SHA-256 `1960c0cdd8fe6aad29ca7cc72a46e2f06130abee21a98395c3ed39462b84e5d4`），取 Total - Gender 与 10 省，指标为病伤缺勤天数（Days lost per worker in a year, illness or disability）与病伤缺勤率（Inactivity rate, illness or disability），领地不在 LFS 覆盖范围。
2. Statistics Canada Table 14-10-0327-01，Labour force characteristics by sex and detailed age group, annual，1976–2025，DOI 10.25318/1410032701-eng，2026-12-30 从 `https://www150.statcan.gc.ca/n1/tbl/csv/14100327-eng.zip` 下载（5,499,240 字节，SHA-256 `6c13ce1dd34c507ad84c37dbea52dabb38c72f2db893260e0966e4b789b4445f`），取 15 岁及以上、Total - Gender 的年度就业人数。
3. Tucker 与 Keefe 2026 报告 PDF（SHA-256 `df2c876e2659e643a1e50bbdfd0d4426a2b71256a3456fa50166f829338cc3af`，与阶段 2 记录的源文件哈希一致），Table 10（第 24 页）的 2024 年 KSM 失时伤害率与 2021–2023 年均率，11 行逐行回 PDF 第 24 页文本核对通过。
4. 三项外部对照均只读冻结输入，NWISP 面板与 KSM 2024 交叉表来自阶段 2，未改任何原始数据。LFS 缺勤表与就业表均为官方公开汇总表，不涉及个体数据。

## 二、外部对照一（EV1）：LFS 省级病伤缺勤与受理失时索赔

1. 主窗口 2011 至 2024 年（2024 年 NWISP 用 KSM 校正值）：10 省受理失时索赔 5 省下降、5 省上升，中位变化 −1.11%，区间 −32.39%（SK）至 +26.66%（ON）。同期 LFS 病伤缺勤天数 9 省上升（仅 PE −2.41%），中位变化 +13.40%，区间 −2.41% 至 +30.77%（AB）。LFS 病伤缺勤率同向，9 省上升，中位 +13.99%。
2. 省级变化相关：NWISP 变化与 LFS 缺勤天数变化的 Spearman 秩相关 −0.176，Pearson 相关 −0.316，非同向正相关。
3. 窗口敏感性：2011 至 2023 年 LFS 缺勤天数 10/10 省上升，中位 +12.87%，NWISP 5/10 省下降，中位 −2.07%，Spearman −0.200，Pearson −0.244。2011 至 2024 年若用未校正的发布值，NWISP 4/10 省下降，中位 +5.04%，Spearman +0.152，Pearson +0.094，该窗口受 2024 年异常值影响。2011 至 2025 年 LFS 缺勤天数 10/10 省上升，中位 +14.45%，NWISP 5/10 省下降，中位 +0.56%，Spearman +0.115，Pearson +0.045。
4. 全国层面 2011 至 2024 年 NWISP 受理失时索赔 +7.09%（249,511 至 267,199），LFS 病伤缺勤天数 +15.38%（7.8 至 9.0 天），缺勤率 +16.13%（3.1% 至 3.6%）。
5. 解读边界：LFS 缺勤覆盖全部病伤而非仅工伤，属于独立外部基准。若受理计数直接反映病伤缺勤变化，省级变化应同向正相关。实测缺勤普遍上升而受理计数多为下降且相关为负，方向与“受理计数记录受理与申报过程”这一测量审计解释一致。

## 三、外部对照二（EV2）：KSM 率与 2024 年隐含 FTE 可行性检验

1. 2024 年 KSM 失时伤害率相对 2021–2023 年均率在全部 11 个有数据辖区下降，幅度 −1%（MB 与 NB）至 −24%（QC），其中 ON −12%（1.3 至 1.2），NL −14%（1.5 至 1.3）。
2. 同期 NWISP 公布值 2023 至 2024 年：ON +99.32%（72,027 至 143,562），NL +86.40%（3,176 至 5,920），YT +110.90%（367 至 774），其余辖区 −6.95% 至 +9.87%。KSM 校正后 ON −0.34%，NL −6.80%。
3. 隐含 FTE 反推：以 2024 年 KSM 率（每 100 全职当量）反推，ON 公布值 143,562 例对应 11.96 百万 FTE，按率一位小数舍入误差为 11.48 至 12.48 百万，超过 LFS ON 就业 8.15 百万（1.47 倍），即隐含 FTE 超出全省就业人数。NL 公布值 5,920 例对应 0.46 百万 FTE（0.44 至 0.47），超过 LFS NL 就业 0.25 百万（1.86 倍）。
4. KSM 校正后的 71,781 与 2,960 例对应 ON 5.98 百万（5.74 至 6.24，0.73 倍就业）与 NL 0.23 百万（0.22 至 0.24，0.93 倍就业），处于合理范围。其余 8 省公布值隐含 FTE 与 LFS 就业之比均不超过 1.00（最高 PE 0.99）。
5. 解读：率数据方向与 NWISP 2024 年 ON 与 NL 公布值相反，且反推 FTE 超过全省就业人数，因此 2024 年两省公布值不可能是与率数据一致的计数，与重复计数或版本差异解释一致。YT 无 KSM 率与 LFS 覆盖，不做反推。

## 四、外部对照三（EV3）：LFS 年度就业作外部分母

1. 以 LFS 全国年度就业为外部人数分母，受理失时索赔每十万就业者 1982 年为 4,382.0 例，1993 年为 3,321.0 例，2023 年为 1,347.6 例，2024 年发布值 1,653.2 例，2024 年 KSM 校正值 1,288.9 例，2025 年为 1,298.6 例。
2. 1982 至 2025 年每十万就业者受理失时索赔累计 −70.37%，对数线性年变化 −3.43%。同期 LFS 就业由 10.94 百万升至 21.03 百万（+92.2%）。
3. 解读：就业增长不能解释计数下降，以外部人数分母标准化后长期下降幅度更大。该分母为就业人数而非全职当量，只作外部分母对照，不写成 KSM 等价发生率。

## 五、v3 稿件改动与口径控制

1. 摘要：Background 精简，Data and methods 增补外部对照种类，Results 压缩非关键限定语，摘要 244 词不含标签、250 词含标签，不超过 250 词上限，摘要全部数字仍在正文出现。
2. What this paper adds：第二要点框新增第 4 条外部基准要点（不占正文词数）。
3. Introduction：压缩背景与三条空白句，补“以及独立基准是否印证该计数”。
4. Data and methods：新增外部对照方法段（LFS 省级缺勤、LFS 全国就业、KSM 率反推隐含 FTE），压缩 KSM 段、比值定义、14 个敏感性场景列举与收敛方法描述。
5. Results：新增外部对照结果段（EV1 主窗口与相关、EV3 每十万就业者趋势、EV2 率变化与隐含 FTE），压缩收敛结果的冗余数值（完整值仍在 S3）。
6. Discussion：首段补独立基准句（不外引统计量），第三条竞争性解释改写为外部分母下长期下降仍成立且更深，局限段补 LFS 病伤缺勤口径、人数分母与 KSM 率仅 2024 年三条边界，末段压缩。Discussion 非年份非引文数字仍为 12、40%、55 共 3 个。
7. 参考文献：新增第 15 条 Statistics Canada Table 14-10-0463-01 与第 16 条 Table 14-10-0327-01（DOI 经 DataCite API 核对），原 Antonipillai 2024 由第 15 条改为第 17 条，正文与文献按首现顺序 1 至 17 连续编号且全部被引，Health Reports 本刊自引 3 条（第 12、13、17 条）。
8. 结构：正文 4 个表（Table 1 至 Table 4）加 3 个图（Figure 1 至 Figure 3）仍为 7 件，正文 3,485 词（不计引用 3,458 词，不超过 3,500 词上限），分节 Introduction 350、Data and methods 989、Results 1,352、Discussion 794，被动语态 56 处，第一人称 0 命中，17 条文献不超过 50 条上限。
9. 补充材料：新建 S4（Panel A 省级 2011 至 2024 对照、Panel B 四窗口敏感性、Panel C KSM 率与隐含 FTE、Panel D 外部分母序列）。S2 与 S3 的数值与表注未改，仅把伴随稿指针由 v2 更新为 v3，S2 现 2,026 字节 SHA-256 `b02f1e5a…`，S3 现 3,312 字节 SHA-256 `4415c673…`。

## 六、稳健性与敏感性清单（不少于 3 项，含外部对照）

1. 14 个趋势敏感性场景（Supplementary Table S2）：10 个失时索赔场景年变化 −1.50% 至 −2.24%，4 个死亡场景 +0.81% 至 +0.91% 且 bootstrap 区间含零。
2. 推断口径对照：移动分块 bootstrap 与 Newey-West 3 年滞后标准误对死亡趋势结论不同，预注册 bootstrap 区间含零，故死亡趋势按点估计模式处理。
3. 收敛分析样本敏感性：σ 收敛含 YT 属不平衡样本（1.626 至 1.811），剔除 YT 后 1.626 至 1.660 接近持平，β 收敛 10,000 次辖区重抽样区间含零。
4. 外部对照一窗口敏感性：2011 至 2023、2011 至 2024 发布值、2011 至 2024 KSM 校正主窗口、2011 至 2025 共 4 窗口，LFS 缺勤上升省数 10、9、9、10，NWISP 下降省数 5、4、5、5，Spearman −0.200、+0.152、−0.176、+0.115。
5. 外部对照二舍入与边界敏感性：KSM 率一位小数按 ±0.05 取 1.15 至 1.25（ON）与 1.25 至 1.35（NL）的上下界反推，ON 公布值下界 11.48 百万仍高于 LFS 就业 8.15 百万，NL 公布值下界 0.44 百万仍高于 LFS 就业 0.25 百万。
6. 外部对照三外部分母：1982 至 2025 年每十万就业者索赔 −70.37%、年变化 −3.43%，与计数年变化 −2.05% 同向且更深。

## 七、创新性重评

重写 阶段3-AWCBC索赔死亡趋势/创新性评估.md（13,061 字节，SHA-256 `360d000e19807bab0d9bfb3476b2272614e93568abd94eee1133c23f8cab971f`），旧版归档 `_src/round015_awcbc/retreat_r04/创新性评估_v0_20261226.md`（SHA-256 `8bc5d31a…`）。实质自评由 34 分上调至 36/40，四个维度各 9/10（研究空白与问题定位、贡献增量与测量口径、最接近 3 篇对比、最笨合理基准对照），上调依据为三项独立外部对照与隐含 FTE 可证伪检验，达到改投目标不低于 36/40 的要求。创新性评估 writing_check 通过（字数 5,740，破折号 0，分号 0），gate_text FAIL 0 / WARN 0。

## 八、门禁记录与边界

1. upgrade_U3_external_validation.py：39 项断言 0 失败，结果 `upgrade_U3_external_validation.json` 含输入哈希、EV1 至 EV3 全部数值与逐项断言。
2. verify_en_v3_healthreports.py：55 项断言 0 失败 PASS（结构、摘要 244 与 250 词、正文 3,485 词与分节词数、4 表 3 图的 v4 逐字节一致、17 条文献首现顺序 1 至 17、3 条本刊自引、数字全部可回溯 v4 或阶段 2 或 S4 或 U3 JSON、无首人称、盲法词 0 命中、S2 与 S3 与 S4 均含 v3 稿哈希、冻结文件哈希未变）。
3. writing_check：v3 主稿通过（字数 32,655，引号 0，破折号 0，分号 0，省略号 0，AI 腔无），S2、S3、S4 与创新性评估均通过，日志已写入 `_src/round015_awcbc/retreat_r04/`（writing_check_*.txt）。
4. gate_text：v3 主稿、S2、S3、S4 与创新性评估均 FAIL 0 / WARN 0，结论可交付，日志同上（gate_text_*.txt）。
5. 未改 Manuscript_en_v1_HealthReports.md 与 v2 Health Reports 稿、v1 至 v4 AJIM 稿、中文 v5 稿、原始数据与阶段 2 结果、STROBE v4、图件源文件与图注源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿，未上锁，R-04 保持未完成。

## 九、下一步

按目标刊推荐第十节与任务池 R-04 第③至④步执行 U4 门禁全链：v3 数字对账（新增外部验证数字回源）、STROBE v3、门 A 逐页校样与目检、门 B 至少 3 家不同厂商独立对抗并复评 P0 清零（含至少 1 家新厂商）、门 C、writing-gate、paper_quality_gate PASS 与公开仓库匿名回读一致，随后 U5 按 Health Reports 要求组投稿包。
