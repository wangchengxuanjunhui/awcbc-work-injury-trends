# R-04 内容升级 U1：Health Reports Methodological Insights 定位与 3,500 词压缩（2026-12-30）

- 稿件：阶段3-AWCBC索赔死亡趋势（R-04，AWCBC NWISP 12 辖区受理失时索赔 1982–2025 与受理死亡 1993–2025 测量审计，原稿 Manuscript_en_v4_AJIM.md）
- 目的：按首选 Health Reports（Statistics Canada，Methodological Insights）改投标准执行第③步内容升级 U1（定位与结构重组）
- 新稿：阶段3-AWCBC索赔死亡趋势/Manuscript_en_v1_HealthReports.md
- 构建与核验：_src/round015_awcbc/retreat_r04/build_en_v1_healthreports.py、verify_en_v1_healthreports.py
- 核验结果：verify_en_v1_healthreports.json 37 项断言 0 失败 PASS
- 新稿 232 行、43,518 字节、SHA-256 e3c809897d4436a6（完整哈希见 build_en_v1_healthreports_meta.json 与 verify_en_v1_healthreports.json）

## 一、U1 具体改动

1. 题名改为测量审计定位：Measuring work-related injury through workers' compensation counts: a methodological audit of accepted lost-time claims and accepted fatalities in Canada, 1982–2025。Running head 改为 Methodological audit of workers' compensation counts。
2. 摘要重写为 Health Reports 四标题结构式摘要：Background、Data and methods、Results、Interpretation。摘要无标签 241 词，含标签 247 词，均不超过 250 词上限。
3. 关键词 7 个（原 6 个）：workers' compensation、occupational injuries、occupational fatalities、surveillance、administrative data、data quality、Canada，处于 3 至 10 个范围。
4. 新增 What this paper adds 两段要点框：What is already known on this subject 3 条，What does this study add 3 条，位于摘要与 Introduction 之间。
5. 正文改为 Introduction、Data and methods、Results、Discussion 四节，全稿只保留一级小标题，无二级及以上小标题，原 Conclusions 内容并入 Discussion 末段，声明、文献与图注置于正文之后。
6. 全文改写为被动语态与客观表述。第一人称代词 we、our、us 在摘要与正文 0 命中，被动结构 64 处。
7. 正文由 7,382 词压缩至 3,465 词，削减 3,917 词（53.1%），符合 Health Reports Research Article 与 Methodological Insights 不超过 3,500 词的要求。分节字数 Introduction 409、Data and methods 996、Results 1,313、Discussion 747。
8. Discussion 改为定性归纳，不重述主要结果统计量。Discussion 中非年份、非引文数字仅 3 个（12 个辖区、约 40% 漏报估计、55 个 X 抑制格），无政策建议，无 should、recommend、must 等规范措辞，保留竞争性解释与可检验含义、局限与面向研究者与数据使用者的方法学含义。
9. 保留核心测量审计内容与边界：受理计数不是发病率，计数比分子分母非同一批索赔，不是死亡概率或死亡率，无全职等量就业分母，生态学分析不作因果推断，X 抑制按缺失处理，2024 年 NWISP 与 KSM 逐辖区闭合差，QC 2022 与 ON、NL、YT 2024 异常值敏感性，σ 与 β 收敛未检出与检验功效局限，2025 年四维结构错位。STROBE 声明 [19] 保留。

## 二、数字与一致性核验

- verify_en_v1_healthreports.py 共 37 项断言 0 失败。新稿全部数字 token 可回溯到 v4 英文稿或阶段 2 results_stage2.json，缺失 0 项。v4 关键结果数字 95 项在新稿文字或表中全部在位。摘要数字均在正文出现，缺失 0 项。
- 参考文献 19 条与 v4 逐字节一致，正文全部被引，首现顺序 1 至 19 连续。表 1 至表 6 与图 1 至图 3 图注与 v4 逐字节一致，正文全部引用。v1 至 v4 AJIM 稿 SHA-256 未变，v4 为 a742030c…。
- writing_check 通过（字数 36,303，破折号 0，分号 0，省略号 0，AI 腔无）。gate_text 为 FAIL 0 / WARN 0，口径清单 2 项为原有 σ 死亡格 n=9–12 表述，人工核对一致。writing-gate 判定 PASS_WITH_WARN（AI 率 62.1 low，警告阈值 60，防御性命中 1 非阻断，AI 腔 0），终检前复跑并作语言定稿调整。

## 三、未改动与边界

- 未改 Manuscript_en_v4_AJIM.md 与 v1 至 v3 稿、中文 v5 稿、原始数据与阶段 2 结果、STROBE v4、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。
- U1 只改定位与文字结构。表 6 件加图 3 件共 9 件（Health Reports 上限 7 件），参考文献仍为 AMA 方括号制并含 4 条 AJIM 自引、缺 Health Reports 自引，留待 U2 表图与自引处理。
- 未投稿、未上锁，R-04 保持未完成。

## 四、下一步

按目标刊推荐第十节做 U2：表图压至不超过 7 件（合并或降为补充 Excel），删 4 条 AJIM 自引，并入 3 条 Health Reports 自引（Liu 2026、Antonipillai 2024、Christopher 2024），参考文献改 Vancouver 上标制且不超过 50 条。
