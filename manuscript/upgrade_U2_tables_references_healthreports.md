# R-04 内容升级 U2：表图压至 7 件、删 AJIM 自引并入 3 条 Health Reports 自引、参考文献改 Vancouver 上标（2026-12-30）

- 对象：退稿处理车道 R-04，阶段 3-AWCBC索赔死亡趋势（AWCBC NWISP 受理失时索赔 1982–2025 与受理死亡 1993–2025 测量审计），改投首选 Health Reports（Methodological Insights），R-04 第③步内容升级 U2。
- 新稿：阶段3-AWCBC索赔死亡趋势/Manuscript_en_v2_HealthReports.md（185 行、37,955 字节、SHA-256 3ce59cd51c102ba02b16defa617c4942bdbda23f27657b44a9d9dbe29c06c477）。
- 新增补充表：阶段3-AWCBC索赔死亡趋势/Supplementary_Table_S2_HealthReports.md（1,986 字节、SHA-256 202f65cfd332db94381eba577b3b5aed97ee13449de073de267835e361dcea4c）与 Supplementary_Table_S3_HealthReports.md（3,272 字节、SHA-256 073d7a34930634a53cc3a6ae6d562c6632175eeabdc65e23f82c5ad3f577d8d7）。
- 构建与核验脚本：_src/round015_awcbc/retreat_r04/build_en_v2_healthreports.py、verify_en_v2_healthreports.py、draft_en_v2_healthreports.md、build_en_v2_healthreports_meta.json、verify_en_v2_healthreports.json。
- 核验结果：verify_en_v2_healthreports.py 45 项断言 0 失败 PASS，v1 Health Reports 稿与 v1 至 v4 AJIM 稿 SHA-256 冻结未变。

## 一、U2 改动一：表图由 9 件压至 7 件

1. 正文表图为主表 1 至表 4、图 1 至图 3 共 7 件，满足 Health Reports 表图合计不超过 7 件的硬性上限。
2. 原表 2（14 个敏感性场景）降为 Supplementary Table S2，文件 Supplementary_Table_S2_HealthReports.md，表体与表注自 v4 原样保留，仅改编号前缀。
3. 原表 5（sigma 与 beta 收敛与集中度）降为 Supplementary Table S3，文件 Supplementary_Table_S3_HealthReports.md，表体与表注自 v4 原样保留，仅改编号前缀。
4. 正文其余三张表按首次出现重排：原表 3 改为 Table 2（12 辖区长期变化），原表 4 改为 Table 3（2024 年 NWISP 与 KSM 逐辖区比较），原表 6 改为 Table 4（2025 年四维结构错位）。表 1 保持 Table 1。正文引用同步改写为 Table 1 至 Table 4、Supplementary Table S2 与 Supplementary Table S3，正文不再出现 Table 5 与 Table 6。
5. 图 1 至图 3 与图注自 v4 逐字节保留，未改图件源数据与 PNG/TIFF。

## 二、U2 改动二：参考文献改 Vancouver 上标制并完成删补

1. 正文引用由 AMA 方括号制 [n] 全部改为 Vancouver 上标制，Markdown 源用 `<sup>n</sup>` 标记，正文共 20 余处，后续 Word 校样由该标记生成真上标，不使用 Unicode 小字符。正文无残留方括号数字引用。
2. 删除 4 条 AJIM 本刊自引（原文献 4 Odes 2026、6 Sears 2022、12 Macpherson 2022、13 McLeod 2024），相应句子改写且不保留无引文支撑的断言：删去「索赔序列作为监测工具须明确界定」的转引句、老年工人率估计对暴露分母敏感性句、省内外工人索赔率差异句、监管检查与索赔率关系句，Discussion 中 Claims data have been discussed as a surveillance source elsewhere 句改写为 Reporting definitions have been shown to affect apparent trends，保留 Ekimci Deniz 2026 的引用。
3. 删除 3 条超出口径范围的中文安全科学学报文献（原文献 16 至 18，中国安全生产治理与事故构成），原 Introduction 中对应「other systems」从句整句删除，正文无中文字符。
4. 并入 3 条 Health Reports 本刊自引（均为 2026-12-30 目标刊推荐阶段已核验的 PubMed 记录，DataCite DOI 10.25318 前缀已如实记录）：
   - 新文献 12：Christopher G, Biswas A, Lang JJ, Prince SJ. Occupational and sex differences in active commuting among Canadian workers from 2006 to 2016. Health Rep. 2024;35(9):3-15. doi:10.25318/82-003-x202400900001-eng。引用于 Introduction 加拿大职业与性别差异段，并在 Discussion 再次实质引用。作者缩写经 PubMed esummary 2026-12-30 直读核对为 Prince SJ。
   - 新文献 13：Liu L, Contreras G, Thompson W. Suicide mortality by occupation and industry in Canada: a population-based study, 2016 to 2023. Health Rep. 2026;37(12):20-39. doi:10.25318/82-003-x202601200002-eng。引用于 Introduction 与 Discussion 的职业行业分层监测段。
   - 新文献 15：Antonipillai V, Ng E, Baumann A, Crea-Arsenio M, Kohen D. Work precarity, employment characteristics and health among Canada's long-term care and seniors' home workers during the COVID-19 pandemic. Health Rep. 2024;35(2):3-16. doi:10.25318/82-003-x202400200001-eng。引用于 Discussion，支撑就业条件与工人健康关联的定性含义。
5. 最终参考文献 15 条，不超过 50 条上限。按正文首次引用顺序严格编号 1 至 15，全部被引，无躺尸文献。各条按 Vancouver 要素整理，保留 DOI。

## 三、文字与数字一致性

1. 正文由 v1 的 3,465 词变为 3,477 词（引用上标按 1 个 token 计，不计引用为 3,452 词），仍不超过 3,500 词上限。分节字数为 Introduction 396、Data and methods 1,000、Results 1,315、Discussion 766。
2. 摘要仍为四标题结构式 241 词（含标签 247 词），关键词 7 个，What this paper adds 两段各 3 条，被动语态 61 处，第一人称代词 0 命中。
3. Discussion 非年份非引文数字仅 12、40%、55 共 3 个，无主要结果统计量重述，无政策建议措辞。
4. 正文全部数字 token 可回溯至 v4 稿或阶段 2 results_stage2.json，缺失 0 项。关键结果数字 95 项在主稿、S2 与 S3 合并文本中全部在位。摘要数字均在正文出现。
5. 隐含边界保留：count ratio 分子分母不是同一批索赔、受理计数不是发生率、不是死亡概率、X 细胞按缺失处理、生态学设计不作因果推断。

## 四、门禁记录

1. verify_en_v2_healthreports.py：45 项断言 0 失败，结论 PASS。
2. writing_check：主稿通过（字数 31,938，引号 0，破折号 0，分号 0，省略号 0，AI 腔无），S2 通过（字数 1,625，破折号 0，分号 0），S3 通过（字数 2,624，破折号 0，分号 0）。日志为 _src/round015_awcbc/retreat_r04/writing_check_en_v2_healthreports_manuscript.txt 与 writing_check_supplementary_s2.txt 与 writing_check_supplementary_s3.txt。
3. gate_text：主稿与 S2 与 S3 均 FAIL 0 / WARN 0，结论可交付。日志为 gate_text_en_v2_healthreports_manuscript.txt 与 gate_text_supplementary_s2.txt 与 gate_text_supplementary_s3.txt。
4. writing-gate：主稿 PASS_WITH_WARN（AI 率 61.7 low，防御性命中 1 非阻断，AI 腔 0），S2 PASS_WITH_WARN（AI 率 63.4 low），S3 PASS_WITH_WARN（AI 率 66.6 medium），均为提示级，无阻断项，语言定稿在 U4 门禁阶段统一处理。日志为 writing_gate_en_v2_healthreports_manuscript.txt 与 writing_gate_supplementary_s2.txt 与 writing_gate_supplementary_s3.txt。

## 五、未改动与边界

未改 Manuscript_en_v1_HealthReports.md、v1 至 v4 AJIM 稿、中文 v5 稿、原始数据与阶段 2 结果、STROBE v4、图件源文件与图注源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿，未上锁，R-04 保持未完成。

## 六、下一步

按目标刊推荐第十节与任务池 R-04 第③步执行 U3 实质增强与外部验证：在保留 2024 年 NWISP 与 KSM 双来源逐辖区核对、X 细胞处理与 QC 2022 与 ON 2024 断点分析的基础上，补至少 1 项独立外部对照或独立来源验证，形成不少于 3 项稳健性与敏感性分析且含至少 1 项外部对照，重评创新性实质自评不低于 36/40，随后 U4 全部门禁与 U5 投稿包。
