# 门 A 逐页目检记录 · Health Reports 投稿排版校样 v4.1

- 日期：2026-12-30（Asia/Shanghai）
- 检查对象：`GateA_proof_Manuscript_en_v4.1_HealthReports.pdf`（20 页，691,670 字节，SHA-256 689991511000b8465182073a88b498c02d77553700f74f8c323490d46e1e34ed）与同源 `GateA_proof_Manuscript_en_v4.1_HealthReports.docx`（1,497,925 字节，SHA-256 3fd196e4fc821606a781fde8c5bc89d505b9f80be9984695ef6ed0c1c8951f93）。
- 源稿：`Manuscript_en_v4.1_HealthReports.md`（194 行，37,048 字节，SHA-256 5171907856628aabe9016fcc93ab0c1daf79550e09a6fe0288aff13d17b44daa），构建前后未变。
- 构建脚本：`_src/round015_awcbc/retreat_r04/build_gate_a_proof_healthreports_v4_1.py`，元数据 `gate_a_proof_healthreports_v4_1_meta.json`。
- 方法：A4，2.54 cm 边距，Times New Roman 12 pt，正文与参考文献与图注双倍行距，三线表单倍行距，连续行号，页脚 Page X of 20，按源稿顺序排入 4 表与 3 幅英文图。以 `render_gate_a_pages_healthreports_v4_1.py` 按 110 dpi 渲染 p001 至 p020 共 20 张 PNG，拼 10 张两页版图，全部用 `read_image` 逐页看完。
- 版式复核：`verify_gate_a_proof_healthreports_v4_1.py` 21 项断言 0 失败 PASS，结果 `verify_gate_a_proof_healthreports_v4_1_result.json`。行号 2 至 423 连续无跳号，页脚每页恰 1 次，4 张表 239 个非空单元格与 Markdown 逐格一致，3 幅图位于第 18 至 20 页且各页恰 1 幅，19 页内容锚点命中，73 项关键内容在位，23 项 v4.1 专项表述在位，模板与内部标记与旧版表述 0 命中，PDF 文本中文 0 字符，DOCX 核心作者为空且无修订批注。
- 新规核对：按 2026-12-30 新版手册，阶段 3 目录 `论证链自检.md` 与 `AI使用记录.md` 已维护并同步门 A v4.1 状态，两件将在阶段 6 与投稿前检查记录一并归档。

## 逐页记录

| 页 | 内容 | 目检 |
|---:|---|---|
| 1 | 题名三行、Running head、Abstract 的 Background 与 Data and methods 与 Results 前半，行号 2 至 25，页脚 Page 1 of 20 | 通过，题名居中完整，Running head 居中，摘要四标签加粗，行号连续，上标引用无越界 |
| 2 | Abstract 的 Results 后半与 Interpretation、Keywords、What this paper adds 两段要点框，行号 26 至 48 | 通过，关键词一行排布正常，两段要点标题加粗，What does this study add 四条项目符号缩进一致 |
| 3 | Introduction 三段与三条研究空白起首，行号 49 至 72 | 通过，上标引用 1 至 13 正常，段落层次清晰 |
| 4 | STROBE 文献 14 末句、Data and methods 数据来源与 12 辖区与 X 抑制口径、KSM 段落起首，行号 73 至 96 | 通过，长辖区缩写 NT/NU 与报告名显示正常，无乱码 |
| 5 | KSM 尾句、趋势模型与比值定义为 non-epidemiological administrative ratio、敏感性场景、辖区差异与收敛方法起首，行号 97 至 121 | 通过，R² 与 CI 数字完整，负号与 en dash 显示正常，比值限定语完整不拆行溢出 |
| 6 | 收敛与结构方法、外部对照方法与生态学定位、FTE 口径边界，行号 122 至 146 | 通过，HHI 与 Spearman 等符号正常，targeted public-source search 措辞完整 |
| 7 | Results 起首、Table 1 与表注、全国趋势数字，行号 147 至 169 | 通过，Results 标题层级正确，正文数字与表格对应，Table 1 十一列 8 pt 完整同页 |
| 8 | Table 1 表注续、敏感性结果与 2025 暂定值、辖区差异起首，行号 170 至 196 | 通过，14 场景表述与 implied residual of +8 措辞在位，无断词异常 |
| 9 | 辖区段末句、Table 2 与表注、2024 双来源比对段，行号 197 至 217 | 通过，Table 2 十列 7 pt 共 12 个辖区完整同页，负号与 Not comparable 换行正常，无重叠裁切 |
| 10 | Table 3 与表注、收敛与集中度段、Table 4 结构概述段，行号 218 至 240 | 通过，Table 3 五列 8 pt 五行数值对齐，合计 75,515 与 1.283 完整，sigma 斜率 95% CI 完整，表注同页 |
| 11 | 年龄结构末句、事件与行业与职业结构段，行号 241 至 265 | 通过，Spearman 数值与 top-five overlap 数字完整，无断词异常 |
| 12 | Table 4 与表注、外部对照结果段，行号 266 至 284 | 通过，Table 4 七列 8 pt 四行维度完整同页，括号内 n 与 % 换行正常，multiples calculated from unrounded values 与隐含 FTE 区间完整，表注同页 |
| 13 | Discussion 首段、既有研究比较段、竞争解释起首，行号 285 至 309 | 通过，KSM rates declined in every jurisdiction with data in 2024 与 The two series record different aspects 措辞在位，引用上标正常 |
| 14 | 竞争解释续、局限段，行号 310 至 333 | 通过，局限集中一段，anomalous values would not appear in 2025 与 55 个 X 抑制细胞表述完整 |
| 15 | 含义段、Data Availability Statement、Ethics Statement、References 第 1 至 2 条，行号 334 至 357 | 通过，两个声明标题加粗，盲审仓库表述完整，无仓库链接泄漏 |
| 16 | References 第 3 至 10 条，行号 358 至 382 | 通过，文献悬挂缩进对齐，DOI 完整，长文献名换行正常 |
| 17 | References 第 11 至 17 条，行号 383 至 403 | 通过，Health Reports 本刊自引条目 12 与 13 与 17 完整，无截断 |
| 18 | Figure Legends 标题、Figure 1 英文嵌入图与图注，行号 404 至 412 | 通过，英文双面板图完整无裁切，对数轴与峰值标注清晰，图注紧随图下同页 |
| 19 | Figure 2 英文嵌入图与图注，行号 413 至 418 | 通过，英文双面板条形图完整，X 抑制端点标注清晰，图注同页，页末留白属次图另页的正常分页 |
| 20 | Figure 3 英文嵌入图与图注，行号 419 至 423，页脚 Page 20 of 20 | 通过，英文四面板结构图完整，类目标签与脚注清晰，图注同页 |

## 二、v4.1 修订对照与复检

本轮相对 v4 校样落实门 B v4 复评采信的安全压缩与 P2 小修，校样由 v4.1 源稿直接重建。正文由 3,325 词压至 3,232 词，四张表与三幅图未改，全文由 21 页缩至 20 页，行号由 2 至 426 变为 2 至 423。第 1 至 2 页摘要与要点框改写后仍完整同页，第 3 至 6 页被动语态与口径表述到位，第 7 至 12 页 4 张表与 v4 逐格一致且表题表注同页，Table 1 仍以 8 pt 排入，Table 2 至 Table 4 无跨页断表，第 13 至 15 页 Discussion 三处修订与局限段完整，第 15 至 17 页 17 条文献无截断，第 18 至 20 页 3 幅英文图与图注同页。全部 20 页逐页读完，无溢出裁切、无正文塞表、无表注图注分离、无乱码空白页、无星号与 sup 标签残留。结论 PASS。
