# 修订记录 · Manuscript_en_v4.1_HealthReports.md（R-04 U4 v4.1，2026-12-30）

- 对象：`阶段3-AWCBC索赔死亡趋势/Manuscript_en_v4.1_HealthReports.md`（194 行、37,048 字节、36,772 字符，SHA-256 `5171907856628aabe9016fcc93ab0c1daf79550e09a6fe0288aff13d17b44daa`）。
- 前版：`Manuscript_en_v4_HealthReports.md`（194 行、37,572 字节、37,298 字符，SHA-256 `a60fe674c7bf60feab070f6ac8df97db5b6b896603ddebcecbedadb5619927db`，本轮未改）。
- 构建脚本：`_src/round015_awcbc/retreat_r04/build_en_v4_1_healthreports.py`。核验脚本：`verify_en_v4_1_healthreports.py`，结果 `verify_en_v4_1_healthreports.json` 75 项断言 0 失败 PASS。元数据：`build_en_v4_1_healthreports_meta.json`。
- 依据：`对抗自审_en_v4_HealthReports.md` 第五节，门 B v4 复评四家不同厂商（DeepSeek、Zhipu GLM-5.3、Alibaba Qwen3.6、ByteDance Seed-OSS）一致 No P0 remains，采信 P1-2 安全压缩与 P2 八项纳入 v4.1 小修。

## 一、P1-2 安全压缩（GLM-5.3）

正文由 3,325 词压至 3,232 词，净减 93 词，落在复核意见提出的 80 至 110 词区间。正文加 What this paper adds 框 167 词合计 3,399 词，不超过约 3,400 词，距 3,500 词硬上限余量 101 词。摘要 238 词不含标签、244 词含标签，未改。

压缩全部删冗余，不删结果、样本、边界或引文，逐项如下：

| 段落 | 净减词 | 改动 |
|---|---:|---|
| Introduction 第 1 段 | 8 | 删 These four-decade, jurisdiction-wide series are a rare administrative record, but，保留四十年序列定位句 |
| Introduction 第 2 段 | 9 | 低补偿率与职业癌生产力损失合写，Canadian studies have documented 改后置 have been documented，claim definitions 改显式边界短句 |
| Introduction 第 3 段 | 4 | This audit addresses ... It is reported according to 改被动 are addressed 与 Reporting follows，三 gap 事实未改 |
| Data and methods 定义段 | 10 | 删 Jurisdictions differ ... NL and ON exclude permanent disability claims without time loss，该细节在 Limitations 保留原句 |
| Data and methods KSM 段 | 2 | 2026 report by Tucker and Keefe 改 report by Tucker and Keefe，2024 data unavailable 改 2024 unavailable |
| Data and methods 趋势方法段 | 2 | ratio was defined as 改 ratio was |
| Data and methods 分歧与结构段 | 4 | 删 cross-ranks（Results 未报告该项），Because 2025 is the only year with the workbooks 改 With 2025 the only workbook year |
| Data and methods 外部对照段 | 1 | 删悬挂变量 inactivity rate，两项相关并列 Pearson 与 Spearman |
| Data and methods 边界段 | 5 | This study is a descriptive ecological analysis 改被动，2024 cross-source difference 改 2024 difference，changes in accepted counts as changes in true risk 改 accepted-count changes as true risk changes |
| Results 全国趋势段 | 10 | 删重复句 The ratio is an administrative ratio, not a risk measure（比值标签在 Data and methods 定义段、Table 1 表注与 Results 开头已写明） |
| Results 敏感性段 | 4 | were treated as provisional 改 were provisional，删同句末 same direction |
| Results 辖区段 | 增 5 | 非可比 PE 与 YT 的 +8 改 an implied residual of +8 for the non-comparable PE and YT |
| Results 收敛与集中度段 | 增 9 | 补死亡 sigma 斜率 95% CI 与集中度端点年份 1982 与 2025 |
| Results 外部比较段 | 增 7 | EV1 补 KSM 校正 2024 口径，EV2 倍数补由未舍入值计算的括注，2021 至 2023 average 改 the |
| Discussion 首段 | 13 | This audit examined 改被动，2024 年两句并列合并为一句，KSM 率补 with data in 2024，删 Taken together,，compensation acceptance process 改 compensation acceptance |
| Discussion 与前人比较段 | 33 | 删 These findings are consistent with previous work. 并合并首句，主动 This audit adds 改被动 is added，Health Rep 自引 12 与 13 合为单标记，删重复的 Reporting definitions 句（Introduction 已引 ref 3） |
| Discussion 竞争解释段 | 3 | 第二解释删 The wide heterogeneity is compatible with institutional and definitional explanations 独立句并合并 |
| Discussion 含义段 | 6 | 删填充句 The two series count different things. |

## 二、P2 八项落实情况

| 编号 | 意见 | v4.1 改动 |
|---|---|---|
| 1 | EV2 倍数与显示值不一致（GLM-5.3 P2-1） | Results 外部比较段括注改为 (8.15 million and 0.25 million; multiples calculated from unrounded values)，1.47 与 1.86 由 U3 未舍入值计算，读者可复算 11.96 与 0.46。 |
| 2 | KSM 率措辞（GLM-5.3 P2-4） | Discussion 改为 KSM rates declined in every jurisdiction with data in 2024，与 Results 11 个有数据辖区一致。 |
| 3 | EV1 口径（GLM-5.3 P2-2 与 P2-3） | Data and methods 补 using Pearson and Spearman correlations，Results 补 accepted lost-time claims (KSM-corrected 2024) fell in 5 of 10，与 S4 Panel A 标题和 Panel B 主窗口一致。 |
| 4 | 非可比辖区贡献（DeepSeek P2-1） | Results 改为 an implied residual of +8 for the non-comparable PE and YT，由全国净增 212 与可比辖区推得，旧表述 non-comparable PE and YT +8 清零。 |
| 5 | 集中度端点年份（DeepSeek P2-2） | Results 改为 Between 1982 and 2025, the top-three share changed from 76.8% to 76.1% and the HHI from 0.2300 to 0.2119，与 S3 末两行一致。 |
| 6 | 死亡 sigma 斜率区间（DeepSeek P2-3） | Results 补 (slope +0.00313; 95% CI, −0.00435 to +0.00605)，逐字取自 S3 第 14 行。 |
| 7 | LFS inactivity rate 悬挂变量（DeepSeek P2-4） | 删 Data and methods 的 and inactivity rate，整篇稿件 inactivity 0 命中，S4 Panel A 与 Panel B 表注保留已报告值。 |
| 8 | 四处主动语态（Qwen P2） | 四句全部改被动：Two official acceptance-count series ... were examined、A descriptive ecological analysis was conducted using、... are addressed、... is added，旧句四句 0 命中。 |

## 三、字数与结构核验

| 指标 | v4 | v4.1 | 门槛 |
|---|---:|---:|---|
| 摘要词数（不含标签） | 238 | 238 | 不超过 250 |
| 摘要词数（含标签） | 244 | 244 | 不超过 245 |
| 正文词数 | 3,325 | 3,232 | 3,200 至 3,340 |
| What this paper adds 框 | 167 | 167 | 计入上限核验 |
| 正文加框合计 | 3,492 | 3,399 | 不超过 3,400 与 3,500 |
| 净减词 | — | 93 | 约 80 至 110 |
| 被动结构 | 51 | 53 | 不少于 50 |
| 表、图、文献 | 4、3、17 | 4、3、17 | 表图合计 7，文献不超过 50 |
| 行数 | 194 | 194 | 同一结构 |

正文非年份数字仅 12、40%、55 三个，关键数字清单在 v4.1 正文、Table 1 至 Table 4 或 S2 至 S5 全部在位（N2 PASS），新增的 −0.00435 与 +0.00605 见 S3。摘要全部数字均在正文出现。参考文献 17 条按正文首现顺序 1 至 17 连续编号且全部被引，含 Health Reports 本刊自引 3 条（编号 12 Christopher、13 Liu、17 Antonipillai）。双匿名保持，身份词与仓库 URL 0 命中。

## 四、补充材料指针同步

S2 至 S5 仅改第 3 行伴随稿指针（文件名 v4.1、版次 R-04 U4 v4.1、SHA-256 51719078 开头），表格数值、表注与面板未改。S1 仍为 AJIM 初版文件，未改。

| 文件 | 变更 | SHA-256 |
|---|---|---|
| Supplementary_Table_S2_HealthReports.md | 伴随稿指针改 v4.1 | `072b8d086a4f0d93116c68d9aea93d67f2c8d7eede18c5f1b53d865ecc9975b4` |
| Supplementary_Table_S3_HealthReports.md | 伴随稿指针改 v4.1 | `f71082af69af78047f8db541a75b26575ac53357526be71f576da4a5bf287815` |
| Supplementary_Table_S4_HealthReports.md | 伴随稿指针改 v4.1 | `bfc446387714e9f43c6b0f4888e9acc29803240ded86acffe792aafeed0f3310` |
| Supplementary_Table_S5_HealthReports.md | 伴随稿指针改 v4.1 | `b9827d4e1fb77c611923d143fc0e6544a5683dc2e7cff9617bea4cbfef57c3c6` |

## 五、检查日志与结论

- `verify_en_v4_1_healthreports.py`：75 项断言全部 PASS，含 R41-1 至 R41-14 修订落实、结构 S1 至 S7、摘要 A1 至 A6、字数 W1 至 W3、语态 V1 至 V2、讨论 D1 至 D5、数字 N1 至 N5、表图 T1 至 T10、文献 R1 至 R8、盲法 B1 至 B3、边界 C1 至 C7、冻结 F1 至 F4。
- `writing_check.py`：v4.1 主稿与 S2 至 S5 五件均通过，破折号 0，分号 0，省略号 0，AI 腔无，日志 `_src/round015_awcbc/retreat_r04/writing_check_en_v4_1_*.txt`。
- `gate_text.py`：v4.1 主稿与 S2 至 S5 五件均 FAIL 0 / WARN 0，结论可交付，日志 `_src/round015_awcbc/retreat_r04/gate_text_en_v4_1_*.txt`。

## 六、未改文件与下一步

本轮未改 v4 及更早 Health Reports 稿与 v1 至 v4 AJIM 稿，未改原始数据与阶段 2 结果、STROBE v4、门 A v4 校样、图件源文件、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-04 保持未完成。下一步重跑数字对账 v4.1、STROBE v4.1 与门 A v4.1 逐页校样，随后门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读与投稿包。
