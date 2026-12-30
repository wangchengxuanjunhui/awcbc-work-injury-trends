# 门 C 机械检查、writing-gate 与质量门禁记录 · Health Reports 英文升级稿 v4.1（2026-12-30）

- 稿件：`Manuscript_en_v4.1_HealthReports.md`（194 行，37,048 字节，LF 字符 36,772，SHA-256 5171907856628aabe9016fcc93ab0c1daf79550e09a6fe0288aff13d17b44daa）
- 配套补充材料：`Supplementary_Table_S2_HealthReports.md` 至 `Supplementary_Table_S5_HealthReports.md`（S2 2,068 字节，S3 3,300 字节，S4 6,924 字节，S5 2,453 字节）
- 工具：`gate_text.py`、`writing-gate.py`、`writing_check.py`、`paper_quality_gate.py`
- 校验脚本：`_src/round015_awcbc/retreat_r04/check_gateC_en_v4_1_HealthReports.py`
- 校验结果：`_src/round015_awcbc/retreat_r04/check_gateC_en_v4_1_HealthReports_result.json`，59 项断言 0 失败 PASS

## 一、三项门禁

| 工具 | 输出文件 | 结果 |
|---|---|---|
| gate_text（主稿与 S2 至 S5 共 5 件） | `_src/round015_awcbc/retreat_r04/gate_text_en_v4_1_gateC_*.txt` | 5 件均 FAIL 0 / WARN 0，结论可交付 |
| writing-gate（5 件） | `writing_gate_en_v4_1_HealthReports_manuscript.txt` 与 `writing_gate_en_v4_1_S2_HealthReports.txt` 至 `S5_HealthReports.txt` | 主稿判定 PASS_WITH_WARN，AI 率 61.0 low（警告阈值 60），防御性命中 1 非阻断，AI 腔命中 0。S2 至 S5 均 PASS_WITH_WARN，AI 率 63.1 / 66.6 / 64.3 / 64.5，防御性命中 0，AI 腔命中 0 |
| paper_quality_gate | `Quality_gate_report.md` 与 `_src/round015_awcbc/retreat_r04/paper_quality_gate_en_v4_1.txt` | 创新性 40/40，学术性 30/30，论文质量 30/30，总分 100/100，结论 PASS，2026-12-30 17:04 生成 |

## 二、结构与内容核验

- 194 行，LF 字符 36,772，磁盘字节 37,048，磁盘 SHA-256 与修订记录、STROBE v4.1、门 A 校样记录一致。v1 至 v4 Health Reports 稿与 v4 AJIM 稿 SHA-256 冻结未变。
- 摘要 238 词不含标签、244 词含标签，均不超过 245 词与 250 词上限。四标题 Background、Data and methods、Results、Interpretation 顺序正确。
- 正文 3,232 词，What this paper adds 框 167 词，合计 3,399 词，不超过约 3,400 词目标且距 3,500 词硬上限余量 101 词。分节 Introduction 290、Data and methods 914、Results 1,335、Discussion 693 词。
- 关键词 7 个。17 条 Vancouver 文献按正文首现顺序 1 至 17 连续编号且全部被引。Health Reports 本刊自引 3 条（编号 12 Christopher 2024、13 Liu 2026、17 Antonipillai 2024）。
- 正文表 4 幅编号 Table 1 至 Table 4，图注 3 条 Figure 1 至 Figure 3，表图合计 7 件不超过 7 件上限。无 Table 5 与 Table 6 残留。
- writing_check 对主稿与 S2 至 S5 共 5 件全部通过，破折号 0，分号 0，省略号 0。

## 三、身份词与旧表述扫描

- 主稿与 S2 至 S5 共 5 件扫描 12 个身份词（作者姓名、单位、邮箱、ORCID、学校域名、仓库名与账号）均 0 命中。
- 主稿无中文字符，无未完成标记。
- v3 与 v4 的旧表述 11 项清零，含 were treated as provisional、same direction、cross-ranks、inactivity、flat or falling 等。

## 四、关联门禁与单据核对

- `verify_en_v4_1_healthreports.py` 75 项断言 0 失败 PASS。
- 数字对账 `check_numbers_en_v4_1_HealthReports_result.json` 168 项断言 0 失败 PASS。
- 门 A v4.1 校样核验 `verify_gate_a_proof_healthreports_v4_1_result.json` 21 项断言 0 失败，summary 为 PASS，源稿 SHA-256 一致。
- STROBE 清单 v4.1 适用子项 Reported 28/29 = 96.6% 达到 95% 门槛。
- 新版手册两项阶段 3 文件在位：`论证链自检.md` 与 `AI使用记录.md`，已同步门 C 已过状态，`verify_new_rule_files_r04_20261230.py` 49 项断言 0 失败 PASS。

## 五、结论

门 C 机械检查 FAIL 0，writing-gate 全部 PASS 或 PASS_WITH_WARN 且无阻断项，paper_quality_gate PASS 100/100。v4.1 稿件无需改动，等待下一步公开仓库同步到 v4.1 材料并做匿名回读一致核验，随后制作投稿包与阶段 6 投稿就绪检查记录。
