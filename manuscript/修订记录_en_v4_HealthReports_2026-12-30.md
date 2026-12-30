# 修订记录 · Manuscript_en_v4_HealthReports.md（R-04 U4 v4，2026-12-30）

- 对象：`阶段3-AWCBC索赔死亡趋势/Manuscript_en_v4_HealthReports.md`（194 行、37,572 字节、37,298 字符，SHA-256 `a60fe674c7bf60feab070f6ac8df97db5b6b896603ddebcecbedadb5619927db`）。
- 前版：`Manuscript_en_v3_HealthReports.md`（194 行、38,749 字节，SHA-256 `28d0188343b9e09ccbfd61994e798f37845de38b6a41bb3bb26b45ff1a2491df`，本轮未改）。
- 构建脚本：`_src/round015_awcbc/retreat_r04/build_en_v4_healthreports.py`。核验脚本：`verify_en_v4_healthreports.py`，结果 `verify_en_v4_healthreports.json` 75 项断言 0 失败 PASS。元数据：`build_en_v4_healthreports_meta.json`。
- 依据：`对抗自审_en_v3_HealthReports.md` 第五节 v4 必改 9 项与采纳小修 8 项（门 B v3 首轮 4 家厂商 DeepSeek、Zhipu GLM-5.3、Alibaba Qwen3.6、inclusionAI Ling-flash-2.0 一致 No P0 remains）。

## 一、v4 必改 9 项落实情况

| 编号 | 审稿意见 | v4 改动位置与内容 |
|---|---|---|
| 1 | Data and methods 每十万就业者口径自相矛盾（DeepSeek P1-1、GLM-5.3 P1-1） | 第 56 行改为 NWISP 无全职当量就业分母，故不计算 FTE 口径率，每十万就业者计数仅用 LFS 就业作外部分母并在 Results 与 S4 报告，删除旧句 rates per 100,000 workers are not computed。 |
| 2 | Discussion 对 EV1 的概括超出 Results（DeepSeek P1-3、GLM-5.3 P1-2） | 第 134 行改为 LFS 缺勤在多数省上升而受理索赔在半数省下降，并补边界句 LFS absence covers all illness or disability, not work injuries, and serves as context only. 旧句 flat or falling 清零。 |
| 3 | 隐含 FTE 的舍入界与分子口径假设未进正文（DeepSeek P1-2） | 第 130 行补一位小数 KSM 率对应的 FTE 区间 11.48 至 12.48 百万与 0.44 至 0.47 百万，并写明假设 KSM 率与 NWISP 计数同一 FTE 基数，引 S4。 |
| 4 | 3,500 词上限是否含 What this paper adds 框（GLM-5.3 P1-3） | 正文由 3,485 词压至 3,325 词，框 167 词，正文加框合计 3,492 词不超过 3,500 词，摘要 244 词含标签不超过 245 词。 |
| 5 | 摘要位于 250 词上限且缺 2025 年暂定与截至 2023 年敏感性（DeepSeek P2-1、P2-4，GLM-5.3 P2-5，Ling P1-1） | 摘要重写为 238 词不含标签、244 词含标签，补 the 2025 values were provisional and the through-2023 subseries the main sensitivity，补 although power was limited。 |
| 6 | 比值名称补非流行病学行政比值标签（Qwen P1-1） | Data and methods 第 48 行改为 non-epidemiological administrative ratio，保留比值原名不改全文标签。 |
| 7 | LFS 缺勤含非工伤的方向性偏差陈述（Qwen P1-2） | 部分采纳，Data and methods 第 54 行、Discussion 第 134 行与 S4 Panel A 表注写明 LFS 缺勤覆盖全部病伤而非专门工伤且只作语境基准，不写无证据的方向性幅度。 |
| 8 | EV2 隐含 FTE 倍数未进 Results（Ling P1-3） | 第 130 行补 1.47 and 1.86 times LFS employment（ON 与 NL，按 U3 未舍入值复算，与 8.15 与 0.25 百万并列）。 |
| 9 | 投稿包与仓库同步未完成（GLM-5.3 P1-4） | 列为 U5 投稿前必做项，v4 后逐项完成再投稿，本轮未改仓库与投稿锁。 |

## 二、采纳小修 8 项落实情况

| 编号 | 意见 | v4 改动 |
|---|---|---|
| 1 | ON 斜率方向措辞（GLM-5.3 P2-1） | 第 74 行改为 made the estimated annual decline shallower by about 0.44 percentage points，旧句 lowered the ON slope 清零。 |
| 2 | EV1 敏感性窗口列法（GLM-5.3 P2-3） | Data and methods 第 54 行补 windows ending in 2023, 2024 using published values, and 2025 as sensitivity analyses，与 S4 Panel B 四窗口一致。 |
| 3 | return to baseline after revision（GLM-5.3 P2-4） | Discussion 第 138 行改为 anomalous values would not appear in 2025 was consistent with the 2025 values。 |
| 4 | What is already known 第一条措辞（Qwen P2-2） | 第 24 行改为 noted without jurisdiction-level reconciliation。 |
| 5 | 收敛无证据补功效限定（DeepSeek P2-2） | 摘要补 although power was limited，与 Results 第 109 行一致。 |
| 6 | 2024 年 NWISP 与 KSM 逐辖区补充表（DeepSeek P2-3） | 新建 Supplementary Table S5，12 辖区加 National 两源失时索赔与死亡逐格值、差值、比值，含 YT 死亡 4 例、9 辖区失时索赔相同、死亡 11 辖区相同、全国比值 1.283 与 1.004，并在 Results 第 95 行引用。 |
| 7 | 公开来源检索的性质（DeepSeek P2-5） | Data and methods 第 52 行改为 a targeted public-source search, not a systematic review, was conducted。 |
| 8 | 1993 至 2019 场景说明（GLM-5.3 P2-2） | S2 表注补 The 1993–2019 scenario is a pre-pandemic window，正文不增词。 |

## 三、字数与结构核验

| 指标 | v3 | v4 | 门槛 |
|---|---:|---:|---|
| 摘要词数（不含标签） | 244 | 238 | 不超过 250 |
| 摘要词数（含标签） | 250 | 244 | 不超过 245（v4 收紧） |
| 正文词数 | 3,485 | 3,325 | 加框合计不超过 3,500 |
| What this paper adds 框 | 166 | 167 | 计入上限核验 |
| 正文加框合计 | 3,651 | 3,492 | 不超过 3,500 |
| 被动结构 | 56 | 51 | 不少于 50 |
| 表、图、文献 | 4、3、17 | 4、3、17 | 表图合计 7，文献不超过 50 |
| 行数 | 194 | 194 | 同一结构 |

正文非年份数字仅 12、40%、55 三个，关键数字清单在 v4 正文、表 1 至表 4 或 S2 至 S5 全部在位（N2 PASS）。摘要全部数字均在正文出现。参考文献 17 条按正文首现顺序 1 至 17 连续编号且全部被引，含 Health Reports 本刊自引 3 条（编号 12 Christopher、13 Liu、17 Antonipillai）。双匿名保持，身份词与仓库 URL 0 命中。

## 四、补充材料同步

| 文件 | 变更 | SHA-256 |
|---|---|---|
| Supplementary_Table_S2_HealthReports.md | 伴随稿指针改 v4，表注补 1993 至 2019 为疫情前窗口 | `1561e75deab17430c98e9900cc44a832203fbc560e38f96bbb0848c6c35f638d` |
| Supplementary_Table_S3_HealthReports.md | 伴随稿指针改 v4，数值与表注未改 | `950185477be6de00ed4e7a025d7f3dfc3ef1003d9accad62a9291e277d908e50` |
| Supplementary_Table_S4_HealthReports.md | 伴随稿指针改 v4，Panel A 表注补 LFS 缺勤边界句 | `1cd38edd72015f6413f3e7d8bd54b05d1ecdd05ff4c4e059dc8f0453fc780e2a` |
| Supplementary_Table_S5_HealthReports.md | 新建，12 辖区加 National 2024 年两源逐格表，数值由阶段 2 的 ksm_2024_crosswalk.csv 与两件面板复算 | `059c469b6357e1fe2b4d6101b714a5f76956ecd42b1fe1bb49d7383963492f02` |

S5 复算核对：失时索赔 NWISP 合计 342,714，KSM 合计 267,199，差 75,515，等于 71,781 + 2,960 + 774，9 个辖区两源相同，ON 与 NL 比值均为 2.000，全国比值 1.283。死亡 NWISP 合计 1,046，KSM 合计 1,042（381 例伤害死亡加 661 例职业病死亡），差 4 等于 YT 死亡 4 例，11 个辖区两源相同，全国比值 1.004。

## 五、检查日志与结论

- `verify_en_v4_healthreports.py`：75 项断言全部 PASS，含 V4-1 至 V4-16 修订落实、结构 S1 至 S7、摘要 A1 至 A6、字数 W1 至 W3、被动语态 V1 至 V2、讨论 D1 至 D5、数字 N1 至 N5、表图 T1 至 T9、文献 R1 至 R8、盲法 B1 至 B3、边界 C1 至 C7、冻结 F1 至 F3。
- `writing_check.py`：v4 主稿与 S2 至 S5 五件均通过，破折号 0，分号 0，省略号 0，AI 腔无。
- `gate_text.py`：v4 主稿与 S2 至 S5 五件均 FAIL 0 / WARN 0，结论可交付。

## 六、未改文件与下一步

本轮未改 v3、v2、v1 Health Reports 稿与 v1 至 v4 AJIM 稿，未改原始数据与阶段 2 结果、STROBE v3、门 A v3 校样、图件源文件、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-04 保持未完成。下一步为 v4 数字对账、STROBE v4、门 A v4 校样与逐页目检，随后门 B v4 复评（至少 2 家且至少 1 家首轮未参与的新厂商）确认 P0 清零，再做门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读与投稿包。
