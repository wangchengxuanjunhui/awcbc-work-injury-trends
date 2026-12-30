# 阶段 3 · 目标刊推荐（R-04 改投三档，2026-12-30）

> 对象：退稿处理车道 R-04（阶段 3-AWCBC索赔死亡趋势，round-015 候选 3，加拿大 12 个工伤补偿辖区 AWCBC NWISP 受理失时索赔 1982–2025 与受理死亡 1993–2025 的长期趋势、辖区差异、2024 年双来源差异与 2025 年结构错位测量审计，现稿 Manuscript_en_v4_AJIM.md）
> 原投与退稿：American Journal of Industrial Medicine（AJIM），稿号 AJIM-26-00619，2026-12-29 12:55 UTC（北京时间 20:55）编辑初筛退稿，无外审意见。退稿原话：After careful assessment, we have made the decision not to consider your manuscript for publication in American Journal of Industrial Medicine.
> 依据：质量标准.md 第六节、2026-12-28 用户令（SCI 优先、三问选最优刊后直接投稿、免 APC 确认、优先无 APC）、00_运行手册.md、退稿返修意见库.md（G 类与 C 类教训）、退稿处理记录_R-04_20261230.md。
> 数据截止：2026-12-30 14:40 北京时间。在投锁快照 `_ops/submission-locks.json` updated 2026-12-30T14:12:47（79 条，locked 67，released 12）。投稿台账 1,497 行。

## 一、退稿与解锁核对

- 退稿邮件：发件人 American Journal of Industrial Medicine <ajim@wiley.com>，时间 Tue, 29 Dec 2026 12:55:17 +0000，主题 Decision on manuscript: AJIM-26-00619，无外审意见，编辑初筛直接拒。原文存档 `论文流水线\_src\round015_awcbc\ajim_reject_20261229\AJIM-26-00619_decision_email.eml` 与 `.txt`。
- 稿件历程：2026-12-27 06:40 提交（稿号 AJIM-26-00619），2026-12-28 06:43 UTC 因补充文件 COI 披露表未匿名技术退回，2026-12-28 15:43 删除该件并复核匿名后重投，状态 In Screening，2026-12-29 20:55 退稿。同稿 2026-12-28 的 F 类技术退回已由匿名修正解决，本次退稿根因归 G 类（编辑初筛直接拒，未送外审）。
- 在投锁：本稿锁 state=released，released_at 2026-12-29T21:11:18，release_authorized_by_user=false。当前在投锁 79 条（locked 67、released 12），一稿一刊状态正常。
- 投稿台账：第 1419 至 1425 行已登记 2026-12-29 20:55 退稿、原话、根因归类 G 与解锁处置。2026-12-29 已记入《退稿返修意见库》第二节并完成邮件自动处理修复（决定信正文剥样式与拒稿措辞兜底解锁）。
- 根因对照结论：G 类（编辑初筛直接拒）兼历史 F 类技术退回已解决。对照意见库教训，本轮选刊同步核三项：scope 原文逐条对应、读者优先级（该刊读者是否关心此类测量审计）、初筛两道（scope 硬门槛 + 新颖性与数据充分性）。

## 二、在投锁与台账复核

- 复核脚本与结果：`_src/round015_awcbc/retreat_r04/check_locks_r04_20261230.py` 与 `r04_lock_ledger_check_20261230.json`（2026-12-30 14:40 运行）。
- 三档候选 Health Reports、WORK: A Journal of Prevention, Assessment & Rehabilitation（WORK）、Medicine (Baltimore) 在在投锁均 0 条（按刊名精确匹配，已排除 Public Health Reports、Occupational Medicine、Annals of Work Exposures and Health、International Journal of Occupational Medicine and Environmental Health、Scandinavian Journal of Work, Environment & Health 等包含相同子串的他刊锁）。
- 三档候选在投稿台账 1,497 行中均 0 条真实投稿记录（Medicine 的 3 行命中为 R-03 台账中「下一步改投保底」的计划文字，非投稿记录）。
- 本稿关键词（AWCBC、workers compensation、lost-time、受理失时索赔）在锁文件中仅命中本稿已 released 的 AJIM-26-00619 1 条，在台账 18 行为本稿 AJIM 投递、技术退回、退稿记录，无其他在投机记录。
- 排除项与理由：
  - American Journal of Industrial Medicine：本稿 2026-12-29 被拒，且 2026-12-30 有 A 车道 round-028 日本稿 AJIM-26-00634 在锁（不占 A 车道，也不同刊并行）。
  - Journal of Occupational Medicine and Toxicology：A 车道 round-025 候选 2（挪威 SSB 工伤统计测量审计 JOMT v3）已备好投稿材料待 Springer Nature 门户恢复（PENDING.md 2026-12-28 15:30 与 16:35），预留排除。
  - Safety Science：2026-12-29 R-03 同类描述性统计审计以 lack of sufficient novelty 与 results too premature 退稿，退稿后不复投已拒刊，排除。
  - BMC Public Health：A 车道 round-024 已排稿，且 APC USD 3,450（作者 2026-12-27 已表示太贵），排除。
  - Journal of Occupational and Environmental Medicine：2026-12-29 R-05 同类测量审计稿编辑初筛退稿，原话 not likely to be a high priority for the majority of JOEM readers，短期不重投，排除。
  - Journal of Occupational and Environmental Hygiene：SCIE Q4，IF 1.4，范围偏职业卫生暴露评估，不对口，排除。
  - Archives of Environmental & Occupational Health：录取率 9%，外审后首决 204 天，排除。
  - 同题向在锁期刊排除：Industrial Health（16 条）、Journal of Safety Research（JSR-S-26-02990）、Journal of Loss Prevention in the Process Industries（JLP-D-26-01671）、Annals of Work Exposures and Health（ANNWEH-26-0402）、International Archives of Occupational and Environmental Health（IAOE-D-26-01586）、Occupational and Environmental Medicine（oemed-2026-111700）、Occupational Medicine（OM-26-OP-448）、Journal of Occupational Health（JOH-2026-0875-OA）、Safety and Health at Work（E-SHAW-S-26-01205）、International Journal of Occupational Medicine and Environmental Health（IJOMEH-03093-2026-01）、Public Health（PUHE-S-26-08380）、Public Health Reports（PHR-26-0928-）、BMJ Open（bmjopen-2026-133135）、Journal of Public Health（JPH-26-2273）、Frontiers in Public Health（2113013）、PLOS ONE（PONE-D-26-65307）、Scientific Reports（b753e42c）、Injury Prevention（ip-2026-046704）、Traffic Injury Prevention（264839361）、International Journal of Occupational Safety and Ergonomics（260298881）、Scandinavian Journal of Work, Environment & Health（SJWEH-00201-2026-01）、Fire (MDPI)（fire-4841301）。
  - R-01 候补 Injury Epidemiology 尚未投出且不在锁，不列 R-04 候选以免与 R-01 冲突。

## 三、三问比较（录用率、审稿速度、门槛，含 APC 与 scope）

| 期刊（收录与分区，来源日期） | 录用率 | 审稿速度 | 门槛 | APC | scope 结论 |
|---|---|---|---|---|---|
| Health Reports（Statistics Canada，SCIE+SSCI，2025 JIF 3.4，JCR Q1 PEOH 101/443，五年 3.9，JCI 0.98，中科院 2025 医学 3 区，新锐 2026 医学 2 区，非 Top，LetPub 与 ai4paper 与 xueshu 与 x-mol 2026-12-30 二手，StatCan 官方页 2026-09-17 检索快照记 2024 IF 3.3 与五年 4.4） | 官方未公开（待核） | 编辑初筛 + 至少 2 名外审 + 机构审查并行，评审流程正常 4 至 6 周（官方作者指南 2026-12-30 直读） | Research Article 或 Methodological Insights 英文不超过 3,500 词（Health Briefs 2,000 词），250 词结构摘要四标题，关键词 3 至 10，表图合计不超过 7，文献不超过 50，Vancouver 上标，一级小标题，被动语态，What this paper adds 两段，Discussion 少数字，不写政策意见，单 Word 文档加表图独立 Excel，邮件投稿 | 0 APC（官方作者指南未列任何费用，StatCan 公开目录免费） | 通过，Canadian national/provincial administrative databases 与 methodological information sharing 直接命中，Methodological Insights 明确覆盖 data quality 类问题 |
| WORK: A Journal of Prevention, Assessment & Rehabilitation（SAGE，SCIE，2025 JIF 1.6，PEOH 301/445 推算 Q3，五年 1.8，JCI 0.47，中科院 2025 医学 4 区，SAGE 官网与 x-mol 2026-12-30） | 37.7%（SAGE 官网 2026-12-30） | 首决 4 天，同行评审 78 天，投稿到录用 230 天，录用到在线 25 天（SAGE 官网 2026-12-30） | Research article 不超过 7,500 词，文献不超过 50，表图不超过 10，双盲（SAGE 投稿指南 2026-12-30 检索快照） | 混合 OA，订阅路线 0 APC | 通过，prevention of illness, injury, and disability 命中，但刊物重心含康复与职业治疗，投稿到录用中位 230 天 |
| Medicine (Baltimore)（Wolters Kluwer，SCIE，2025 JIF 2.0，JCR Q2 二手，新锐 2026 医学 4 区，登记表 2026-12-27） | 约 53.2%（二手，登记表 2026-12-24） | 首决约 28 天，投稿到录用中位 110 天（二手，登记表 2026-12-24） | Original Studies，公开数据集分析须有独立证据支持主发现（Ovid Instructions 2026-12-27 直读） | APC USD 2,250（Ovid Instructions 2026-12-27 直读） | 通过，综合医学含 Public Health，需升级补独立证据 |
| Canadian Journal of Public Health（Springer 代表 CPHA，SCIE+SSCI，2025 JIF 2.0，JCR Q3，新锐 3 区，biomart 2026-12-30 二手，Springer 页面 2026-12-30 直读为混合 OA） | 待核 | 待核 | Quantitative Research 不超过 3,500 词，结构摘要 250 词四标题，文献不超过 30（2024 版 Instructions 检索快照，待现行版复核） | 混合 OA，订阅路线费用待核 | 部分通过，加拿大人群健康，但职业伤害补偿统计的测量审计匹配度低于 Health Reports，且指标低于 Health Reports，比较后不列三档 |
| Journal of Occupational Medicine and Toxicology（BMC，SCIE，2025 IF 3.2，Q2，登记表 2026-12-24） | 40% 至 55%（二手） | 初审 10 至 16 天，整体 3 至 7 个月（二手） | OA 期刊 | APC USD 2,890（登记表 2026-12-24，二手），超 5,000 元 | 通过，injuries 与 disability 命中，但 A 车道 JOMT v3 预留且 APC 高，不列 |
| Safety Science（Elsevier，SCIE，新锐 2026 工程技术 2 区，IF 6.2，登记表 2026-12-24） | 约 50%（登记表 2026-12-24） | 约 3.1 个月（登记表 2026-12-24） | Research Paper | 订阅 0 APC | 条文通过，但 2026-12-29 同类稿 R-03 以 lack of sufficient novelty 与 too premature 退稿，退稿后不复投已拒刊，排除 |

## 四、首选 Health Reports 的 Aims & Scope 原文逐条对照（StatCan 作者指南 2026-12-30 直读）

原文引句一：Health Reports publishes original research on diverse topics related to understanding and improving the health of populations and the delivery of health care.

原文引句二：We publish studies based on analyses of Canadian national/provincial representative surveys or Canadian national/provincial administrative databases, as well as results of international comparative health research.

原文引句三：Health Reports encourages the sharing of methodological information among those engaged in the analysis of health surveys or administrative databases.

原文引句四（Methodological Insights）：Methodological Insights explore issues such as data quality, response bias, and sampling error. They are intended for the benefit of other researchers and data users. Like Research Articles, Methodological Insights undergo double-blind external peer review and institutional review.

| 对照维度 | 期刊条文 | 现稿 v4 AJIM 对应位置与内容 | 升级稿要补的适配 |
|---|---|---|---|
| 研究问题与主题 | understanding and improving the health of populations and the delivery of health care，population health research significance | 题名、Abstract 与 Introduction：加拿大 12 个工伤补偿辖区 1982–2025 受理失时索赔与 1993–2025 受理死亡双序列长期趋势、辖区差异、2024 年 NWISP 与 KSM 双来源差异与 2025 年年龄、事件、行业、职业四维结构错位 | 按 Health Reports 读者改写题名与引言，把问题落在「加拿大行政统计能测量什么、不能测量什么」的人群健康监测主题，突出对研究者和数据使用者的方法学价值 |
| 研究类型 | Research Articles 或 Methodological Insights，原稿须在投稿时注明类型，作者应思考 issues or themes 而非数据描述 | 描述性生态分析加测量审计，含分析计划锁定、样本流、14 个敏感性场景、σ 与 β 收敛、双来源核对与 2025 年四维结构 | 拟按 Methodological Insights 定位重写（数据质量、口径断点、双来源差异、抑制细胞与结构错位），压缩为方法与数据质量导向的论文，不以数据描述堆砌 |
| 数据类型 | analyses of Canadian national/provincial representative surveys or Canadian national/provincial administrative databases，Encourages the sharing of methodological information among those engaged in the analysis of health surveys or administrative databases | AWCBC NWISP 2023–2025 报告 Table 1（失时索赔 1982–2025，12 辖区）与 Table 22（受理死亡 1993–2025，X 细胞 55 个）及 2025 年四本维度工作簿，另用 Tucker 与 Keefe 2026 报告所引 KSM 2024 做双来源核对，公开汇总计数，无个体数据 | 保留公开汇总与可复现代码，把 2024 年 NWISP 与 KSM 的逐辖区差异、X 细胞处理、QC 2022 与 ON 2024 断点列为数据质量主题，符合 administrative data 与 methodological information sharing |
| 方法 | Findings should be presented with appropriate indicators of measurement error or uncertainty（confidence intervals），resampling techniques like bootstrapping where indicated | 对数线性趋势与移动块 bootstrap 95% CI、Newey-West 对照、10 个失时索赔与 4 个死亡敏感性场景、σ 与 β 收敛、HHI、Spearman 相关、2024 年双来源逐辖区核对 | 在 3,500 词内保留核心方法与不确定性指标，把细节压入表图与补充 Excel，明确方法学定位，删去与主题无关的方法描述 |
| 地域与人群 | Canadian national/provincial surveys or administrative databases，国际比较研究亦可 | 加拿大 12 个省与地区工伤补偿辖区，受理失时索赔与受理死亡计数，非发生率、非个体风险 | 完全对口，保留「受理计数不是发生率」的边界与未覆盖工人（非补偿覆盖就业）的说明 |
| 结论与含义 | 长期目标为理解与改善人群健康，To maintain Statistics Canada's position as a neutral and objective information provider，opinions related to current or previous policies or directions for future policies should be avoided | 结论为受理失时索赔下降与受理死亡点估计上升、辖区异质、无 σ 与 β 收敛证据、2024 双来源差异大、2025 结构错位，明确非因果 | 结论保持中性、不写政策建议，把含义落在监测口径、数据使用与后续研究，不写政策方向 |

文章类型结论：现稿内容为行政统计受理计数的测量审计（数据质量、口径断点、双来源差异、抑制规则、结构错位），与 Methodological Insights 的 data quality 定位最吻合，拟按 Methodological Insights 投稿。Research Article 与 Methodological Insights 的字数、摘要、表图与文献上限相同（3,500 词、250 词、7 件、50 条），升级时若编辑定位更偏 Research Article，只需切换投稿类型标注，不改变硬性门槛。Health Briefs 上限 2,000 词与 5 件表图、30 条文献，现稿含五个研究问题与多项敏感性，不按 Brief。

## 五、首选 Health Reports 的硬性要求与本稿差距（以 Manuscript_en_v4_AJIM.md 为基线）

v4 现稿状态（2026-12-27 核验）：272 行，68,945 字节，SHA-256 a742030c…，摘要 245 词（含标签 249），正文 7,382 词，6 表 3 图，19 条参考文献，STROBE Reported 29/29 = 100%。

| 编号 | Health Reports 硬项（官方作者指南 2026-12-30 直读） | 本稿 v4 现状 | 升级动作 |
|---|---|---|---|
| 1 | Research Article 与 Methodological Insights 英文不超过 3,500 词（不含摘要、关键词、表图、文献） | 正文 7,382 词 | 压缩不少于 3,882 词（约 53%），以测量审计主线重组，删重复叙述与过度描述，细节移入 7 件表图上限内或删除 |
| 2 | 结构式摘要 250 词，标题固定为 Background、Data and methods、Results、Interpretation | 245 词，标题 Background、Methods、Results、Conclusions | 改标题为 Data and methods 与 Interpretation，重写摘要至不超过 250 词并与正文数字一致 |
| 3 | 关键词 3 至 10 个，可用 MeSH 词 | 6 个 | 保留并核对 MeSH 词 |
| 4 | 表图合计不超过 7 件（7 表或 7 图或合计 7 件） | 6 表加 3 图共 9 件 | 减少 2 件，例如合并表 3 与表 5，或把 1 至 2 件降为补充 Excel 附件，保留正文 7 件 |
| 5 | 参考文献不超过 50 条，Vancouver 上标数字制 | 19 条，AMA 方括号数字制，含 4 条 AJIM 自引 | 改 Vancouver 上标，删 4 条 AJIM 自引，补 3 条 Health Reports 自引，总数约 18 至 22 条 |
| 6 | 正文分节 Introduction、Data and methods、Results、Discussion，只允许一级小标题，标题层级与现稿 Materials and Methods、Results、Discussion、Conclusions 不同 | 现稿有 Materials and Methods、Results、Discussion、Conclusions 与 Data Availability、Ethics、References、Figure Legends 等节 | 改为 Introduction、Data and methods、Results、Discussion 四节，Conclusions 并入 Discussion 末段，声明置于文末，去掉二级以上小标题 |
| 7 | 被动语态，示例用 The results showed 而非 We show | 现稿多处 We 主动语态 | 全文逐句改为被动语态与客观表述 |
| 8 | 须含 What this paper adds 两段要点框，第一段 What is already known on this subject，第二段 What does this study add | 现稿无 | 新写两段要点，各 2 至 4 条 bulleted sentences，与摘要和正文一致 |
| 9 | Discussion 不写或只写极少数数字，避免无证据限定的结论，不写对现行或未来政策的意见 | 现稿 Discussion 含较多数字与政策含义讨论 | Discussion 改为以定性归纳为主，删政策方向表述，保留 Limitations 与中性含义 |
| 10 | 投稿要求：单份 MS Word 文件含 title page、abstract、word count、表图数量与正文，双倍行距 12pt，无修订痕迹，表图以独立 MS Excel 文件随邮件发至 statcan.healthreports-rapportssante.statcan.gc.ca，每个表或图一个文件，图的源数据放同一表格 | 现稿为 Markdown 加 AJIM 投稿包，DOCX 与图件为 TIFF/PNG | 新建 Health Reports 专用投稿包，含单 Word 主文件、表图独立 Excel（含源数据）、cover letter，邮件正文与附件命名按期刊要求 |
| 11 | 审稿为编辑初筛后至少 2 名外审，同时 Health Canada、PHAC 与 Statistics Canada 高层机构审查，强调非党派、客观、中立 | 现稿中性描述，但含针对加拿大政策与补偿制度的讨论 | 删政策评论与制度建议，保持中立测量审计语气，中文与中国制度对照段按健康监测口径改写或删去 |
| 12 | 录用后期刊保留检查数据程序与输出的权利以确保可复现 | 公开仓库与脚本已备 | 公开仓库补 Health Reports 版本稿、STROBE、脚本与 README，匿名回读一致 |
| 13 | ICMJE 风格，STROBE 报告规范（本稿为观察性研究） | STROBE v4 Reported 29/29 = 100% | 出 Health Reports 版 STROBE 清单，行号锚点更新到新稿 |
| 14 | 本刊自引不少于 3 条（全局规则 23） | 现稿 4 条 AJIM 自引，Health Reports 自引 0 条 | 并入 3 条 Health Reports 自引，见第八节，正文实质引用 |

## 六、备选 WORK 的 scope 与硬项（SAGE 2026-12-30 检索快照）

原文引句：WORK: A Journal of Prevention, Assessment & Rehabilitation is an interdisciplinary, international journal which publishes high quality peer-reviewed manuscripts covering the entire scope of the occupation of work. The journal's subtitle has been deliberately laid out: The first goal is the prevention of illness, injury, and disability. When this goal is not achievable, the attention focuses on assessment to design client-centered intervention, rehabilitation, treatment, or controls that use scientific evidence to support best practice.

- 指标：录用率 37.7%，首决 4 天，同行评审 78 天，投稿到录用 230 天，录用到在线 25 天（SAGE 官网 2026-12-30）。
- 硬项：Research article 不超过 7,500 词，文献不超过 50 条，表图不超过 10 件（SAGE 投稿指南 2026-12-30 检索快照）。
- 判断：scope 条文命中 prevention of illness, injury, and disability，录用率 37.7% 为三档最高且 0 APC，但刊物重心含康复、职业治疗与 ergonomics，投稿到录用中位 230 天，且现稿 7,382 词略超需压缩，列备选。

## 七、保底 Medicine (Baltimore) 的 scope 与政策

- 收录与分区：SCIE，2025 JIF 2.0，JCR Q2（2024 医学综合 113/336 二手），新锐 2026 医学 4 区。
- 录用与周期：接受率约 53.2%，首决约 28 天，投稿到录用中位 110 天（二手，登记表 2026-12-24）。
- 费用：Original Studies APC USD 2,250（Ovid Instructions 2026-12-27 直读）。
- 政策约束：官方要求公开数据集分析须有独立证据支持主发现，否则通常不考虑。本轮列保底的前提是升级稿补足独立验证（在 AWCBC 内部跨来源 KSM 之外，补至少一项独立外部对照或独立来源验证）并在 Methods 与 Discussion 写明证据链，未补足不启用。

## 八、本刊自引核验（Health Reports 不少于 3 条，2026-12-30 核验）

检索记录：PubMed E-utilities 三组检索式，其一 "Health Rep"[journal] AND (occupational OR "work-related" OR industry OR employment) AND (2021:2026[dp]) 得 32 条，其二 "Health Rep"[journal] AND (injury OR injuries OR "workers' compensation" OR surveillance OR "administrative data") AND (2020:2026[dp]) 得 136 条，其三 "Health Rep"[journal] AND (occupational OR "workers' compensation" OR "work-related injury" OR workplace) 得 793 条。结果：近 5 年 Health Reports 没有直接针对加拿大工伤补偿（AWCBC 或 NWISP）受理计数、长期趋势或测量审计的论文，仅 2007 年 Wilkins 与 Mackenzie 的 Work injuries 与 2003 年 Repetitive strain injury，均超出近 5 年窗口。按全局规则 23 的替代条款，写明检索式与原因并改用最接近主题的 3 条真实文章，另 1 条留档。

1. Liu L, Contreras G, Thompson W. Suicide mortality by occupation and industry in Canada: A population-based study, 2016 to 2023. Health Rep. 2026;37(12):20-39. doi:10.25318/82-003-x202601200002-eng（PMID 43197712）。内容：2016 年加拿大人口普查健康环境队列 3,836,790 名 25 至 64 岁在职成人随访至 2023 年，按职业与行业估计自杀死亡年龄标准化率与率比。引用用途：引言与讨论的加拿大职业与行业健康监测段，支撑 2025 年行业与职业结构分析和按职业行业分层监测的必要性。
2. Antonipillai V, Ng E, Baumann A, Crea-Arsenio M, Kohen D. Work precarity, employment characteristics and health among Canada's long-term care and seniors' home workers during the COVID-19 pandemic. Health Rep. 2024;35(2):3-16. doi:10.25318/82-003-x202400200001-eng（PMID 38411496）。内容：2021 年长期护理与养老院工作者调查 n=2,051，就业不稳定与健康结局的关联按移民身份分层。引用用途：讨论部分说明就业不稳定与工作条件影响工人健康与报告，支撑受理计数不能等同于全部工人风险、结构错位讨论与监测局限。
3. Christopher G, Biswas A, Lang JJ, Prince SA. Occupational and sex differences in active commuting among Canadian workers from 2006 to 2016. Health Rep. 2024;35(9):3-15. doi:10.25318/82-003-x202400900001-eng（PMID 39292856）。内容：2006、2011、2016 年人口普查微观数据，加拿大工人职业类别与性别的积极通勤差异与 2006 至 2016 年趋势。引用用途：引言与讨论的加拿大工人职业异质性段，说明职业分层分析的价值与不同职业群体健康行为与风险的差异。
4. 留档备选：Biswas A, Chen C, Prince SA, Smith PM, Mustard CA. Daily accelerometer-measured physical activity patterns and associations with cardiometabolic health among Canadian working adults. Health Rep. 2023;34(3):15-29. doi:10.25318/82-003-x202300300002-eng（PMID 36921073）。

核验记录：
- `cite_batch` 对这 4 条 DataCite DOI 返回 unchecked=4（10.25318 前缀为 DataCite 注册，不在 Crossref 库），改用 PubMed PMID 逐条 `cite_verify`，4 条全部 ok，题名、作者、年份、刊名、页码均匹配（证据 ev-342de5ccec89、ev-c595a185e14e、ev-a8406b094d8f、ev-7d7ffa10ceb9）。
- `retraction_check` 对 4 条 DOI 返回 unknown（Crossref 无记录），不能作为 clean 证据，已在记录中如实标注。PubMed 页面 2026-12-30 直读 4 条记录均无撤稿声明。
- 卷期页来源：PubMed 页面 2026-12-30 直读（Liu 2026 为 37(12):20-39，Antonipillai 2024 为 35(2):3-16，Christopher 2024 为 35(9):3-15，Biswas 2023 为 34(3):15-29）。DOI 注册库 `paper_cite` 只回作者 Statistics Canada 与年份，不含卷期页，故卷期页以 PubMed 记录为准。
- 自引计数：3 条（满足不少于 3 条），全部 2024 至 2026 年、Health Reports 本刊、经 PubMed 元数据核验，可在引言与讨论实质引用。

## 九、三档推荐总表与排序说明

| 档位 | 期刊 | 收录与分区（来源日期） | IF | 录用率与周期 | APC | 档位理由 |
|---|---|---|---|---|---|---|
| 首选 | Health Reports（Statistics Canada） | SCIE+SSCI，2025 JCR Q1 PEOH 101/443，中科院 2025 医学 3 区，新锐 2026 医学 2 区，非 Top（LetPub 与 ai4paper 与 xueshu 与 x-mol 2026-12-30 二手，待 Clarivate 与官方分区表复核） | 3.4（2025），五年 3.9，JCI 0.98（二手，StatCan 官方页 2026-09-17 记 2024 IF 3.3 与五年 4.4） | 录用率官方未公开，评审流程正常 4 至 6 周（官方作者指南 2026-12-30 直读） | 0 APC | 加拿大国家统计局官方刊，Canadian national/provincial administrative databases 与 methodological information sharing 条文直接命中，Methodological Insights 覆盖 data quality，与 AWCBC 测量审计最对口，Q1 与 0 APC，邮件投稿不依赖外部投稿门户 |
| 备选 | WORK: A Journal of Prevention, Assessment & Rehabilitation | SCIE，2025 JIF 1.6，PEOH 301/445 推算 Q3，中科院 2025 医学 4 区（SAGE 官网与 x-mol 2026-12-30） | 1.6（2025） | 录用 37.7%，首决 4 天，同行评审 78 天，投稿到录用 230 天（SAGE 官网 2026-12-30） | 订阅 0 APC | scope 写明 prevention of illness, injury, and disability，录用率 37.7% 高于首选，但重心含康复与职业治疗，投稿到录用 230 天，列备选 |
| 保底 | Medicine (Baltimore) | SCIE，2025 IF 2.0，JCR Q2 二手，新锐 2026 医学 4 区（登记表 2026-12-27） | 2.0（2025） | 录用约 53.2%，首决约 28 天，投稿到录用中位 110 天（二手） | APC USD 2,250 | 录用率最高但为综合医学刊，APC 高，公开数据须独立证据，升级稿补足独立验证后再启用 |

排序说明：按 2026-12-28 用户令，按「录用率、审稿速度、门槛」三问比较并优先无 APC。Health Reports 的录用率官方未公开，其余两刊为 37.7% 与约 53.2%，但 Health Reports 的 scope 与数据来源条文（Canadian national/provincial administrative databases 与 methodological information sharing 与 Methodological Insights）为三刊唯一直接命中 AWCBC 行政统计测量审计者，且 Q1、0 APC、4 至 6 周审稿，判定为首选。WORK 录用率 37.7% 与 0 APC，但重心含康复与职业治疗且投稿到录用 230 天，列备选。Medicine 录用率最高但 APC USD 2,250 且公开数据政策要求独立证据，列保底。CJPH 同为加拿大公共卫生刊但指标更低、录用率未公开、测量审计匹配度较低，不列三档。JOMT 因 A 车道预留与 APC 高排除。

## 十、下一步（R-04 第③步，按 Health Reports 标准做实质内容升级）

1. U1 定位与结构重组：按 Methodological Insights 重写题名、摘要（250 词四标题 Background、Data and methods、Results、Interpretation）、引言与讨论，把主线从「长期趋势描述」转为「加拿大工伤补偿行政统计能测量什么、何处不可靠」的测量审计，正文压缩至不超过 3,500 词，改为 Introduction、Data and methods、Results、Discussion 四节与一级小标题，全文被动语态，Discussion 少数字且不写政策意见，加 What this paper adds 两段要点框。
2. U2 表图与自引：6 表 3 图压至不超过 7 件，删 4 条 AJIM 自引，并入 3 条 Health Reports 自引（Liu 2026、Antonipillai 2024、Christopher 2024），参考文献改 Vancouver 上标且不超过 50 条。
3. U3 实质增强与外部验证：保留 2024 年 NWISP 与 KSM 双来源逐辖区核对、X 细胞处理与 QC 2022 与 ON 2024 断点分析，补至少 1 项独立外部对照（如加拿大官方就业、伤残或省级补偿年报的独立汇总），形成不少于 3 项稳健性与敏感性分析并含至少 1 项外部对照，创新性实质自评不低于 36/40。
4. U4 门禁全链：重跑数字对账、STROBE 不低于 95%、门 A 逐页、门 B 至少 3 家不同厂商独立对抗并复评至少 2 家含至少 1 家新厂商 P0 清零、门 C、writing-gate、paper_quality_gate PASS 与公开仓库匿名回读一致。
5. U5 投稿包：按 Health Reports 要求建单份 MS Word 主文件（title page、abstract、word count、表图数量、正文）、表图独立 Excel 文件（含源数据）、cover letter 与邮件正文，投递邮箱 statcan.healthreports-rapportssante.statcan.gc.ca，投稿前重查在投锁与台账，拿稿号立即上锁并记台账、PROGRESS、看板 T-0086。

## 十一、本轮边界与证据文件

- 本轮未改 Manuscript_en_v4_AJIM.md、Manuscript_en_v1 至 v3、中文 v5、图件、原始数据、STROBE v4、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿，未上锁。任务池 R-04 保持未完成。
- 证据文件：`_src/round015_awcbc/retreat_r04/check_locks_r04_20261230.py`、`r04_lock_ledger_check_20261230.json`、`health_reports_sources_20261230.md`、`health_reports_selfcite_20261230.json`，以及同目录 `退稿处理记录_R-04_20261230.md`。
- 期刊登记补录：`期刊登记表.md` 末尾新增 2026-12-30 候选补登（Health Reports）。
