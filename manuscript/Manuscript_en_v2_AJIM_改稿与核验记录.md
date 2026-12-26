# Manuscript_en_v2_AJIM 改稿与核验记录

- 时间：2026-12-27（Asia/Shanghai）
- 对象：round-015 候选 3（AWCBC 12 辖区受理失时索赔与受理死亡，American Journal of Industrial Medicine 改投）
- 动作：按英文 STROBE 清单 v1 的待办项 1a，出 Manuscript_en_v2_AJIM.md 与 STROBE_checklist_en_v2_AJIM.md，重跑独立核验与门禁。

## 一、稿件 v2 改动

- 新文件 Manuscript_en_v2_AJIM.md：66,879 字节，272 行，SHA-256 cd481fc8a02ae4f4f0fc91adfc5ea9d4b8f8bac80dc7d154ec81fedd97689f89。v1 未改，SHA-256 18498adbe4accb7477ed99423b7a9bdda1ff39cf9f297d8f95e681b1e11efa77。
- 构建脚本 build_manuscript_en_v2_ajim.py 只改三行，并断言 v1 哈希、行数 272 与改动行号 9、11、13。
- L11 摘要 Methods 首句补研究设计术语：We analyzed publicly available aggregate counts from 改为 This descriptive ecological analysis used publicly available aggregate counts from。Methods L53 原有 descriptive ecological analysis 未改。
- 为守住结构式摘要 250 词上限，同段压缩三处。L9 的 are published in the same annual report 改为 share the same annual report。L13 的 The accepted fatality-to-lost-time-claim count ratio 去掉 accepted。Methods 原两句并为一句，以 with log-linear trends and ... correlations 收束，删去原句尾 were used。
- 摘要词数：v1 为 245 词，含标签 249 词。v2 为 244 词，含标签 248 词，均不超过 250 词上限。
- 行数保持 272 行，STROBE 全部行号锚点不变。任何数值、表格、图注、参考文献与结论未动。

## 二、STROBE 清单 v2

- 新文件 STROBE_checklist_en_v2_AJIM.md：14,721 字节，76 行，SHA-256 657203fa1d9d692c929c28e2ad7a1696a7f8576b15bd1ecd7b0cb94b7d1f96a8。
- 子项 1a 由 Partial 升为 Reported，锚点写 Abstract Methods L11 与 Methods L53。
- 汇总：Reported 29，Partial 0，Not applicable 5，全部 34 项。适用子项覆盖率 29/29 = 100%，全部子项覆盖率 29/34 = 85.3%。
- 原第 3 节待办改为 v1 到 v2 改动记录，第 4 节审计注同步为 29 Reported。
- Supplementary Table S1 未改：6,641 字节，43 行，SHA-256 2cbf7589bc5a3a6becd290b59f40b12227e44cec0b446107c7e2c36c4eb12a3f。其数据流程数字与阶段 2 源 JSON 一致，独立核验已复跑确认。

## 三、独立核验与门禁

- verify_manuscript_en_v2_ajim.py：40 项检查 0 失败 PASS，结果 verify_manuscript_en_v2_ajim.json。含 A2 摘要双口径词数、A4 摘要 Methods 设计术语、A5 v1 未改、A6 272 行不变、B1 盲审匿名、R1 至 R10 引文体例与 4 条本刊自引、T1 至 T10 表格行数与关键值、N1 正文数字逐项溯源、N2 关键结果数字、C1 至 C5 口径限定。
- verify_strobe_en_v2_ajim.py：195 项检查 0 失败 PASS，结果 verify_strobe_en_v2_ajim.json。含 v2 稿件哈希、34 行表体与状态计数、原有锚点与源 JSON 对账复跑。
- writing_check：Manuscript_en_v2_AJIM.md 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），STROBE_checklist_en_v2_AJIM.md 通过。
- gate_text：两件均 FAIL 0 / WARN 0。
- writing-gate：两件均 PASS。AI 率分别为 58.4 与 59.6，均 low，无阻断项，无警告项。
- paper_quality_gate 对阶段 3 复跑 PASS 100/100（创新性 40、学术性 30、论文质量 30）。
- 脚本与日志在 _src/round015_awcbc/alt_journal/。

## 四、边界与下一步

- 未改：Manuscript_en_v1_AJIM.md、Title_Page_AJIM_v1.md 与其 DOCX 与 PDF、Supplementary Table S1、中文 v5 稿件、图件与源数据、阶段 1 与阶段 2 文件、创新性评估、目标刊推荐、本刊自引核验、公开仓库、投稿台账与投稿锁。未投稿，未推飞书。
- 下一步：按源 CSV 重绘英文黑白图 1 至 3，生成 AJIM COI Disclosure Form，随后门 B 至少 3 家不同厂商独立对抗审稿与复评。
