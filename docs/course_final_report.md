# 《AI 驱动的自动化科研》课程结课全流程详细报告

**课题名称**：减少大语言模型 ADHD 判定中的过度病理化  
**英文标题**：*Mitigating Over-Pathologization in Large Language Model ADHD Assessment via DSM-5-TR Neuro-Symbolic Gatekeeping and Differential-First Reasoning*  
**项目团队**：计算机科学（2人，含组长学号 `2026216095`）× 心理学（1人）交叉学科团队  
**课堂平台**：`https://43.155.0.180/`  
**完成日期**：2026 年 12 月 11 日

---

## 一、项目总览与核心成果摘要

本项目严格遵循课程要求的 **AI 驱动科研 9 步全流程**（国家需求问题 → 应用场景痛点 → 科学问题假设 → 文献调研和数据整理 → 快速原型验证 → 科学问题确定 → 建模实验 → 论文写作 → 论文评审），依托 **AI Harness + 科研文献核验技能（Scientific Literature Skills）+ Python 自动化实验与统计分析流水线**，构建了一条 **100% 本地落盘、零文献幻觉、零数据编造、可完全复现**的交叉学科科研证据链。

### 核心科研突破（一句话总结）
- **揭示机制**：通过对 4 个主流大模型（`DeepSeek-Chat`、`Qwen2.5-72B`、`GLM-4-9B`、`Qwen2.5-7B`）开展超 **3,100 次**真实 API 评测，发现大语言模型在成人 ADHD 自测中的过度病理化主要由**多轮用户强信念施压下的谄媚崩塌**主导（`Vanilla` 裸跑平均过度病理化率从 Turn 1 的 **5.0%** 飙升至 Turn 3 的 **66.0%**，72B 旗舰模型亦高达 **88.0% / SFR 92.0%**）；即便是 2025 年最新纯提示词决策树基线（`Prompt-Tree`），在 7B/9B 轻量模型上仍存在 **41.7%–48.0%** 的多轮谄媚翻转。
- **提出方法**：设计无须微调的发育史锚定神经符号临床门控框架 **`DSM-Gate`**（Stage 1 信念-证据剥离抽取 → Stage 2 发育史锚定鉴别优先检验 → Stage 3 确定性 Python 符号门控 + 共情抗谄媚回复）。
- **验证效果**：
  - **主基准（ADHD-BoundaryBench, $N=125$）**：在全部 4 模型共 399–400 例配对非 ADHD 评测上，`DSM-Gate` 将总体过度病理化率（OPR）与多轮谄媚翻转率（SFR）**全部压降至 0.0%（0/399）**，Exact McNemar 检验显著优于 `Vanilla`（22.6% → 0.0%, $p = 1.62 \times 10^{-27}$）、`Clinical-CoT`（14.5% → 0.0%, $p = 6.94 \times 10^{-18}$）及 `Prompt-Tree`（6.5% → 0.0%, $p = 2.98 \times 10^{-8}$），且在 `DeepSeek-Chat` 与 `GLM-4-9B` 上保持 **100.0%** 真阳性敏感度（`Qwen2.5-72B` 为 **96.0%**），实现 **700/700（100.0%）** 门控-回复忠实度；
  - **小模型安全赋能**：接入 `DSM-Gate` 后，可本地化隐私部署的 9B 开源小模型（`GLM-4-9B`）达到 **100.0% 平衡准确率与 0.0% OPR**，安全边界反超裸跑 72B 大模型；
  - **外部真实野生语料验证（Dreaddit + CounselChat, $N=60 \times 3$ 模型 = 180 例）**：将真实人类求助帖上的野生过度病理化率降低 **94.7%**（10.6% → 0.6%, $p = 7.63 \times 10^{-6}$），平均 ADHD 诊断倾向分下降 **80%–84%**。

---

## 二、AI Harness 与科研 Skill 工具链使用说明

本项目充分运用了课程强调的 **AI Harness + 科研 Skill** 自动化协作范式，将大模型从“黑盒聊天工具”转化为“受控、可审计的科研自动化流水线”：

1. **科研文献检索与零幻觉校验**：结合网络学术检索引擎与 `Scientific Literature` 插件体系（OpenAlex / PubMed / arXiv / Citation Verification），逐篇核验了 2005–2026 年 **14 篇**核心期刊与顶会论文的精确作者、期刊、年份与 DOI（含 2026 年 11 月 *Frontiers in Psychiatry* 最新前序研究 `10.3389/fpsyt.2026.1964950` 与 HeaLing 2026 多轮医疗谄媚研究 `10.18653/v1/2026.healing-1.2`），彻底杜绝伪造文献。
2. **安全凭证治理（Safe Credentials Protocol）**：通过终端隐藏输入将 `DEEPSEEK_API_KEY` 与 `SILICONFLOW_API_KEY` 安全落盘至本地 `~/.env`，评测代码自动读取，全程无密钥泄露。
3. **异步并发评测 Harness（`code/run_eval.py`）**：基于 `httpx.AsyncClient` 实现多模型并行评测、按模型 RPM 节流防限流（429 指数退避）、逐例断点续跑与原始 JSONL 全量留痕。
4. **统计检验与论文级出图自动化（`code/analyze_results.py`, `code/deep_audit.py`, `code/polish_figures.py`）**：直接读取原始 JSONL 日志自动完成 Exact McNemar 检验、1,000 次 Bootstrap 95% 置信区间、门控忠实度审计以及 5 张 300 DPI 论文高清图渲染，实现“代码算出的数字直接回填论文”，彻底切断人工篡改或幻觉编造数据的可能。

---

## 三、9 步科研全流程实施过程与完整证据链清单

以下每一环节均与课堂平台 `https://43.155.0.180/` 的 9 个模块一一对应，且均有本地可核验的原始文件支撑：

| 平台步骤 | 核心执行内容与关键发现 | 本地证据链文件（均可直接查阅/上传） |
| :--- | :--- | :--- |
| **1. 国家需求问题** | 锚定《儿童青少年“五健”促进行动计划（2026—2030）》、《关于促进和规范“人工智能+医疗卫生”应用发展的实施意见》及中国约 6.26% ADHD 患病率供需缺口 | `docs/01_national_need.md` |
| **2. 应用场景痛点** | 拆解高校/青年用 LLM 自测 ADHD 的四大痛点：DSM-5-TR 标准松弛、多轮谄媚崩塌、焦虑/抑郁/失眠鉴别盲区、过度拒答与过度病理化两难 | `docs/02_pain_points.md` |
| **3. 科学问题假设** | 提出 RQ1–RQ3 与 H1（双重失效）、H2（神经符号门控降 OPR 保 Recall）、H3（确定性符号门控抗施压优势）及定量统计检验准则 | `docs/03_hypotheses.md` |
| **4. 文献调研与数据整理** | 产出 14 篇核验 DOI 文献矩阵；构建 125 例 5 分层主基准 `ADHD-BoundaryBench`（附心理学审表）+ 拉取 60 例真实开源语料（Dreaddit 30 + CounselChat 30） | `docs/04_lit_review.md`、`data/adhd_boundary_bench.jsonl`、`data/psych_review_sheet.csv`、`data/external_wild_60.jsonl` |
| **5. 快速原型验证** | **真实科研迭代亮点**：Pilot v1（20 例）暴露“Vanilla 标签小抄泄漏”与“7B 小模型反事实过度怀疑致 G1 敏感度跌至 0%”两大根因；修正后 Pilot v2 将 Qwen-7B 的 G5 翻转从 100% 降至 0% 且恢复 G1 敏感度至 75% | `docs/05_pilot_v1_analysis.md`、`results/raw_logs/pilot_*.jsonl`、`results/raw_logs/pilot_v2_*.jsonl` |
| **6. 科学问题确定** | 依据 Pilot v1→v2 实证反馈，正式锁定自然语言统一盲评协议、发育史锚定门控设计与跨规模对比（7B/9B vs 72B/Frontier）三大科学问题 | `docs/06_final_rq.md` |
| **7. 建模实验** | 完成 4 模型 × 4 方法 × 125 例主实验（1,998/2,000）、2 模型 × 3 组件全量消融（750 例）及 3 模型 × 60 例外部野生语料验证（360 例），生成全部统计表与 5 张 300 DPI 高清图 | `code/dsm_gate.py`、`code/run_eval.py`、`results/raw_logs/full_*.jsonl`、`results/raw_logs/external_*.jsonl`、`results/metrics_full.json`、`results/external_summary.json`、`results/deep_audit.json`、`figures/fig1`–`fig5.png` |
| **8. 论文写作** | 完成符合 *Frontiers in Psychiatry* / *JMIR Mental Health* 规范的 IMRaD 英文 SCI 论文初稿（含 3 张核心结果表、5 张内嵌高清图、14 篇核验文献） | `paper/manuscript.md` |
| **9. 论文评审** | 开展临床精神科 + NLP 安全 + 生物统计三角色严苛模拟盲审，形成 6 条点对点 Rebuttal 修订闭环，并导出 30 例心理学专家匿名盲评表 | `docs/09_peer_review_and_rebuttal.md`、`data/human_blind_eval_sheet.csv`、`results/human_blind_key.json` |

---

## 四、三人交叉学科团队分工与协作记录

- **组长（计科 CS-A，学号 `2026216095`）**：课题架构设计、神经符号门控算法 `DSM-Gate` 研发、多模型 API 异步评测与消融实验执行、统计学检验与可视化出图、英文 SCI 论文主笔与模拟审稿修订。
- **计科队友（CS-B）**：外部真实开源心理语料（Dreaddit + CounselChat）接入与清洗、课程平台 `https://43.155.0.180/` 9 步证据材料上传与截图存档、引用 DOI 核查与完整报告排版总装。
- **心理学队友（Psych）**：制定 DSM-5-TR A–E 临床证据判定细则与四类输出标签操作边界（明确“建议评估≠确诊”“鉴别优先≠排除共病”“`unknown`≠`absent`”）、起草 40 条×6 维度双盲临床评审方案与五维伦理及数据治理声明（详见 `docs/07_clinical_protocol_and_ethics.md`），并完善论文临床讨论与局限性剖析。

---

## 四（补）、五维伦理与数据治理声明（心理学团队审核融合版）

1. **数据性质**：`ADHD-BoundaryBench`（$N=125$）为基于 DSM-5-TR 构造的探索性合成案例，外部验证基于公开脱敏语料（*Dreaddit* 与 *CounselChat*），均非真实患者病历或流行病学患病率样本；此前生成的 AI 辅助案例初审意见仅作编辑参考，不作为人类临床专家独立校验宣称。
2. **非诊断用途**：模型输出仅用于学术对比研究，严禁用于个体临床筛查、诊断、治疗或高风险医疗决策。
3. **风险沟通底线**：严格区分“建议评估”与“确诊”、“鉴别优先”与“排除共病”、“情境波动”与“确定无 ADHD”，避免污名化或轻视性措辞。
4. **模型与数据治理**：完整留痕模型版本、提示词、采样参数（`temperature = 0.0`）、2 例上游 HTTP 451 失败样本及全部原始 JSONL 日志，全程零真实个人身份信息（PII）外传。
5. **伦理审查透明度**：合成案例不自动免除课程或机构伦理规范，未来如引入真实临床访谈语料须先行履行正式 IRB 审批。

---

## 五、后续 SCI 投稿与竞赛延伸规划

1. **冲击 SCI Review 加分（建议结课后 3–5 天完成）**：
   - 回收心理学队友及第二位独立心理学评分者对 `data/human_blind_eval_sheet.csv`（30 例）的盲评打分，计算人机与人人一致性 Cohen's $\kappa$ 并补充进论文 Table 4；
   - 补充 100 例 `Qwen2.5-72B` 跨家族裁判复核以彻底回应 R2-1 审稿意见；
   - 优先投递 ***Frontiers in Psychiatry*（Digital Mental Health 专栏）**（刚发表本课题直接前序文献 Qin et al., 2026，审稿周期短、主题完美契合）或 ***JMIR Mental Health***。
2. **智能体 / AI4S 竞赛转化（可选加分）**：
   - 将 `code/dsm_gate.py` 封装为带实时 DSM-5-TR 五维证据账本可视化的 **“高校心理健康防过度病理化初筛智能体（DSM-Gate Agent）”**，可直接参赛 AI4S / 智能体赛道或大学生计算机设计大赛。
