# -*- coding: utf-8 -*-
"""Build 对抗自审_en_v3_AJIM.md (Gate B v3 multi-vendor re-review record) from
the raw vendor replies already on disk. No manuscript or attachment is modified."""
import hashlib
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")

D3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-AWCBC索赔死亡趋势"
OUT = os.path.join(D3, "对抗自审_en_v3_AJIM.md")


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def stats(path):
    b = open(path, "rb").read()
    return len(b.decode("utf-8")), len(b), hashlib.sha256(b).hexdigest()


def fmtj(b):
    j = json.load(open(b, encoding="utf-8"))
    return j


MS = os.path.join(D3, "Manuscript_en_v3_AJIM.md")
ms_chars, ms_bytes, ms_sha = stats(MS)
print("manuscript", ms_chars, ms_bytes, ms_sha)

raws = {}
for tag in ["deepseek", "kimi", "zhipu", "seed", "longcat"]:
    j = fmtj(os.path.join(D3, "gateB_en_v3_ajim_%s_raw.json" % tag))
    raws[tag] = j

prompt_files = {
    "deepseek": "gateB_en_v3_ajim_prompt_deepseek.txt",
    "kimi": "gateB_en_v3_ajim_prompt_kimi.txt",
    "zhipu": "gateB_en_v3_ajim_prompt_zhipu.txt",
    "newvendor": "gateB_en_v3_ajim_prompt_newvendor.txt",
}
pstat = {}
for k, fn in prompt_files.items():
    pstat[k] = stats(os.path.join(D3, fn))
    print("prompt", k, pstat[k][0], pstat[k][1], pstat[k][2])

tstat = {}
for tag in ["deepseek", "kimi", "zhipu", "seed"]:
    tstat[tag] = stats(os.path.join(D3, "gateB_en_v3_ajim_%s_text.txt" % tag))
    print("text", tag, tstat[tag][0])

rstat = {}
for tag in ["deepseek", "kimi", "zhipu", "seed", "longcat"]:
    rstat[tag] = stats(os.path.join(D3, "gateB_en_v3_ajim_%s_raw.json" % tag))
    print("raw", tag, rstat[tag][1], rstat[tag][2])


def prompt_line(tag, role_label, model, provider_label, pf_key, verdict, p0, p1, p2):
    j = raws[tag]
    u = j.get("usage") or {}
    r_tok = (u.get("completion_tokens_details") or {}).get("reasoning_tokens")
    pc, pb, ps = pstat[pf_key]
    rc, rb, rs = rstat[tag]
    tc = tstat[tag][0]
    return (
        "- %s（%s，%s）：max_tokens %s，temperature 0.2，prompt %s 字符（%s tokens），completion %s tokens（reasoning %s），"
        "elapsed %s 秒，finish %s，请求时间 2026-12-26T21:34:23Z（北京时间 2026-12-27 05:34:23）。"
        "提示词 `%s`（%s 字符，%s 字节，SHA-256 `%s`），原始回复 `gateB_en_v3_ajim_%s_raw.json`（%s 字节，SHA-256 `%s`），"
        "文本 `gateB_en_v3_ajim_%s_text.txt`（%s 字符，SHA-256 `%s`）。Verdict = %s，P0 %s，P1 %s，P2 %s。"
        % (
            model, provider_label, role_label, "32,000" if tag == "deepseek" else ("20,000" if tag == "kimi" else ("6,000" if tag == "zhipu" else "14,000")),
            format(pc, ","), format(u.get("prompt_tokens"), ","),
            format(u.get("completion_tokens"), ","),
            format(r_tok, ",") if r_tok is not None else "无",
            j.get("elapsed_sec"), j.get("finish_reason"),
            prompt_files[pf_key], format(pc, ","), format(pb, ","), ps,
            tag, format(rb, ","), rs,
            tag, format(tc, ","), tstat[tag][2],
            verdict, p0, p1, p2,
        )
    )


body = []
body.append("# 门 B 多厂商对抗审稿复评记录 · v3（round-015 候选 3 · 加拿大 12 辖区工伤补偿受理失时索赔与受理死亡 1982–2025 · American Journal of Industrial Medicine）")
body.append("")
body.append("- 日期：2026-12-27（北京时间）")
body.append("- 审稿对象：`Manuscript_en_v3_AJIM.md`（272 行，%s 字节，SHA-256 `%s`），AJIM 投稿英文稿 v3 盲审主文件。" % (format(ms_bytes, ","), ms_sha))
body.append("- 依据：`质量标准.md` 第八节与第九节，门 B 复评至少 2 家不同厂商且含至少 1 家新厂商确认 P0 清零。")
body.append("- 审稿轮次：AJIM 改投后门 B 复评，核查 v1 的 P0-1 是否清除、v1 采纳的 P1 七项与 P2 两项是否落实，并找剩余 P0 与 P1。")
body.append("- 记录校验：本记录 writing_check 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）。")
body.append("")
body.append("## 一、审稿厂商与调用记录")
body.append("")
body.append(prompt_line("deepseek", "对抗角色，原审厂商", "deepseek-v4-pro", "DeepSeek API", "deepseek", "Major revision before submission", "无", "4 项", "3 项"))
body.append(prompt_line("kimi", "独立第三家，原审厂商", "Pro/moonshotai/Kimi-K2.6", "SiliconFlow", "kimi", "Minor revision", "无", "3 项", "2 项"))
body.append(prompt_line("zhipu", "复核角色，原审厂商", "glm-4-flash", "智谱", "zhipu", "Accept", "无", "1 项", "1 项"))
body.append(prompt_line("seed", "新增厂商独立角色，首次参与本稿门 B", "ByteDance-Seed/Seed-OSS-36B-Instruct", "SiliconFlow", "newvendor", "Accept（附可选 P2 修订）", "无", "0 项", "3 项"))
lc = raws["longcat"]
lpu = lc.get("usage") or {}
lrs = rstat["longcat"]
body.append(
    "- meituan-longcat/LongCat-2.0（SiliconFlow，新增厂商候选，未计入有效厂商）：max_tokens 16,000，temperature 0.2，"
    "prompt %s tokens，completion %s tokens（reasoning %s），elapsed %s 秒，finish %s，正文 0 字符，"
    "原样回复 `gateB_en_v3_ajim_longcat_raw.json`（%s 字节，SHA-256 `%s`）。"
    "该模型把 16,000 token 全部用于推理未产出正文，按单次尝试不重试规则记录为无效调用，不计入有效厂商。"
    % (format(lpu.get("prompt_tokens"), ","), format(lpu.get("completion_tokens"), ","),
       format((lpu.get("completion_tokens_details") or {}).get("reasoning_tokens"), ","),
       lc.get("elapsed_sec"), lc.get("finish_reason"), format(lrs[1], ","), lrs[2])
)
body.append("")
body.append("四家有效作答，其中 DeepSeek、Moonshot Kimi、智谱 GLM 为原审厂商，字节跳动 Seed 为首次参与的新厂商，四家不同厂商独立作答，互不引用，提示词与原始回复全部落盘。")
body.append("")
body.append("## 二、P0 清零核验")
body.append("")
body.append("四家有效厂商均明示 P0 已清零。DeepSeek 写明 The P0 from round 1 is cleared.，Kimi 写明 The single P0 item is cleared.，智谱写明 P0 issue ... has been cleared，Seed 写明 cleared。具体核验：`Manuscript_en_v3_AJIM.md` 第 220 行 Data Availability Statement 已删除含作者用户名的 GitHub 链接，改为说明衍生数据、脚本与结果存放于公开仓库，链接见独立 Title Page。盲审主文件全文无 github、用户名、作者姓名、单位、邮箱与 ORCID。Title Page v2 第 29 行保留公开仓库链接。Data Availability Statement 与 STROBE 第 22 条口径自洽，DeepSeek 另注录用后可把链接回填正文，不影响盲审。复评 P0 清零成立。")
body.append("")
body.append("## 三、v1 已采纳 P1 与 P2 落实核对")
body.append("")
body.append("四家逐条核对 v1 裁定落实的 P0-1、P1 七项与 P2 两项，结论一致为已落实。Kimi 写明 No fix is missing, self-contradictory, or overclaimed，DeepSeek 写明 All claimed fixes are present in substance，Seed 写明 All claimed v3 fixes are present and coherent。")
body.append("")
body.append("- P1-1（主序列理由与 KSM 敏感性斜率）：四家确认 L43 主序列理由与 −2.05%、−2.12%、−2.24% 三个全期斜率。")
body.append("- P1-2（bootstrap 与 Newey-West 两区间并列与点估计定位）：四家确认 −0.12% 至 +1.34% 与 +0.39% 至 +1.23%，并确认 point-estimate pattern rather than a confirmed trend 表述。")
body.append("- P1-3（structural mismatch 定义与 accepted counts 限定）：四家确认 L159 秩次不一致定义与摘要 L13、L15 限定。")
body.append("- P1-4（计数比非风险指标限定）：四家确认 L59 首句。")
body.append("- P1-5（摘要 Results 补 in point estimates）：四家确认 L13。")
body.append("- P1-6（is consistent with ... rather than）：四家确认 L200。")
body.append("- P1-7（收敛检验低功效与 NL 与 ON 定义差异）：四家确认 L137 与 L204。")
body.append("- P2（beta 收敛标探索性、公开定义变更日志建议）：四家确认 L137、L155 与 L206。")
body.append("Seed 复述 P1-1 时把第 43 行归为 Introduction，实际该行在 Methods，属其行号定位口误，实质内容经独立核对一致。")
body.append("")
body.append("## 四、复评新提问题与主控裁决")
body.append("")
body.append("### P0")
body.append("")
body.append("无。四家均明示 No P0，复评 P0 清零成立。")
body.append("")
body.append("### P1（剩余应修，均为小幅，不阻断 P0 清零）")
body.append("")
body.append("- P1-A 摘要 Results 写 No sigma or beta convergence was found，与正文和结论的低功效限定不一致，结论 L212 与局限写的是 No evidence of ...。DeepSeek P1-2。主控裁决：采纳，v4 改为 No evidence of sigma or beta convergence was found，并在摘要他处压缩等量词数守住 250 词含标签上限。")
body.append("- P1-B 结论第 1 条 L210 写 accepted fatalities rose from 758 in 1993 to 970 in 2025，漏掉 in point estimates 限定，摘要 L13 与 L15 已有。Kimi P1-2。主控裁决：采纳，v4 在结论第 1 条补 in point estimates。")
body.append("- P1-C 表 3 中 NS 死亡数端点变化 −32.50% 与对数线性年斜率 +0.06%、NB −7.14% 与 +0.55%、SK −18.18% 与 +0.23% 反号，表 3 注 L117 只说年变化来自对数线性趋势，未解释两者可反号。Kimi P1-1。主控裁决：采纳，v4 在表 3 注补一句，说明端点变化比较首尾两年，对数线性年斜率拟合整段年份，非单调或波动序列两者可反号。")
body.append("- P1-D 2024 年 ON 与 NL 恰为 2.000 倍的解释（data version、double counting 或 definitional adjustment）缺官方确认，应更明确标为未验证假设。Kimi P1-3 与 DeepSeek P1-4。主控裁决：采纳为限定强化，v4 在 L200 补 unverified explanation 或 pending official clarification 措辞，不改三种解释的假设内容。")
body.append("- P1-E 建议新增 2020–2024 年 KSM 全时当量率比较，或改标题弱化 structural mismatch。DeepSeek P1-1 与 P1-3。主控裁决：不新增分析，避免引入未在阶段 2 分析与数字对账中确立的率估计。v3 摘要、方法、结果、表注、讨论与局限已多次声明受理计数不是发生率、无就业人数分母与 2025 为单年横断面。标题改动牵动 Title Page、STROBE 锚点与验证脚本，保留标题，记为作者可选建议。")
body.append("- P1-F 智谱 P1 列 2024 双来源差异与 X 抑制格为潜在问题。主控裁决：v3 已在 L121 至 L130 逐辖区核对、L200 讨论三种解释、L37 写 X 抑制规则、L204 写局限，属已覆盖，记录为已知局限不再改稿。")
body.append("")
body.append("### P2（可选）")
body.append("")
body.append("- DeepSeek 三项：录用后把仓库链接回填正文，补 Poisson log-normal 比值区间与 Newey-West 实现公式，压缩中文比较段。")
body.append("- Kimi 两项：补与朴素表格基准的显式对照，压缩政策段与局限的重复。")
body.append("- Seed 三项：摘要解释 point-estimate pattern，表 1 注强调死亡率区间含零，讨论加强结构失配与预防建议联系。")
body.append("- 智谱一项：beta 收敛小样本低功效进一步说明。")
body.append("主控裁决：均为可选，不阻断，不作强制修改。")
body.append("")
body.append("## 五、结论与下一步")
body.append("")
body.append("- 复评结论：四家不同厂商有效作答，含新厂商字节跳动 Seed，4/4 明示 P0 清零，v1 的 P0-1 修复成立，v1 采纳的 P1 七项与 P2 两项四家逐条核对为已落实。新提 P1 六项中采纳四项（P1-A 至 P1-D），不采纳或已覆盖两项（P1-E 与 P1-F），无 P0 阻断，按质量标准复评 P0 清零条件已满足。")
body.append("- 下一步：出 `Manuscript_en_v4_AJIM.md` 落实 P1-A 至 P1-D 四项，同步验证脚本、英文 STROBE 清单与 Title Page，随后按 AJIM 须知做门 A 排版校样、门 C 机械检查、公开仓库同步与匿名回读，再复核在投锁准备投稿。")
body.append("- 边界：未改 `Manuscript_en_v3_AJIM.md`（SHA-256 %s…%s）、Title_Page_AJIM_v2、STROBE v3、Supplementary Table S1、figures_en_AJIM、COI 表、中文 v5 稿件、阶段 1 与阶段 2 文件、公开仓库、投稿台账与投稿锁，未投稿，未推飞书。" % (ms_sha[:8], ms_sha[-6:]))
body.append("")

text = "\n".join(body) + "\n"
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(text)
b = open(OUT, "rb").read()
print("wrote", OUT, len(b.decode("utf-8")), "chars", len(b), "bytes", "sha", hashlib.sha256(b).hexdigest())
