# Manuscript_en_v4_AJIM 改稿与核验记录

- 时间：2026-12-27（Asia/Shanghai）
- 对象：round-015 候选 3（AWCBC 12 辖区受理失时索赔与受理死亡，American Journal of Industrial Medicine 改投）
- 动作：按门 B 对抗审稿 v3 复评记录（对抗自审_en_v3_AJIM.md）的裁决，出 Manuscript_en_v4_AJIM.md，落实已采纳的四项 P1（P1-A 至 P1-D），并同步 Title Page v3、STROBE v4 与验证脚本。

## 一、Manuscript_en_v4_AJIM.md 改动

- 新文件 Manuscript_en_v4_AJIM.md：68,945 字节，272 行，SHA-256 a742030ca619412689ab6caf1cdbaea65a1df09889f9e17cfc444c8b0d3bfa23。v3 未改，SHA-256 aa5bd375806730e5749c7d0ea01fc1378cc93916673442f9bff823cefde7de47。
- 构建脚本 build_manuscript_en_v4_ajim.py 断言 5 处替换各唯一命中，只改 5 行（13、15、117、200、210），行数保持 272，STROBE 全部行号锚点有效。
- P1-A：L13 摘要 Results 的 No sigma or beta convergence was found. 改为 No evidence of sigma or beta convergence was found. 并在 L15 删去 in accepted counts 三个词，摘要词数由 v3 的 246 词、含标签 250 词变为 v4 的 245 词、含标签 249 词，守住 250 词含标签上限。
- P1-B：L210 结论第 1 条 accepted fatalities rose 补 in point estimates，改为 while accepted fatalities rose in point estimates from 758 in 1993 to 970 in 2025。
- P1-C：L117 表 3 注补一句，说明 Change 比较首尾两年、对数线性年变化拟合整段年份，非单调或波动序列两者可反号（Because change compares the first and last years and the annual change is fitted across all years, the two measures can have opposite signs for non-monotonic or fluctuating series.）。
- P1-D：L200 的 2.000 倍 ON 与 NL 解释改为 is consistent with unverified explanations such as a data version, double counting, or definitional adjustment rather than a change in true risk, pending official clarification，标为未验证解释并待官方澄清。
- 未改数值、表 1 至表 6 主体、图 1 至图 3 图注、19 条参考文献与结论方向。

## 二、Title Page v3 与 STROBE v4

- Title_Page_AJIM_v3.md：37 行，3,135 字节，SHA-256 e8afdd7188c271b001fb51e25e77d898e5848e5e5373b51addeb68a8e71fa8d4。同名 DOCX 37,557 字节，SHA-256 84800214a1ae5d5814809fa9c3c47085f7cec9825c79a1ccb04a4831401fee53。同名 PDF 1 页，102,932 字节，SHA-256 1f549f6f3178db6593b2b4406afd1e7c0a9515d21934fdd7b511a8f1197aabe9。
- Title Page v3 由 v4 稿件重算：摘要词数更新为 245 词、含标签 249 词，正文 7,382 词，6 表 3 图 19 条文献，Data availability 保留公开仓库链接。Title Page v2 未改。
- STROBE_checklist_en_v4_AJIM.md：77 行，17,195 字节，SHA-256 2cc0b5cb317e82d587bdf333fa874859c53c55328e4a5b8d0c739c7798e52906。Reported 29，Partial 0，Not applicable 5，适用覆盖率 29/29 = 100%。
- STROBE v4 更新稿件与标题页哈希、1a 词数 245 与 249、16a 补表 3 注与摘要 evidence of 的对应句，第 3 节改为 v1 到 v4 变更记录（含 v4 五处改动）。

## 三、独立核验与门禁

- verify_manuscript_en_v4_ajim.py：57 项检查 0 失败 PASS，结果 verify_manuscript_en_v4_ajim.json。含 G10 至 G13 逐项核对 P1-A 至 P1-D、A5、A5b、A5c 确认 v1 至 v3 未改、A6 确认 272 行不变、N1 数字 token 溯源。
- verify_title_page_ajim_v3.py：39 项检查 0 失败 PASS，结果 verify_title_page_ajim_v3.json。
- verify_strobe_en_v4_ajim.py：203 项检查 0 失败 PASS，结果 verify_strobe_en_v4_ajim.json。
- writing_check：Manuscript_en_v4_AJIM.md 通过（57,737 字，引号 0、破折号 0、分号 0、省略号 0、AI 腔无），STROBE_checklist_en_v4_AJIM.md 通过，Title_Page_AJIM_v3.md 通过。
- gate_text：三件均 FAIL 0 / WARN 0（输出「可交付（WARN 需人工判）（FAIL 0 / WARN 0）」）。
- writing-gate：Manuscript_en_v4_AJIM.md PASS（AI 率 58.4 low，无阻断项，无警告项）。STROBE_checklist_en_v4_AJIM.md PASS（AI 率 59.7 low，无阻断项，无警告项）。Title_Page_AJIM_v3.md PASS_WITH_WARN（AI 率 72.2 medium，结构化字段文本警告非阻断，与 v2 同类）。
- paper_quality_gate 对阶段 3 复跑 PASS 100/100（创新性 40、学术性 30、论文质量 30）。
- 脚本与日志在 _src/round015_awcbc/alt_journal/（build_manuscript_en_v4_ajim.py、verify_manuscript_en_v4_ajim.py、build_title_page_ajim_v3.py、verify_title_page_ajim_v3.py、build_strobe_en_v4_ajim.py、verify_strobe_en_v4_ajim.py、run_gates_en_v4_ajim.py 与各日志）。

## 四、边界与下一步

- 未改：Manuscript_en_v1 至 v3_AJIM.md、Title_Page_AJIM_v1 与 v2、旧 STROBE 清单、Supplementary Table S1、figures_en_AJIM、COI 披露表、中文 v5 稿件、图件与源数据、阶段 1 与阶段 2 文件、创新性评估、目标刊推荐、本刊自引核验、公开仓库、投稿台账与投稿锁。未投稿，未推飞书。
- 下一步：按 AJIM 须知做门 A 排版校样（含行号），门 C 机械检查，公开仓库同步 v4 与匿名回读，复核在投锁后提交。
