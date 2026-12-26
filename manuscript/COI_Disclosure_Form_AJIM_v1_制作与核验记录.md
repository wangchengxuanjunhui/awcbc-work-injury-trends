# AJIM 利益冲突披露表 v1 制作与核验记录

## 一、依据与来源

- 目标期刊：American Journal of Industrial Medicine（AJIM）。
- Author Guidelines 要求（2026-12-27 读取）：投稿时全体作者须提交标准 Conflict of Interest Disclosure Form，并披露可能影响稿件判断的财务或非财务关系，其中最重要的是研究资助来源。
- 标准表结构：Wiley Conflict of Interest Disclosure Form 六部分（2026-12-27 读取）：① 识别信息，② 受投稿件相关工作，③ 稿件以外的相关财务活动，④ 知识产权（专利与版权），⑤ 上文未涵盖的关系，⑥ 披露声明。
- 官方 AJIM 专属 PDF 为 XFA 动态表单：直接用脚本抓取返回 HTTP 403，经 Firecrawl 读取仅返回 Adobe Reader 提示页，未能取得空白模板字段。故按 Wiley 标准六部分结构拟制英文表格并逐项填写，内容口径与 Title Page 的利益冲突声明一致。
- 单作者：Chengxuan Wang（第一作者兼通讯作者），与 Title Page、Manuscript_en_v2_AJIM.md 署名口径一致。
- 署名使用 `大学电子档案\王呈瑄电子签名.png`，已记 `_ops/signatures.md`，签署日期 2026-12-27。

## 二、输出文件

- 目录：`阶段3-AWCBC索赔死亡趋势/投稿资料_AJIM/`
- `Conflict_of_Interest_Disclosure_Form_AJIM_Chengxuan_Wang.docx`（51,870 字节，SHA-256 e623e2e5106957e0e9173394b089cccfeb3548888c2d0db5c0ddbc4d1c49e849）
- `Conflict_of_Interest_Disclosure_Form_AJIM_Chengxuan_Wang.pdf`（2 页，190,884 字节，SHA-256 caeaf67d65287eed81f6227a3292ac0a650e01ca8846dbd86374e211cd249486）
- `Conflict_of_Interest_Disclosure_Form_AJIM_meta.json`（字节、哈希与页数记录）
- 构建脚本：`_src/round015_awcbc/alt_journal/build_ajim_coi_form.py`
- 核验脚本：`_src/round015_awcbc/alt_journal/verify_ajim_coi.py`

## 三、填写内容

- 第 1 部分：Given Name 为 Chengxuan，Surname 为 Wang，日期 27 December 2026，通讯作者勾选 Yes，Manuscript Title 与 Manuscript_en_v2_AJIM.md 第 3 行逐字一致，Manuscript ID 填 Not yet assigned (initial submission)。
- 第 2 部分（受投稿件相关工作）：未收到第三方资助或服务，是否相关利益冲突勾选 No，注明研究为公开聚合统计数据分析且无资助。
- 第 3 部分（稿件以外相关财务活动）：提交日前 36 个月无相关财务关系，勾选 No。
- 第 4 部分（知识产权）：无计划中、待审或已授权专利，勾选 No。
- 第 5 部分（其他关系）：无其他潜在利益冲突关系或活动，勾选 No。
- 第 6 部分（披露声明）：Chengxuan Wang has nothing to disclose.
- 签署栏：签名图片、姓名 Chengxuan Wang、日期 27 December 2026，并附确认声明与来源链接。

## 四、核验

- 文本抽取核对 12 项关键字段全部命中，缺 0 项：姓名、日期、通讯作者勾选、稿件题名、六个部分标题、披露声明句与 Manuscript ID 说明。
- 勾选框统计：[X] 共 5 处（通讯作者 Yes 一处，第 2 至第 5 部分 No 四处），[ ] 共 5 处，无错勾。
- DOCX 含 1 张签名图片，与 `大学电子档案\王呈瑄电子签名.png` 对应，未含多余图片。
- PDF 2 页按 110 dpi 渲染后逐页 read_image 目检：标题居中，表格边框完整，文字无重叠、无裁切、无乱码，签名与日期清晰可读。
- 本记录 writing_check 通过，gate_text FAIL 0 / WARN 0，writing-gate 判定结果见 `_src/round015_awcbc/alt_journal/` 对应日志。

## 五、边界与下一步

- 未改 Manuscript_en_v2_AJIM.md、Title_Page_AJIM_v1.md 与其 DOCX 和 PDF、STROBE 清单、Supplementary Table S1、figures_en_AJIM 图件与源 CSV、中文 v5 稿件、阶段 1 与阶段 2 文件、创新性评估、目标刊推荐、本刊自引核验、公开仓库、投稿台账与投稿锁。
- 未投稿，未向飞书推送。
- 下一步：进入门 B，请至少 3 家不同厂商模型独立对抗审稿并复评，随后门 A 排版校样、门 C、公开仓库同步与匿名回读。
