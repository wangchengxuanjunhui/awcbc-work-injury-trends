# Figure_en_v1_AJIM 英文黑白图绘制与核验记录

- 时间：2026-12-27（Asia/Shanghai）
- 对象：round-015 候选 3（AWCBC 12 辖区受理失时索赔与受理死亡，American Journal of Industrial Medicine 改投）
- 动作：按源 CSV 重绘 AJIM 英文黑白图 1 至 3，落盘 figures_en_AJIM，完成数值断言、600 dpi 与灰度核验、110 dpi 逐张目检。

## 一、输入与输出

- 脚本：`_src/round015_awcbc/alt_journal/make_figures_en_v1_ajim.py`。
- 只读输入：`阶段3-AWCBC索赔死亡趋势/figures/Figure1_source.csv`（SHA-256 3c17008e88483a0ab92d0ee8d2ceb2e787260e787b48de2ddf7f6d87ba6674cf）、`Figure2_source.csv`（SHA-256 7773f9f5f17bb33234ed180ed16eab46c1e73933649108d3b564ab6e1cbf9151）、`Figure3_source.csv`（SHA-256 643453ae06d1651d4258ba1a27fc389460a456641f954aab0a761d20ac3350aa）。
- 只读参照：`阶段2-AWCBC索赔死亡趋势/results_stage2.json`（SHA-256 3de6ee35398240539421c26935c748a828fe8fd618f7484fce14ae60b96ebabc）用于对数斜率与结构相关系数断言，`Manuscript_en_v2_AJIM.md`（SHA-256 cd481fc8a02ae4f4f0fc91adfc5ea9d4b8f8bac80dc7d154ec81fedd97689f89）用于逐字提取三条图注。
- 输出目录：`阶段3-AWCBC索赔死亡趋势/figures_en_AJIM/`，含 Figure1 至 Figure3 的 PNG 与 TIFF 共 6 个图件、`figure_captions_en_AJIM.md`（1,227 字节，SHA-256 5e9391b265e972d7af62643ec8b1909b5ba1f9b5c04dcfba4c0bbd5710b34481）、`figure_sources_en_v1_AJIM.json` 与 `verify_figures_en_v1_AJIM.json`。

## 二、版式与黑白设计

- 全部文字为英文，整套图只用黑、深灰、中灰、浅灰，三张图的三通道最大像素差均为 0，可黑白印刷，不产生彩图费。
- Figure 1：面板 a 为双对数纵轴，黑色实线实心圆为受理失时索赔（左轴），深灰虚线空心方块为受理死亡（右轴），细点线为对数线性趋势，标注 1989 峰值 620,979 与 2005 峰值 1,098，图内给出年变化 −2.05%（R² = 0.760）与 +0.81%（R² = 0.457）。面板 b 为 1993 至 2025 年致死比曲线，空心圆标 1993 年 17.842、2010 年峰值 40.569、2025 年 35.521。
- Figure 2：面板 a 为 11 个有定义辖区 1982 至 2025 年失时索赔百分比变化，YT 标 Not defined (0 in 1982)。面板 b 为受理死亡百分比变化，实心黑条表示增加，白底黑边表示下降，PE 与 YT 标 X (suppressed endpoint)。两面板纵轴为辖区代码，图底注给出 12 个辖区英文全称。
- Figure 3：四面板依次为年龄、事件、行业、职业，横轴对数刻度，空心圆为受理失时索赔份额，实心方块为受理死亡份额，灰线连接同一类目，× 标死亡数被抑制或未列类目，灰字标未知或未编码类目。各面板标题给出 Spearman 相关系数（age −0.218、event 0.583、industry 0.528、occupation 0.273）与前五重合数（1、4、3、3）。
- 图注直接取自 `Manuscript_en_v2_AJIM.md` 三条图注并断言逐字一致，另存 `figure_captions_en_AJIM.md`。

## 三、核验

- 脚本断言全部通过：12 辖区变化值逐项核对，2025 年结构四个维度各类目失时索赔份额合计均为 100%，关键数值与阶段 2 results_stage2.json 一致（对数斜率 −0.02068 与 0.00805，误差小于 5e-5）。
- Figure1_AJIM：PNG 3,634×3,319 px，573,787 字节，SHA-256 bc73b2b850659971ffcf13679824046743f80f71abbfb6705fe17cc8d1b18000，TIFF 3,634×3,319 px，671,884 字节，SHA-256 cbeb9cbff71a6800c49519c1c11af2464d5d4d316e8b801e74c3524f5da23582。
- Figure2_AJIM：PNG 4,293×2,449 px，321,716 字节，SHA-256 db804a0e04f1fa1dee210e0990df856f49821ac3f5b0df56a40196cb5664af98，TIFF 4,293×2,449 px，587,190 字节，SHA-256 8d4136c101b59bc8df97ca53a0c7ad4dc5d8aa679c0e56b2ef994af0099b52bb。
- Figure3_AJIM：PNG 4,786×5,137 px，805,125 字节，SHA-256 4dda803c9b8fb6d9b2d5a4616bfea94ebd7695a33b0f29fbf6f5db8e2cc4a5ce，TIFF 4,786×5,137 px，1,407,802 字节，SHA-256 05e9201df8f10fae15fd7a47d390c1cf7ba5f989d93de159cba606c8dcac596d。
- 三张 TIFF 均为 600 dpi、LZW 压缩、RGB 无 alpha 通道。三张 PNG 与 TIFF 像素尺寸一致。
- 110 dpi 预览逐张 read_image 目检 3 张，Figure 1 图例、极值标注与面板 b 三处数值标注无重叠裁切，Figure 2 横条数值标签、X 抑制标记与底部辖区全称注无越界，Figure 3 四个面板的长类目名、× 标记、图例与底部注无重叠裁切。
- 预览图存 `_src/round015_awcbc/alt_journal/figures_en_preview/`。

## 四、边界与下一步

- 未改：Manuscript_en_v1_AJIM.md 与 Manuscript_en_v2_AJIM.md、STROBE_checklist_en_v1_AJIM.md 与 v2、Title_Page_AJIM_v1.md 及其 DOCX 与 PDF、Supplementary Table S1、中文 v5 稿件及其图件与源 CSV、阶段 1 与阶段 2 文件、创新性评估、目标刊推荐、本刊自引核验、公开仓库、投稿台账与投稿锁。未投稿，未推飞书。
- 下一步：生成 AJIM COI Disclosure Form，随后门 B 至少 3 家不同厂商独立对抗审稿并复评，再门 A 排版校样、门 C、公开仓库同步与匿名回读。
