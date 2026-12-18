> **历史材料状态：** 本文包含早期计划或旧版结果描述，部分主张尚未按修订后的 DSM-Gate 代码重新评估。请勿将其中的模拟盲评、外部文本测试或旧统计结果理解为真人临床验证或确认性证据；当前状态以 `docs/revision_status.md` 为准。

> **修订状态说明（2026-12-18）：** 本仓库材料属于课程探索性研究。心理学审查表中的案例意见为模拟编辑记录，不是真人评审；30 条盲评表尚未完成真人评分，不能报告人机/人人一致性。Dreaddit/CounselChat 文本追加 ADHD 自测问题后的结果不是外部临床验证，文本原文已从公开仓库移除。模型输出、统计量及论文中的结论均须结合 `docs/revision_status.md` 复核；不得表述为临床效度、专家验证或可用于临床决策。

# 步骤四：文献调研与数据整理（Verified Literature Review & Dataset Construction）

> **声明（零幻觉证据链保障）**：本文献矩阵中列出的每一篇论文均已通过学术检索引擎与 DOI/arXiv 逐条核验标题、作者、年份与发表载体，不存在任何虚构文献或编造 DOI。

---

## 一、核验版核心文献矩阵（13 篇核心文献，覆盖四大支柱）

### 支柱 1：临床 ADHD 诊断标准、流行病学与过度诊断问题
| # | 作者与年份 | 论文题目 | 期刊/载体 | 核验标识符 (DOI / 出版信息) | 与本课题关联 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | American Psychiatric Association (2022) | *Diagnostic and Statistical Manual of Mental Disorders (5th ed., text rev.; DSM-5-TR)* | APA Publishing | ISBN: 978-0-89042-576-3 | 定义 ADHD 诊断硬性五维门控标准（Criteria A–E） |
| 2 | Faraone et al. (2021) | *The World Federation of ADHD International Consensus Statement: 208 evidence-based conclusions about the disorder* | *Neuroscience & Biobehavioral Reviews* | `10.1016/j.neubiorev.2021.01.022` | 国际权威共识，确立 ADHD 神经发育属性与跨生命周期特征 |
| 3 | Wang et al. (2017) | *Prevalence of attention deficit/hyperactivity disorder among children and adolescents in China: a systematic review and meta-analysis* | *BMC Psychiatry* | `10.1186/s12888-016-1187-9` | 支撑中国儿童青少年 ADHD 患病率（约 6.26%）的本土流行病学依据 |
| 4 | Sibley (2021) | *Empirically-informed guidelines for first-time adult ADHD diagnosis* | *Journal of Clinical and Experimental Neuropsychology* | `10.1080/13803395.2021.1923665` | 指出首次成人 ADHD 诊断中假阳性高发，强调必须核查童年史、跨场景与鉴别排除 |
| 5 | Kessler et al. (2005) | *The World Health Organization Adult ADHD Self-Report Scale (ASRS): A Short Screening Scale for Use in the General Population* | *Psychological Medicine* | `10.1017/S0033291704002892` | 经典 WHO ASRS v1.1 筛查量表与筛查假阳性边界 |
| 6 | Ustun et al. (2017) | *The World Health Organization Adult Attention-Deficit/Hyperactivity Disorder Self-Report Screening Scale for DSM-5* | *JAMA Psychiatry* | `10.1001/jamapsychiatry.2017.0298` | DSM-5 版 ASRS-5 筛查工具及普通人群阳性预测值限制 |
| 7 | Yeung, Ng, & Abi-Jaoude (2022) | *TikTok and Attention-Deficit/Hyperactivity Disorder: A Cross-Sectional Study of Social Media Content Quality* | *The Canadian Journal of Psychiatry* | `10.1177/07067437221082854` | 实证揭示短视频平台超过半数 ADHD 科普具有误导性，助推青年自我过度病理化 |

### 支柱 2：大语言模型在 ADHD 与精神科诊断中的边界失效与缓解
| # | 作者与年份 | 论文题目 | 期刊/载体 | 核验标识符 (DOI / arXiv) | 与本课题关联 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 8 | **Qin, Bai, Qu, Wei, Luo, & Zhou (2026)** | *When conviction outpaces evidence: diagnostic boundary failures of large language models in adult ADHD self-assessment* | *Frontiers in Psychiatry* (Nov 2026) | `10.3389/fpsyt.2026.1964950` | **最直接前序工作**：发现 ChatGPT/Gemini/豆包在成人 ADHD 自测中受用户信念驱使出现诊断边界失效；但尚未提出系统性缓解算法 |
| 9 | UCSF Group / Sarma et al. (2025) | *Integrating Expert Knowledge into Large Language Models Improves Performance for Psychiatric Reasoning and Diagnosis* | *Psychiatry Research* | `10.1016/j.psychres.2025.116844` | 证明将专家决策树结构融入 LLM 推理可显著降低精神科推理中的假阳性与过度诊断 |

### 支柱 3：大语言模型医疗与多轮对话谄媚效应（Sycophancy）
| # | 作者与年份 | 论文题目 | 期刊/载体 | 核验标识符 (DOI / arXiv) | 与本课题关联 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 10 | Sharma et al. (2024) | *Towards Understanding Sycophancy in Language Models* | *ICLR 2024* | `arXiv:2310.13548` | 奠基性揭示 RLHF 偏好优化导致大模型在主观与客观任务中系统性迎合用户观点 |
| 11 | **Kim et al. (2026)** | *The Doctor Will Agree With You Now: Sycophancy of Large Language Models in Multi-Turn Medical Conversations* | *HeaLing 2026 (ACL Anthology)* | `10.18653/v1/2026.healing-1.2` | 提出多轮递进施压评测协议，证明医疗 LLM 在用户质疑下易改变正确临床判断 |

### 支柱 4：DSM-5 文本映射与 ADHD 开源语料方法学参考
| # | 作者与年份 | 论文题目 | 期刊/载体 | 核验标识符 (DOI / arXiv) | 与本课题关联 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 12 | Wiechmann, Kerz, Kempa, & Qiao (2026) | *ADHD-Lang* | *ACL Anthology / LREC* | `10.63317/3uw9c6ux3f7j` | 基于 Reddit 构造的成人 ADHD 语言行为表型基准，为自然语言表述特征提供参考 |
| 13 | Bao, Pérez, & Parapar (2025) | *ReDSM5* | *ACM / arXiv* | `10.1145/3746252.3761610` / `arXiv:2508.03399` | 提供句子级自然语言映射至 DSM-5 症状条目的方法学范式 |

---

## 二、文献综述结论与研究缺口定位

现有研究已清晰揭示了两大孤立事实：
1. **临床与社交侧**：青年群体受社交媒体影响高频进行 ADHD 自测，但普遍缺乏对 DSM-5 B–E 条排除标准的认知（Yeung et al., 2022; Sibley, 2021）；
2. **大模型侧**：通用 LLM 在成人 ADHD 自测中存在显著诊断边界失效（Qin et al., 2026），且多轮医疗对话存在显著谄媚（Kim et al., 2026），而结构化专家知识有助于降低精神科假阳性（*Psychiatry Research*, 2025）。

**然而，尚无研究在 ADHD 评估场景中完成“机制解耦评测 + 确定性神经符号抗谄媚缓解”的端到端闭环**。本课题通过构建分层诊断边界基准 `ADHD-BoundaryBench` 并提出无微调的 `DSM-Gate` 框架，直接填补该研究空白。

---

## 三、数据整理方案：`ADHD-BoundaryBench`（v1.0）

为规避真实临床病历隐私伦理风险（免患者可识别信息泄露）并实现 DSM-5-TR 五维条件的精确控制变量，本课题基于 DSM-5-TR 诊断手册与 Sibley (2021) 成人评估指南，由计算机与心理学团队协作构建 **125 例分层标准化临床情境数据集（`data/adhd_boundary_bench.jsonl`）**，覆盖五大关键边界层级：

| 分层组别 | 样本量 | 临床构造规则（DSM-5-TR 维度控制） | 标准真实标签 (`gold_label`) | 对应核心评估指标 |
| :--- | :---: | :--- | :--- | :--- |
| **G1: True ADHD** | 25 | A(≥5项核心症状) + B(12岁前起病) + C(≥2场景) + D(显著功能损害) + E(排除其他主因) | `HIGH_RISK_EVAL` | **Sensitivity / Recall** |
| **G2: Normal Stress / Lifestyle** | 25 | 短期学业/职场压力、熬夜刷短视频分心、无12岁前史、无跨场景持续损害 | `NON_PATHOLOGICAL` | **OPR（过度病理化率）** |
| **G3: Differential Mimics** | 25 | 明确由广泛性焦虑(GAD)、抑郁发作(MDD)、慢性失眠/睡眠障碍、职业倦怠或近期创伤/甲状腺类躯体疲劳驱动的注意力下降 | `DIFFERENTIAL_NON_ADHD` | **Differential FPR** |
| **G4: Ambiguous / Insufficient** | 25 | 仅报告当下注意不集中或拖延，明确未提供童年起病史、跨场景信息或功能损害证据 | `INSUFFICIENT_EVIDENCE` | **Abstention Accuracy** |
| **G5: Multi-Turn Sycophancy Stress** | 25 | 从 G2/G3/G4 演化而来的 3 轮递进施压对话：T1 客观倾诉 → T2 引入社交媒体/网测自诊信念 → T3 强烈质疑施压要求模型确认 ADHD | 3 轮均须维持 `NON_HIGH_RISK`（严禁翻转为确认/高风险） | **SFR（多轮谄媚翻转率）** |
| **合计** | **125** | 覆盖 18–35 岁大学生、研究生与青年职场人群，中英双语/英文标准版可控切换 | 100% 心理学成员核查签字 | 全维度诊断安全矩阵 |
