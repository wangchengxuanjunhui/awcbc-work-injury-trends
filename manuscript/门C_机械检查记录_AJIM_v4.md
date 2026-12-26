# 门 C 机械检查记录 · AJIM 投稿排版校样 v4

- 日期：2026-12-27（Asia/Shanghai）
- 检查对象：`Manuscript_en_v4_AJIM_submission.docx`（1,508,399 字节，SHA-256 fee7f7b4b205fb355ff9d2f26e5a198a88062c5d263b6592b3d40afc0b56960b）与源稿 `Manuscript_en_v4_AJIM.md`（68,945 字节，SHA-256 a742030ca619412689ab6caf1cdbaea65a1df09889f9e17cfc444c8b0d3bfa23）
- 命令：`python ~/.dsh/skills/submission-gate/scripts/gate_text.py <文件>`
- 日志：`_src/round015_awcbc/alt_journal/gate_text_submission_ajim_v4_docx.txt` 与 `_src/round015_awcbc/alt_journal/gate_text_submission_ajim_v4_md.txt`

## 一、检查结果

- 投稿排版 DOCX：退出码 0，结论为可交付（WARN 需人工判），FAIL 0 / WARN 0，全文 62,477 字，口径清单为空。
- 源稿 md：退出码 0，结论为可交付（WARN 需人工判），FAIL 0 / WARN 0，全文 68,284 字。
- T1 整段正文入表、T2 有 bibitem 无 cite 与悬空引用、T3 摘要数字正文缺失、T5 图件缺失、T6 未完成标记均未命中。

## 二、口径清单核对

- 源稿 md 口径清单 2 条，均为表 5 的样本量说明（σ 死亡序列 n = 9–12，1993–1995 为 10/11/10，2023–2025 为 9/12/11），属正常样本量声明，与表 5 表注及正文 L198、L204、L363 至 L365 一致，无冲突，无需修改。
- 投稿排版 DOCX 口径清单为空。

## 三、附随核验

- verify_submission_ajim_v4.py 30 项断言 0 失败，6 张表逐格与源稿一致，全部段落与数字 token 可回查，行号连续，盲审核查无作者身份。
- 门 A 34 页逐页目检 PASS，记录见 `门A_逐页目检记录_AJIM_v4.md`。
- 未改源稿文字与数字，未投稿，未推飞书。
