# Manuscript_en_v3_AJIM 改稿与核验记录

- 时间：2026-12-27（Asia/Shanghai）
- 对象：round-015 候选 3（AWCBC 12 辖区受理失时索赔与受理死亡，American Journal of Industrial Medicine 改投）
- 动作：按门 B 对抗审稿 v1 记录（对抗自审_en_v1_AJIM.md）的裁决，出 Manuscript_en_v3_AJIM.md，修复 P0-1 与已采纳 P1 及两项 P2，并同步 Title Page v2、STROBE v3 与验证脚本。

## 一、Manuscript_en_v3_AJIM.md 改动

- 新文件 Manuscript_en_v3_AJIM.md：68,688 字节，272 行，SHA-256 aa5bd375806730e5749c7d0ea01fc1378cc93916673442f9bff823cefde7de47。v2 未改，SHA-256 cd481fc8a02ae4f4f0fc91adfc5ea9d4b8f8bac80dc7d154ec81fedd97689f89。
- 构建脚本 build_manuscript_en_v3_ajim.py 断言 21 处替换各唯一命中，只改 13 行（11、13、15、43、59、137、155、159、182、200、204、206、220），行数保持 272，STROBE 全部行号锚点有效。
- P0-1：L220 Data Availability 删除含作者用户名的 GitHub 链接，改为公开仓库并说明链接见独立 Title Page。盲审主文件全文无 github、用户名、作者姓名、单位、邮箱与 ORCID。
- P1-1（部分采纳）：L43 补主序列选择理由，NWISP 公布值保持 44 年同一来源口径，KSM 校正 2024 与截至 2023 子序列作敏感性，补全期失时索赔年变化 −2.05%、−2.12% 与 −2.24%。
- P1-2：L59 与 L182 并列移动块 bootstrap 95% CI（−0.12% 至 +1.34%）与 Newey-West 3 年滞后 95% CI（+0.39% 至 +1.23%），说明移动块 bootstrap 为预先设定的主区间，并将受理死亡长期上升定位为点估计模式而非确证趋势。
- P1-3：L159 首次出现处定义结构失配仅指两套受理计数分布的秩次不一致（前五类目重合少、Spearman 秩相关低或为负），与风险差异无关。L13 与 L15 摘要补 point estimates 与 accepted counts 限定。L182 讨论改为 accepted-count distributions。
- P1-4（部分采纳）：L59 首句补计数比只作两套受理计数的相对量级，不作风险指标。
- P1-5：L13 摘要 Results 改为 accepted fatalities rose in point estimates from 758 in 1993 to 970 in 2025。摘要词数由 v2 的 244 词、含标签 248 词改为 v3 的 246 词、含标签 250 词，不超过 250 词上限。
- P1-6：L200 的 looks more like ... than 改为 is consistent with ... rather than。
- P1-7：L137 与 L204 写明 beta 样本仅 10 至 11 个辖区、sigma 序列每年 9 至 12 个辖区、收敛检验功效低，未检出不能排除真实收敛，并补 NL 与 ON 不计无失时永久伤残的定义差异对 sigma 离散度的影响。
- P2：L137 与 L155 将 beta 收敛标注探索性。L206 政策段补公开维护计数定义变更日志的建议。
- 未改数值、表 1 至表 6、图 1 至图 3 图注、19 条参考文献与结论数字。

## 二、Title Page v2 与 STROBE v3

- Title_Page_AJIM_v2.md：37 行，3,135 字节，SHA-256 cbadad98f632f5a8bbfd36a8b13bc4c611cf1eb7fe04268fb01976490c35dd38。同名 DOCX 37,557 字节，SHA-256 bb6577b1e7735a011c2f9d350673103ae69894841d619f7b99b5a2a2ec2212fa。同名 PDF 1 页，102,936 字节，SHA-256 f34a078abc31996f453cdebf744523f2b289aadb742f101509cb3b37bfabbd01。
- Title Page v2 由 v3 稿件重算：摘要词数更新为 246 词、含标签 250 词，正文 7,372 词，6 表 3 图 19 条文献，Data availability 保留公开仓库链接。Title Page v1 未改。
- STROBE_checklist_en_v3_AJIM.md：78 行，16,910 字节，SHA-256 d5f48f40920a2f322bb8405a9bacfb9d4bccbf271cd8c6b66ac65308191d527b。Reported 29，Partial 0，Not applicable 5，适用覆盖率 29/29 = 100%。
- STROBE v3 更新稿件与标题页哈希、1a 词数 246 与 250、第 9 与 12e 条补主序列理由与敏感性斜率、16a 补两种区间与低功效、19 补定义差异、20 补结构失配定义、22 改为盲审 Data availability 指向 Title Page L29，第 3 节改为 v1 到 v3 变更记录。

## 三、独立核验与门禁

- verify_manuscript_en_v3_ajim.py：52 项检查 0 失败 PASS，结果 verify_manuscript_en_v3_ajim.json。含 G1 至 G9 逐项核对 P0-1 与 P1 与 P2 修复、B3 与 B4 盲审链接指向、N1 数字 token 溯源、A2 摘要 246 与 250、A5 与 A5b v1 与 v2 未改、A6 272 行不变。
- verify_title_page_ajim_v2.py：39 项检查 0 失败 PASS，结果 verify_title_page_ajim_v2.json。
- verify_strobe_en_v3_ajim.py：201 项检查 0 失败 PASS，结果 verify_strobe_en_v3_ajim.json。
- writing_check：Manuscript_en_v3_AJIM.md 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），STROBE_checklist_en_v3_AJIM.md 通过，Title_Page_AJIM_v2.md 通过。
- gate_text：三件均 FAIL 0 / WARN 0。
- writing-gate：Manuscript_en_v3_AJIM.md PASS（AI 率 58.4 low，无阻断项，无警告项）。STROBE_checklist_en_v3_AJIM.md PASS_WITH_WARN（AI 率 60.0 low，无 LLM 高频词，4 处 limitation 标记属提示项非阻断）。Title_Page_AJIM_v2.md PASS_WITH_WARN（AI 率 72.2，结构化字段文本警告非阻断，与 v1 同类）。
- paper_quality_gate 对阶段 3 复跑 PASS 100/100（创新性 40、学术性 30、论文质量 30）。
- 脚本与日志在 _src/round015_awcbc/alt_journal/（build_manuscript_en_v3_ajim.py、verify_manuscript_en_v3_ajim.py、build_title_page_ajim_v2.py、verify_title_page_ajim_v2.py、build_strobe_en_v3_ajim.py、verify_strobe_en_v3_ajim.py、run_gates_en_v3_ajim.py 与各日志）。

## 四、边界与下一步

- 未改：Manuscript_en_v1_AJIM.md、Manuscript_en_v2_AJIM.md、Title_Page_AJIM_v1.md 与其 DOCX 与 PDF、Supplementary Table S1、旧 STROBE 清单、figures_en_AJIM、COI 披露表、中文 v5 稿件、图件与源数据、阶段 1 与阶段 2 文件、创新性评估、目标刊推荐、本刊自引核验、公开仓库、投稿台账与投稿锁。未投稿，未推飞书。
- 下一步：请至少 2 家不同厂商模型（含至少 1 家新厂商）对 v3 复评确认 P0 清零，随后按 AJIM 须知做门 A 排版校样、门 C、公开仓库同步与匿名回读。
