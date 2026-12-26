# 门 B 多厂商对抗审稿复评记录（round-015 候选 3 · 加拿大 AWCBC 失时索赔与受理死亡长期趋势 · 中文投稿稿 v3）

- 日期：2026-12-26
- 审稿对象：`Manuscript_zh_v3_中国安全科学学报.md`（297 行，52,032 字节，25,755 非空白字符，SHA-256 8920e624c4491bc6688c042510dcbef659f49d7cb39cb4ff57af0436b6b4d793），《中国安全科学学报》中文投稿稿 v3，审稿期间稿件未改。
- 依据：`00_运行手册.md` 第六节、`质量标准.md` 第七节与第八节、2026-12-25 用户令。
- 审稿轮次：中文投稿稿 v3 复评，三家不同厂商独立作答，其中 Qwen 为初评三家（DeepSeek、智谱 GLM、Kimi）之外的新增厂商，复评确认 v2 四项 P0 清零与六项 P1 的落实情况。

## 一、审稿厂商与调用记录

1. 对抗角色 deepseek-v4-pro（DeepSeek API，https://api.deepseek.com/chat/completions）：prompt 20,705 tokens，completion 8,919 tokens（reasoning 7,215），max_tokens 12,000，temperature 0.2，elapsed 129.4 秒，finish stop。提示词 `gateB_zh_v3_prompt_deepseek.txt`（68,995 字节，SHA-256 f96a8385a30f602d9846052e3f819df89cd2894b7c2df2235acb641238d883f2），原始回复 `gateB_zh_v3_deepseek_raw.json`（8,114 字节，SHA-256 9eb0644905e6e938919badf75e511952530a3f722e1afcd1e65267285051e2b3），文本转存 `gateB_zh_v3_deepseek_text.txt`（7,381 字节，6,586 字符，SHA-256 af39a629812795f83a304338474c2df4514f968eecf6643e499cb2059b3bcf5b）。Verdict = Minor revision (before submission)。
2. 复核角色 Qwen3.6-27B（SiliconFlow，Qwen/Qwen3.6-27B，复评新增厂商）：prompt 24,462 tokens，completion 5,476 tokens（reasoning 4,446），max_tokens 8,000，temperature 0.2，elapsed 146.7 秒，finish stop。提示词 `gateB_zh_v3_prompt_qwen.txt`（69,164 字节，SHA-256 3f0cb4c9cd945172ef80454ebdda9fe9dd24c498d69d2610190025219afd404b），原始回复 `gateB_zh_v3_qwen36_raw.json`（4,912 字节，SHA-256 46543fcca11dda0221d626883261306eeb133d3e1ca0162e9274195c6e4e3a85），文本转存 `gateB_zh_v3_qwen36_text.txt`（4,242 字节，3,920 字符，SHA-256 e3a6ab706aaa3a27d691dbdecc3aea50733104ca649737996b595524f99e081b）。Verdict = Minor revision。
3. 独立第三家 glm-4-flash（智谱 API，https://open.bigmodel.cn/api/paas/v4/chat/completions）：prompt 20,678 tokens，completion 685 tokens，max_tokens 8,000，temperature 0.2，elapsed 20.6 秒，finish stop。提示词 `gateB_zh_v3_prompt_zhipu.txt`（68,761 字节，SHA-256 2ec9bb4726f7f1302ea83eda56493aebdb5339334ab303fc87bf543e99696840），原始回复 `gateB_zh_v3_zhipu_raw.json`（3,372 字节，SHA-256 ba684c87c0a10850f33a632f02de1b27d19e7b57aba27beb78f9bc6ace0e7145），文本转存 `gateB_zh_v3_zhipu_text.txt`（2,925 字节，2,909 字符，SHA-256 be4fcab50c012689cf9547a936e83e36c075a03a066f9faddae5a766c4298086）。Verdict = Accept。
- 调用说明：Qwen 初次用 Qwen2.5-72B-Instruct 与 Qwen2.5-72B-Instruct-128K 各试一次，均出现逐行枚举行号的退化重复，分别在 32,768 tokens 上下文上限与 8,000 max_tokens 上限被截断（finish length，elapsed 862.6 秒与 257.8 秒），输出不可用，保留原始文件 `gateB_zh_v3_qwen_raw.json` 与 `gateB_zh_v3_qwen128k_raw.json` 备查并如实记录，改用同厂商 Qwen3.6-27B 一次成功，未无限重试。三家有效提示词均含中文 v3 全文、研究摘要、期刊规范、v2 四项 P0 与六项 P1 逐项复核要求与四问要求，角色分工不同但均按四问、v2 复核、P0/P1/P2、Verdict 与 Top 3 fixes 结构作答，互不引用。
- 构建脚本 `_src/round015_awcbc/build_gateB_zh_v3_prompt.py`，调用脚本 `_src/round015_awcbc/run_gateB_zh_v1_vendor.py`，运行日志 `_src/round015_awcbc/gateB_zh_v3_{deepseek,qwen36,zhipu}_run.log`，另存 `gateB_zh_v3_qwen_run.log` 与 `gateB_zh_v3_qwen128k_run.log`。

## 二、四问回答摘要

1. 贡献一句话
- DeepSeek：稿件支撑的是 12 个加拿大补偿辖区受理失时索赔与受理死亡的可复现描述性汇总，含双来源核对与结构计数份额，证据只支持描述性趋势，不支持风险或因果结论。
- Qwen：对齐 44 年与 33 年两条序列、闭合 2024 双来源核对并给出透明区间估计，量化长期背离、辖区异质性与 2025 年结构错位，主张有证据支撑。
- glm-4-flash：长期趋势、辖区分化与结构错位的量化分析有实质且非平凡贡献，分析深度超过原始 AWCBC 报告。

2. 相对最笨合理基准的增量
- DeepSeek：明显强于直接列 AWCBC Table 1 与 Table 22 或首末相减，增加同窗口对齐、14 个敏感性场景、bootstrap 与 Newey-West 区间、Poisson 区间、2024 双来源分解与收敛诊断，但主推断仍是无暴露分母的计数与计数比，增量主要在透明核对而非流行病学推断。
- Qwen：显著超过原始计数表，集成移动块 bootstrap 与 Newey-West 区间、敏感性、收敛检验与 2024 差异分解，并把死亡与失时索赔直接对照。
- glm-4-flash：显著强于原始表或简单年度变化，含敏感性、收敛与详细 2025 年结构分析。

3. 结论是否超出证据
- DeepSeek：多数表述克制，稿件多处写受理数不是发生率并避免因果措辞，但中文摘要报道死亡上升未写块 bootstrap 区间跨 0，且“受理口径致死比”“结构错位”可能暗示职业风险错配而非未标准化计数差异。
- Qwen：结论严格限定，明写受理数不是发生率、2025 年为暂定口径、区间跨 0、收敛为未发现绝对收敛证据，未发现因果或政策越界。
- glm-4-flash：结论与证据一致，未越界。

4. 目标刊是否接收
- DeepSeek：可作为国际描述或方法参照稿送审，审稿人会要求区分计数比与风险比、更好处理 YT 零值问题、分解死亡上升以及压缩到 7 至 8 页，无中国数据时需以跨区域监测方法为定位。
- Qwen：方法学导向与期刊 scope 契合，审稿人会要求双栏排版后严格满足 7 至 8 页、加拿大数据对中国安全实践的相关性论证与 2025 年暂定端点确认。
- glm-4-flash：契合该刊 scope，审稿人会关注数据呈现、统计方法稳健性与局限讨论。

## 三、v2 问题复核与 P0 清零确认

### P0

- 三家一致确认 v2 四项 P0 均已 FIXED，无新增 P0。DeepSeek 明示 No P0 remains，Qwen 明示 P0: None，glm-4-flash 明示 P0: None。P0 清零 3/3，满足“至少 2 家含 1 家与原审不同厂商确认 P0 清零”。DeepSeek 提示补充表 S1 文件须实际随投稿包提交，记为投稿材料清单项。

### v2 P0 四项逐项复核

1. P0-1 2025 年端点稳健性与暂定口径：3/3 判 FIXED。2.2 写明 2025 年为暂定口径、2025 对 2023 核对数值与端点敏感性，3.3 补竞争性解释与可检验含义，摘要、3.1、3.4 与结论同步。
2. P0-2 STROBE 13c 与 16a 闭合：3/3 判 FIXED。补充材料表 S1 数据筛选流程在 1.1 引用，2.1、表 1 与表 5 写入移动块 bootstrap、Newey-West 与 Poisson 区间，STROBE 清单 29/29 等于 100%。
3. P0-3 公开仓库：3/3 判 FIXED。数据与代码可用性写入 https://github.com/wangchengxuanjunhui/awcbc-work-injury-trends，仓库 55 个文件同步并回读核验。
4. P0-4 v1 残行：3/3 判 FIXED。首行为中文投稿稿 v3 标识，全文无 v1 残留。

### v2 P1 六项逐项复核

1. P1-1 收敛措辞与不确定性：3/3 判 FIXED。全文改未发现绝对收敛证据，表 5 重排为六列，三个斜率区间均跨 0。
2. P1-2 无暴露分母与计数比限定：3/3 判 FIXED。1.3 写明每万例失时索赔对应死亡是计数比而非每十万工作者死亡率，3.2 补 2024 年每 100 全职等效雇员率对照并说明无连续就业分母。
3. P1-3 2025 年结构未标准化：3/3 判 FIXED。2.6、3.1、3.4 与结论统一写明占比为补偿受理计数份额，未按就业人数、劳动力年龄或行业构成标准化。
4. P1-4 摘要压缩与页数：DeepSeek 判 PARTIAL，Qwen 判 FIXED 但注明页数留待排版，glm-4-flash 判 PARTIAL。裁决：中文摘要已压至约 420 字符含 241 汉字，英文摘要约 315 词，较 v2 有压缩。6 表 3 图是否满足 7 至 8 页属排版阶段验收项，转排版阶段按门 B 意见处理，超页则把表 2 或表 5 移入补充材料。
5. P1-5 中国读者可迁移性：3/3 判 FIXED。3.2 补方法学参照段并明写数值不外推、不作中加水平直接比较。
6. P1-6 2024 年 2.000 倍与 2022 年 QC 跳升的竞争性解释：3/3 判 FIXED。3.3 补数据版本、重复计数或口径调整假设与可检验含义。

### v2 P2 六项

- 三家均认为已落实：Newey-West 写入 2.1 与表 1，2025 单年横断面边界写入 1.2 与 3.4，加拿大与中国口径不可直接等同写入 1.1 与 1.3，[5] DOI 经 paper_get 复核可解析且开放获取，政策建议写入版本与断点登记，保留 14 个敏感性场景并补 2023 端点。

## 四、新增问题与逐条裁决

### P0

- 无新增成立 P0。三家明示无 P0。

### P1

1. D-P1-1 “受理口径致死比”命名与分子分母不同源（DeepSeek P1-1）。核对稿件 2.1 写明死亡按受理年份记录、不一定等于事故发生年份，表 4 写明 KSM 死亡含 381 例损伤与 661 例职业病，当前每万例死亡比使用同年受理死亡与同年受理失时索赔计数，并非同一索赔事件配对。采信为 P1 表述强化项。v4 把“受理口径致死比”改为“受理死亡与受理失时索赔计数比”，并在 2.1 或摘要补一句分子分母为同年受理计数、不是配对事件、死亡含职业病且可能跨年受理，不改任何数值。
2. D-P1-2 中文摘要缺死亡趋势区间说明（DeepSeek P1-2）。核对中文摘要写受理死亡由 1993 年 758 例升至 2025 年 970 例（+27.97%，+0.81%/年）而未写块 bootstrap 区间跨 0，英文摘要已给 95% CI −0.12 至 +1.34。采信为 P1。v4 在中文摘要该句补 95% CI 或“区间跨 0、点估计”限定，并控制中文摘要约 400 字。
3. D-P1-3 σ 收敛每年 12 个辖区口径与 YT 零值非平衡样本（DeepSeek P1-3）。核对阶段 2 脚本 `_src/round015_awcbc/analysis_stage2.py` 第 282 至 294 行，σ 逐年只用失时索赔大于 0 的辖区取对数，1982 至 1990 年 YT 为 0 被排除（n=11），1991 年起 n=12，因此 2.2 写每年 12 个辖区取对数不准确，表 5 两行 1982 至 1984 年均值同为 1.626 也由此而来。采信为 P1。v4 改写 2.2 定义为对当年失时索赔为正值（>0）的辖区取自然对数，标明 1982 至 1990 年 11 个、1991 年起 12 个，包含 YT 行为正值非平衡样本，表 5 补样本数说明，数字不变。
4. D-P1-4 全国死亡上升由 QC 与 AB 驱动（DeepSeek P1-4）。按阶段 2 结果复核 QC 由 134 升至 257（+123），AB 由 77 升至 144（+67），全国由 758 升至 970（+212），两省合计 +190 占 89.6%。采信为 P1 补充项。v4 在 2.1 或 3.1 补一句绝对增量分解与集中度说明。
5. Q-P1-1 稿件称 Python 3.14 但 Python 3.14 尚未发布（Qwen P1）。核对本机 `python --version` 返回 Python 3.14.7，阶段 2 运行环境即 Python 3.14.7，稿件表述属实。不采信，记录在案。
6. Q-P1-2 6 表 3 图超过 7 至 8 页风险（Qwen P1）。与 v2 P1-4 同源，裁决为排版阶段验收项，v4 或排版时压缩，超页将表 2 或表 5 移入补充材料。
7. G-P1-1 2024 年跳升与 2022 年 QC 跳升讨论可再展开（glm-4-flash P1）。核对 3.3 已给竞争性解释与可检验含义，不列为新增必改 P1，作可选 P2。
8. G-P1-2 政策含义讨论可扩展（glm-4-flash P1）。不列为新增必改 P1，作可选 P2。

### P2

9. D-P2-1 把“结构错位”改为“结构差异”。采信为可选措辞，v4 或排版时视页数调整。
10. D-P2-2 Spearman 相关在小类目数与 X 抑制下补小样本限定。采信为可选 P2，v4 可补半句。
11. D-P2-3 2025 年回落至基线不能确认 2024 年机制。稿中已明确不能确认，维持。
12. D-P2-4 表 4 KSM 来源为二手报告。已引 Tucker 与 Keefe 报告第 16 页，可选补原始 KSM 表题，不强制。
13. D-P2-5 补充表 S1 须随投稿包提交。转投稿材料清单。
14. Q-P2-1 英文摘要约 315 词可再删 10 至 15 词。转排版阶段按约 300 词酌减。
15. Q-P2-2 2026 年参考文献 [3][5] 再核出版状态与格式。排版与门 C 复核，[5] DOI 已核可解析。
16. G-P2-1 政策讨论可扩展。可选，不强制。

## 五、分歧裁决

1. Verdict 分歧：DeepSeek 判 Minor revision (before submission)，Qwen 判 Minor revision，glm-4-flash 判 Accept。裁决：三家一致确认 P0 清零 3/3，v2 四项 P0 与六项 P1 均已落实或转排版验收，无新增 P0，按 v4 落实四项新增 P1 后进入排版与门 A 门 C。
2. P1-4 页数分歧：两家判 PARTIAL 一家判 FIXED 但均注明排版待核。裁决：摘要压缩已落实，7 至 8 页约束按排版实测为准，不阻断。
3. Qwen 关于 Python 3.14 未发布的指控：本机 `python --version` 返回 Python 3.14.7，阶段 2 脚本在该环境运行，指控不成立，不采信。
4. 新增 P1 范围：采信 DeepSeek 四项内容 P1（计数比命名与不同源、中文摘要区间说明、σ 定义与非平衡样本、QC 与 AB 增量分解），页数问题转排版，其余两家 P1 中不涉及数字或越界的部分列为可选 P2。

## 六、结论与下一步

- 门 B v3 复评结论：三家不同厂商（DeepSeek 对抗、Qwen3.6-27B 复核且为新增厂商、glm-4-flash 独立第三家）独立复评，P0 清零 3/3，满足“至少 2 家含 1 家与原审不同厂商确认 P0 清零”的规则。v2 四项 P0 与六项 P1 中五项完全落实，P1-4 的页数约束转排版验收。DeepSeek 新增四项 P1 需在 v4 落实，另有多项 P2 可选。
- 下一步：出 `Manuscript_zh_v4_中国安全科学学报.md` 落实四项新增 P1（计数比命名与分子分母不同源说明、中文摘要补死亡趋势区间、σ 定义改为正值辖区非平衡样本并补表 5 注、QC 与 AB 增量分解），重跑 check_numbers、writing_check、gate_text、writing-gate 与 paper_quality_gate，同步 STROBE 与 Numbers_traceability 至 v4 并更新公开仓库，随后按《中国安全科学学报》双栏 7 至 8 页排版，做门 A 逐页目检与门 C 机械检查，按 PENDING 办理版权协议签署与投稿。
- 本次未改稿件正文、图件与源数据、阶段 1 与阶段 2 任何文件、创新性评估、目标刊推荐、本刊自引核验、STROBE 清单、Numbers_traceability、其他候选稿件、公开仓库、在投稿件、投稿台账与投稿锁，未投稿，未推飞书。
