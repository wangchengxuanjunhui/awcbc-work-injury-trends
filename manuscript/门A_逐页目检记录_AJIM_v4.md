# 门 A 逐页目检记录 · AJIM 投稿排版校样 v4

- 日期：2026-12-27（Asia/Shanghai）
- 检查对象：`Manuscript_en_v4_AJIM_submission.pdf`（34 页，829,704 字节，SHA-256 189ebb98877fade2a7d1c4bb8663e78fd6b42e02287fd0343d8695a9d698fc31）
- 方法：`python ~/.dsh/skills/submission-gate/scripts/render_pages.py <pdf> --dpi 110 --out _src/round015_awcbc/alt_journal/gateA_pages_ajim_v4`，共 34 张 PNG，逐页 read_image 看完。
- 版式复核：verify_submission_ajim_v4.py 30 项断言 0 失败 PASS，结果 `_src/round015_awcbc/alt_journal/verify_submission_ajim_v4.json`。

## 逐页记录

| 页 | 内容 | 目检 |
|---:|---|---|
| 1 | 题名、Running title、Abstract Background、Methods、Results 前半，左边界行号 2 至 25，页脚 Page 1 of 34 | 通过，题名三行完整，Running title 居中，摘要标签加粗，行号连续，无越界重叠 |
| 2 | Abstract Conclusions、Keywords 6 个、Introduction 起首 | 通过，关键词一行两行排布正常，Introduction 标题加粗 |
| 3 | Introduction 第一、第二段与文献综述 | 通过，上标引用 [1] 至 [13] 正常，无裁切 |
| 4 | Introduction 第三段、三条研究空白与五个研究问题 | 通过，破折号与负号显示正常，行距一致 |
| 5 | Introduction 末段、Materials and Methods、Data sources and definitions 起首，斜体报告名 | 通过，斜体 National Work Injury, Disease and Fatality Statistics 2023–2025 正常，无乱码 |
| 6 | Data sources 续、X 抑制口径、2024 KSM 对照说明 | 通过，55 个 X 细胞与 44/44、33/33 等数字完整 |
| 7 | Measures and statistical analysis，bootstrap 与 Newey-West 口径 | 通过，R² 上标、百分号与置信区间数字完整 |
| 8 | Measures 续、敏感性场景、辖区差异与收敛方法 | 通过，无公式溢出，无断词异常 |
| 9 | Measures 续、2025 结构分析口径 | 通过，所有类别与算法说明完整 |
| 10 | Reporting guideline and positioning、Results、National long-term trends 起首 | 通过，该段不再误加粗，节标题层级清晰 |
| 11 | National long-term trends 续、Table 1 与表注、Sensitivity analyses 前 | 通过，表 1 三线表完整，数值 token 未被拆行，表题加粗，表注紧随表下同页 |
| 12 | Sensitivity analyses 与 anomalous years | 通过，14 个敏感性场景数字完整，无星号残留 |
| 13 | 敏感性结果末句、Table 2 与表注、Jurisdictional differences 起首 | 通过，表 2 共 14 行数据完整同页，列对齐 |
| 14 | Jurisdictional differences 续、Table 3 与表注、Cross-source comparison 起首 | 通过，表 3 十列共 12 行数据完整，Not comparable 与 Not estimable 单词未拆开，表注同页 |
| 15 | Cross-source comparison、Table 4 与表注、Convergence and concentration 起首 | 通过，表 4 含 YT 774 与 National 342,714 数值完整，Ratio 对齐 |
| 16 | Convergence 续文，页末留白 | 通过，正文无裁切，页末留白因表 5 整块移下页，属正常分页 |
| 17 | Table 5 与表注、Four-dimensional structural mismatch 起首 | 通过，表 5 表题、表头、11 行数据与表注全部同页未拆分，σ 与 β 符号显示正常 |
| 18 | Four-dimensional structural mismatch 年龄维度与事件维度 | 通过，数字与 Spearman 负相关值完整 |
| 19 | 行业维度、职业维度，四条重叠类别与占比说明 | 通过，长类目名换行正常，无重叠 |
| 20 | Table 6 与表注、Discussion、Principal findings 起首 | 通过，表 6 七列四行完整同页，表头单词未拆行，表注同页 |
| 21 | Principal findings 续、Comparison with previous studies 起首 | 通过，文献引用与数字正常 |
| 22 | Comparison 续、Tucker and Keefe 率与计数对照 | 通过，2.6、2.0、1.8、1.4 与 75,642 等数字完整 |
| 23 | 监管与制度解释、跨国比较起首 | 通过，引用 [13] 至 [18] 正常 |
| 24 | 跨国比较续、Competing explanations and testable implications 起首 | 通过，段落层次清晰 |
| 25 | Competing explanations 三项解释与 2.000 倍解释 | 通过，unverified explanations 表述完整 |
| 26 | Competing explanations 续、Limitations and boundaries 起首 | 通过，七项局限起首数字完整 |
| 27 | Limitations 续、Policy implications | 通过，无防御性写作残留，数字完整 |
| 28 | Policy implications 末句、Conclusions 四条、Data Availability Statement 起首 | 通过，结论编号 1) 至 4) 正常 |
| 29 | Data Availability Statement、Ethics Statement、References 第 1 至 4 条 | 通过，悬挂缩进正常，盲审无仓库链接与作者信息 |
| 30 | References 第 5 至 12 条 | 通过，DOI 与卷期页完整 |
| 31 | References 第 13 至 19 条 | 通过，中文文献 16 至 18 原文与译题显示正常，无缺字 |
| 32 | Figure Legends 标题、Figure 1 嵌入图与图注 | 通过，图 1 双面板对数轴、峰值标注与图注完整，无裁切 |
| 33 | Figure 2 嵌入图与图注 | 通过，双面板条形与 X 抑制标记完整，图注完整 |
| 34 | Figure 3 嵌入图与图注 | 通过，四面板类目、对数刻度与脚注完整，图注完整，页脚 Page 34 of 34 |

## 二、整改与复检

- 首版排版校样目检发现三处版式问题。其一是正文中 Table 1 and Figure 1 present 等以 Table 开头的正文段被误判为表题而整段加粗。其二是表 1、表 3、表 6 的窄列拆开数值或类别词，表 5 的表头落在第 16 页底部而数据在第 17 页。其三是初版表题识别规则把 Table 2 presents 等正文段误加粗。
- 已改构建脚本：仅把紧接表格之前的段落识别为表题，表格列宽按最长不可断词元计算最小值并按内容长度分配余量，表 3 用 7 磅，全表行与表题、表注绑定同页。重建并重渲 34 页后逐页复检，上述问题全部消除。
- 全部 34 页复检无正文塞表、无星号残留、无越界裁切、无表注图注分离、无跨页表断头、无乱码空白页。判 PASS。
