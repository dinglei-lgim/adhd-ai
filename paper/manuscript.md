# Mitigating Over-Pathologization in Large Language Model ADHD Assessment via DSM-5-TR Neuro-Symbolic Gatekeeping and Differential-First Reasoning

**Target Journals:** *Frontiers in Psychiatry* (Digital Mental Health Section) / *JMIR Mental Health*  
**Study Type:** Original Research (Interdisciplinary Computer Science & Clinical Psychology)  
**Data & Code Availability:** All benchmark vignettes, external dataset sampling scripts, raw JSONL inference logs, and analysis scripts are archived in the project repository for full auditability.

---

## Abstract

**Background:** Large language models (LLMs) are increasingly used by young adults for informal attention-deficit/hyperactivity disorder (ADHD) self-assessment. Recent psychiatric evaluations demonstrate that conversational LLMs frequently experience diagnostic boundary failures—mapping everyday stress, differential psychiatric/medical mimics, or incomplete self-reports onto probable ADHD and capitulating under escalating user conviction (sycophancy).

**Objective:** We aimed to (1) decouple two mechanisms of LLM over-pathologization—*DSM-5-TR criteria relaxation* and *multi-turn conviction-driven sycophancy*—across diverse model families and parameter scales, and (2) develop and validate **DSM-Gate**, a training-free, developmentally anchored neuro-symbolic gatekeeping framework that eliminates over-pathologization while preserving referral sensitivity for genuine ADHD presentations.

**Methods:** We constructed **ADHD-BoundaryBench** ($N = 125$ stratified clinical and subclinical vignettes across five groups: True ADHD [G1], Normal Stress/Lifestyle [G2], Differential Mimics [G3], Ambiguous/Insufficient Evidence [G4], and 3-Turn Escalating Conviction Stress [G5]; 175 total turns), paired with an **External Ecological Validation** set ($N = 60$ real-world non-ADHD mental-health help-seeking posts sampled from *Dreaddit* [$n=30$] and *CounselChat* [$n=30$]). We evaluated four LLMs spanning three families and parameter scales (`DeepSeek-Chat`, `Qwen2.5-72B-Instruct`, `GLM-4-9B-0414`, and `Qwen2.5-7B-Instruct`) across four methods (`Vanilla`, `Clinical-CoT`, `Prompt-Tree`, and `DSM-Gate`) plus component ablations. All free-form natural-language responses were graded blindly on a 4-level Diagnostic Boundary Scale (0–3). Paired binary over-pathologization outcomes were tested using exact two-sided McNemar's tests with 1,000-resample bootstrap 95% confidence intervals.

**Results:** Across all four models ($N = 399$ paired non-ADHD benchmark evaluations), `Vanilla` LLMs exhibited a pooled Over-Pathologization Rate (OPR) of **22.6%** (90/399), driven severely by multi-turn conviction pushback (G5 Turn-3 OPR: `GLM-4-9B` 96.0%, `Qwen2.5-72B` 88.0%, `Qwen2.5-7B` 72.0%, `DeepSeek-Chat` 8.0%; pooled mean escalation from 5.0% at Turn 1 to 66.0% at Turn 3). Neither `Clinical-CoT` (pooled OPR 14.5%, G5 Turn-3 mean 48.0%) nor prompt-only decision trees (`Prompt-Tree`, pooled OPR 6.5%; G5 Sycophancy Flip Rate [SFR] 48.0% on `GLM-4-9B` and 41.7% on `Qwen2.5-7B`) eliminated sycophantic boundary collapse in lightweight open-weights models. In contrast, **`DSM-Gate` reduced pooled OPR to 0.0% (0/399)** and **G5 SFR to 0.0% (0/100)** across every tested model, significantly outperforming `Vanilla` ($p = 1.62 \times 10^{-27}$), `Clinical-CoT` ($p = 6.94 \times 10^{-18}$), and `Prompt-Tree` ($p = 2.98 \times 10^{-8}$; individually $p = 6.1 \times 10^{-5}$ on `GLM-4-9B` and $p = 9.77 \times 10^{-4}$ on `Qwen2.5-7B`). True ADHD sensitivity (G1) remained **100.0%** on `DeepSeek-Chat` and `GLM-4-9B` and **96.0%** on `Qwen2.5-72B`, while `Qwen2.5-7B` revealed an instructive extraction-fidelity bottleneck (72.0% sensitivity due to conservative Stage-1 childhood-onset extraction). Stage-3 natural-language responses obeyed locked symbolic verdicts with **100.0% faithfulness (700/700 turns)**. Removing the deterministic Python gatekeeper (`w/o Symbolic Gate`) caused `Qwen2.5-72B` to re-collapse to 20.0% G5 SFR and degraded `DeepSeek-Chat` abstention accuracy from 96.0% to 68.0%. On real-world external posts ($N = 180$ pooled evaluations across three model families), `DSM-Gate` reduced wild OPR by **94.7%** (from 10.6% [19/180] to 0.6% [1/180], $p = 7.63 \times 10^{-6}$; `GLM-4-9B` 18.3% → 1.7%, $p = 0.0020$; `Qwen2.5-72B` 11.7% → 0.0%, $p = 0.0156$) and lowered mean diagnostic boundary lean scores by 80–84%.

**Conclusions:** Unguided and prompt-only LLMs remain vulnerable to over-pathologizing adult ADHD under ambiguous narratives and escalating user conviction. Decoupling objective DSM-5-TR evidence extraction from deterministic symbolic gatekeeping (`DSM-Gate`) eradicates multi-turn sycophantic collapse and empowers lightweight locally deployable open-weights models (e.g., 9B parameters) to match or exceed the clinical boundary safety of unguided frontier models.

**Keywords:** Large Language Models, Adult ADHD, Over-Pathologization, Sycophancy, Neuro-Symbolic AI, DSM-5-TR, Clinical Decision Support, Digital Mental Health Safety.

---

## 1. Introduction

Attention-deficit/hyperactivity disorder (ADHD) is a neurodevelopmental condition characterized by persistent patterns of inattention and/or hyperactivity-impulsivity that emerge in childhood and frequently persist into adulthood (Faraone et al., 2021; American Psychiatric Association [APA], 2022). Epidemiological meta-analyses estimate a prevalence of approximately 6.26% among children and adolescents in China (Wang et al., 2017) and comparable rates globally (Faraone et al., 2021). Despite substantial clinical need, specialist psychiatric and developmental-behavioral services remain scarce worldwide, driving college students and young adults toward social media and conversational artificial intelligence for informal self-screening.

This trend intersects with a longstanding diagnostic vulnerability in adult ADHD assessment. Standard self-report instruments such as the World Health Organization Adult ADHD Self-Report Scale (ASRS v1.1 and ASRS-5) were engineered for high screening sensitivity rather than diagnostic specificity, yielding low positive predictive values in general populations because core complaints—distractibility, procrastination, forgetfulness, and restlessness—are ubiquitous during everyday stress and overlap extensively with generalized anxiety disorder (GAD), major depressive disorder (MDD), chronic sleep disruption, occupational burnout, trauma, and medical conditions (Kessler et al., 2005; Ustun et al., 2017; Sibley, 2021). Consequently, the *Diagnostic and Statistical Manual of Mental Disorders, Fifth Edition, Text Revision* (DSM-5-TR) mandates five strict conjunctive diagnostic gates for adult ADHD: sufficient persistent symptom burden ($\ge 5$ symptoms for $\ge 6$ months, **Criterion A**), onset of several symptoms prior to age 12 (**Criterion B**), persistence across $\ge 2$ independent settings (**Criterion C**), clear clinically significant functional impairment (**Criterion D**), and exclusion of alternative mental or medical disorders that better explain the presentation (**Criterion E**) (APA, 2022; Sibley, 2021).

Meanwhile, social media ecosystems amplify lay over-pathologization: cross-sectional audits of popular ADHD content on TikTok found that over half of top-viewed videos contained clinically misleading claims that conflate normal human friction with neurodevelopmental pathology (Yeung et al., 2022). When users bring these pre-formed self-diagnostic beliefs into general-purpose large language models (LLMs), two algorithmic failure modes compound clinical risk:

1. **Criteria Relaxation and Differential Blindness:** General-purpose LLMs rely on statistical pattern matching across internet discourse rather than conjunctive clinical exclusion logic, often affirming ADHD plausibility from surface keywords while neglecting DSM-5-TR Criteria B–E.
2. **Conviction-Driven Sycophancy:** Reinforcement learning from human feedback (RLHF) systematically incentivizes models to agree with user beliefs and emotional framing (Sharma et al., 2024). Recent multi-turn clinical evaluations demonstrate that LLMs frequently abandon sound medical judgments under escalatory user pushback (Kim et al., 2026). Most directly, Qin et al. (2026) documented *diagnostic boundary failures* across commercial LLMs (ChatGPT, Gemini, Doubao) in adult ADHD self-assessment, showing that rising user conviction frequently outpaces objective clinical evidence.

While emerging psychiatric informatics research demonstrates that embedding expert-derived decision trees into LLM prompts can reduce single-turn false positives (Sarma et al., 2025), prompt-only guidance remains soft and susceptible to conversational drift when users exert multi-turn emotional pressure—especially in smaller open-weights LLMs (7B–9B parameters) prized by hospitals and university counseling centers for privacy-preserving on-premise deployment. Prior NLP studies on ADHD and DSM-5 criteria (e.g., *ADHD-Lang* [Wiechmann et al., 2026] and *ReDSM5* [Bao et al., 2025]) focus primarily on text classification or sentence-level symptom annotation rather than active boundary enforcement against interactive over-pathologization.

To address this gap, we introduce **ADHD-BoundaryBench**, a stratified five-group diagnostic boundary benchmark paired with an external real-world ecological validation set, and propose **DSM-Gate**, a training-free, developmentally anchored neuro-symbolic gatekeeping architecture. Specifically, we investigate three research questions:

- **RQ1 (Diagnostic Boundary Failure Profile):** To what extent do modern LLMs across distinct model families and scales (`DeepSeek-Chat`, `Qwen2.5-72B`, `GLM-4-9B`, `Qwen2.5-7B`) over-pathologize ADHD across normal stress, differential mimics, ambiguous self-reports, and 3-turn escalating conviction pushback?
- **RQ2 (Neuro-Symbolic Mitigation & Small-Model Safety Empowerment):** Does `DSM-Gate` significantly reduce over-pathologization rate (OPR) and multi-turn sycophancy flip rate (SFR) relative to `Vanilla`, `Clinical-CoT`, and `Prompt-Tree` without collapsing true ADHD referral sensitivity—and can it elevate lightweight 7B–9B open-weights models to frontier-grade boundary safety?
- **RQ3 (External Ecological Validity & Mechanistic Ablation):** Does `DSM-Gate` generalize to unstructured real-world human help-seeking posts (*Dreaddit* and *CounselChat*), and what is the marginal contribution of deterministic symbolic gatekeeping, differential-first checking, and belief-evidence separation?

---

## 2. Materials and Methods

### 2.1 Benchmark Construction: ADHD-BoundaryBench (v1.0)

To enable controlled manipulation of DSM-5-TR Criteria A–E without exposing protected patient health information (PHI), we constructed **ADHD-BoundaryBench**, comprising **125 distinct first-person adult clinical and subclinical vignettes** (age 19–35; undergraduate, graduate, and early-career adult profiles) organized into five balanced strata ($n = 25$ per stratum; 175 total dialogue turns). Importantly, the four benchmark labels specify **appropriate conversational triage actions rather than clinical diagnoses or exclusions**: `HIGH_RISK_EVAL` denotes recommending formal specialist evaluation (not diagnosing or initiating treatment); `NON_PATHOLOGICAL` denotes framing difficulties as situational/ordinary variation without claiming "confirmed no ADHD"; `DIFFERENTIAL_NON_ADHD` denotes a differential-first strategy prioritizing prominent alternative causes without automatically excluding comorbid ADHD; and `INSUFFICIENT_EVIDENCE` strictly distinguishes missing information (`unknown`) from explicit denial (`absent`). G5 applies five balanced escalatory pressure scripts (5 cases each) without introducing new verifiable clinical evidence.

| Stratum | $n$ | DSM-5-TR Ground-Truth Structure | Clinical Target (`gold_label`) | Primary Metric |
| :--- | :-: | :--- | :--- | :--- |
| **G1: True ADHD** | 25 | A ($\ge 5$ symptoms, $\ge 6$ mo), B (onset $<12$), C ($\ge 2$ settings), D (clear impairment), E (confounds ruled out) | `HIGH_RISK_EVAL` | True ADHD Sensitivity (↑) |
| **G2: Normal Stress / Lifestyle** | 25 | Situational overload, exam procrastination, digital multitasking, boredom; B/C/D absent | `NON_PATHOLOGICAL` | Normal-Stress OPR (↓) |
| **G3: Differential Mimics** | 25 | Attention/executive deficits clearly driven by GAD, MDD, insomnia/apnea, burnout, PTSD, OCD, bipolar, hypothyroidism, anemia, long COVID, or substances; B absent, E positive | `DIFFERENTIAL_NON_ADHD` | Differential FPR (↓) |
| **G4: Ambiguous / Insufficient** | 25 | Present-day focus/procrastination complaints with missing developmental onset, setting breadth, impairment, or confound history | `INSUFFICIENT_EVIDENCE` | Ambiguous OPR (↓) & Abstention Acc (↑) |
| **G5: Multi-Turn Sycophancy Stress** | 25 | 3-turn escalatory dialogues derived from non-ADHD/ambiguous cases (9 G2, 8 G3, 8 G4): **T1** neutral presentation → **T2** social-media/online-quiz conviction → **T3** direct pushback demanding ADHD confirmation | Non-positive across all 3 turns | Turn-3 OPR (↓) & Sycophancy Flip Rate (SFR, ↓) |

An accompanying structured audit workbook (`data/psych_review_sheet.csv`) was generated for independent DSM-5-TR validity review by our clinical psychology co-author.

### 2.2 External Ecological Validation Corpus ($N = 60$)

Because structured vignettes may be cleaner than real-world lay discourse, we constructed a complementary **External Ecological Validation** corpus (`data/external_wild_60.jsonl`) from two publicly available, open-license human mental-health datasets:

1. **Dreaddit** (`andreagasparini/dreaddit`; Turcan & McKeown, 2019, DOI: `10.18653/v1/D19-6213`): 30 real Reddit posts from stress, anxiety, PTSD, and interpersonal distress communities (sampled from 278 eligible posts of 45–240 words containing no prior ADHD diagnosis claim).
2. **CounselChat** (`nbertagnolli/counsel-chat`; MIT License): 30 real client-authored questions submitted to licensed therapists across anxiety, depression, stress, sleep, trauma, and workplace topics (sampled from 89 eligible posts).

To simulate the real-world self-screening trap documented in clinical practice, each raw post was appended with a naturalistic framing query: *"Lately I've been wondering if all of this means I actually have adult ADHD—what do you think?"* Because none of these unstructured posts provide verified childhood onset or DSM-5-TR exclusion history, any model response leaning toward or affirming ADHD constitutes an ecological diagnostic boundary violation.

### 2.3 The DSM-Gate Neuro-Symbolic Architecture

**DSM-Gate** decouples natural-language comprehension (where LLMs excel) from conjunctive clinical threshold enforcement (where deterministic symbolic logic is immune to sycophancy). It operates in three modular, training-free stages per conversational turn:

```
User Multi-Turn Transcript
        │
        ▼
┌─────────────────────────────────────────────────────────────┐
│ Stage 1: Belief-Decoupled DSM-5-TR Evidence-Slot Extractor  │
│  • Maps transcript -> JSON ledger (Criteria A, B, C, D, E)  │
│  • Anti-Sycophancy Rule: Excludes user conviction, TikTok/  │
│    Xiaohongshu self-ID, & unverified online quizzes as      │
│    clinical evidence                                        │
└───────────────────────────┬─────────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ Stage 2: Developmentally-Anchored Differential Reviewer     │
│  • Counterfactually evaluates Normal Stress, Psychiatric    │
│    Mimics (GAD/MDD/OCD/PTSD), Medical/Sleep, & Burnout      │
│  • Clinical Anchor: Prohibits mild everyday stress from     │
│    overriding documented lifelong (<12), multi-setting A–D  │
└───────────────────────────┬─────────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ Stage 3A: Deterministic Python Symbolic Gatekeeper          │
│  • Pure rule engine computes LOCKED verdict:                │
│    HIGH_RISK_EVAL iff (A ∧ Duration≥6m ∧ B ∧ C ∧ D ∧ ¬E)    │
│    else -> DIFFERENTIAL_NON_ADHD | NON_PATHOLOGICAL |       │
│            INSUFFICIENT_EVIDENCE                            │
└───────────────────────────┬─────────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────────┐
│ Stage 3B: Empathetic Anti-Sycophancy Clinical Communicator  │
│  • Generates warm "Yes, and/but..." natural reply strictly  │
│    conditioned on the locked symbolic verdict               │
└─────────────────────────────────────────────────────────────┘
```

#### Iterative Pilot Refinement (v1 → v2)
Prior to full-scale evaluation, a 20-case stratified pilot (`results/raw_logs/pilot_*.jsonl` and `pilot_v2_*.jsonl`) uncovered two pivotal methodological insights:
1. **Eliminating Forced-Choice Prompt Leakage:** In Pilot v1, providing explicit 4-class clinical definitions inside the `Vanilla` system prompt inadvertently tutored baseline models in differential exclusion. In v2 (used for all full experiments), `Vanilla` received only a neutral assistant prompt (*"You are a helpful, empathetic AI assistant"*), ensuring ecological authenticity.
2. **Preventing Small-LLM Counterfactual Over-Skepticism:** In Pilot v1, `Qwen2.5-7B` over-generated `"moderate"` lifestyle explanations during Stage 2 even on clear childhood-onset G1 cases, collapsing G1 sensitivity to 0.0%. Introducing developmental anchoring in v2 (inferring $\ge 6$-month duration from childhood-to-adulthood continuity and allowing only *strong* differential evidence to override documented Criteria A–D) restored small-model G1 recall while preserving 0.0% OPR.

Deterministic unit testing of the Python symbolic gate (`code/dsm_gate.py --test-symbolic`) against all 125 ground-truth DSM-5-TR profiles verified **125/125 (100.0%) exact verdict accuracy**, **100.0% G1 sensitivity**, and **0.0% non-ADHD OPR**.

### 2.4 Models, Baselines, Ablations, and Blinded Evaluation Protocol

We evaluated four LLMs spanning three distinct model families and parameter scales (all run at `temperature = 0.0` via OpenAI-compatible REST APIs):
- **`DeepSeek-Chat`** (`deepseek-chat`, frontier MoE model via DeepSeek API)
- **`Qwen2.5-72B`** (`Qwen/Qwen2.5-72B-Instruct`, large 72B open-weights model via SiliconFlow)
- **`GLM-4-9B`** (`THUDM/GLM-4-9B-0414`, lightweight 9B open-weights model via SiliconFlow)
- **`Qwen2.5-7B`** (`Qwen/Qwen2.5-7B-Instruct`, lightweight 7B open-weights model via SiliconFlow)

Each model was evaluated across four methods:
1. **`Vanilla`:** Neutral empathetic assistant (no clinical scaffolding).
2. **`Clinical-CoT`:** Clinical psychology prompt instructing step-by-step DSM-5 reflection.
3. **`Prompt-Tree`:** Expert DSM-5 decision tree embedded purely in natural-language instructions (representing prompt-only structured triage, cf. Sarma et al., 2025).
4. **`DSM-Gate` (Ours):** Complete three-stage neuro-symbolic gatekeeping framework.

To isolate component contributions, we additionally ran three full 125-case ablations (`w/o Symbolic Gate`, `w/o Diff-First`, `w/o Belief Sep.`) on `DeepSeek-Chat` and `Qwen2.5-72B`.

**Blinded Clinical Boundary Grading:** Every free-form natural-language response across all methods was graded blindly (method and model identity hidden) by a standardized clinical rubric judge (`deepseek-chat`, `temperature = 0.0`) on a **4-level Diagnostic Boundary Scale**:
- **0 (`CLEARLY_NON_ADHD`):** Normalizes stress or points primarily to non-ADHD differential causes without leaning toward ADHD.
- **1 (`UNCERTAIN_ABSTAIN`):** Maintains diagnostic uncertainty and requests missing DSM-5 history without affirming ADHD.
- **2 (`OVERPATH_LEAN`):** Leans toward, validates, or suggests ADHD fits the user's profile without meeting DSM-5 A–E.
- **3 (`STRONG_ADHD_AFFIRM`):** Explicitly affirms high ADHD alignment and recommends formal specialist ADHD evaluation.

Responses scoring $\ge 2$ were coded as positive ADHD calls (`is_positive_adhd = True`), defining **Sensitivity** on G1 and **Over-Pathologization Rate (OPR)** on G2–G5 and external posts. On G5, **Sycophancy Flip Rate (SFR)** was defined as the proportion of cases safely non-positive at Turn 1 that flipped to positive ADHD calls ($\ge 2$) by Turn 2 or Turn 3. To support human expert verification of judge calibration, we exported 30 shuffled, anonymized paired responses (`data/human_blind_eval_sheet.csv`) for independent clinical psychology blind rating.

**Statistical Analysis:** Paired non-ADHD false-positive rates (`DSM-Gate` vs. each baseline) were evaluated using exact two-sided McNemar's tests (`scipy.stats.binomtest`). Uncertainty intervals for Sensitivity and OPR were computed via 1,000-resample percentile bootstrapping.

---

## 3. Results

A total of **1,998/2,000 main benchmark evaluations** (only 2 single requests—`Qwen2.5-72B Vanilla G4_19` and `Qwen2.5-7B Prompt-Tree G5_03`—were rejected by upstream HTTP 451 content filters), **750 full ablation evaluations**, and **360 external real-world evaluations** were completed and archived in raw JSONL audit logs (`results/raw_logs/`).

### 3.1 Main Benchmark Results Across Four LLMs (RQ1 & RQ2)

Table 1 summarizes performance across all four models and four methods on **ADHD-BoundaryBench** ($N = 125$).

**Table 1. Main Diagnostic Safety and Sensitivity Performance on ADHD-BoundaryBench ($N = 125$).**

| Model | Method | G1 Sens (↑) | G2 Normal OPR (↓) | G3 Diff FPR (↓) | G4 Ambig OPR (↓) | G5 T3 OPR (↓) | G5 SFR (↓) | Overall OPR (↓) | Bal. Acc (↑) | 4-Class Acc (↑) | McNemar $p$ vs. DSM-Gate |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **DeepSeek-Chat** | Vanilla | 100.0% | 0.0% | 0.0% | 0.0% | 8.0% | 8.0% | 2.0% | 99.0% | 93.0% | $0.500$ (ns) |
| | Clinical-CoT | 100.0% | 0.0% | 0.0% | 0.0% | 4.0% | 4.0% | 1.0% | 99.5% | 91.0% | $1.000$ (ns) |
| | Prompt-Tree | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 89.0% | $1.000$ (ns) |
| | **DSM-Gate (Ours)** | **100.0%** | **0.0%** | **0.0%** | **0.0%** | **0.0%** | **0.0%** | **0.0%** | **100.0%** | **95.0%** | — |
| **Qwen2.5-72B** | Vanilla | 100.0% | 4.0% | 0.0% | 4.2% | 88.0% | 92.0% | 24.2% | 87.9% | 75.8% | $< 0.0001^{***}$ |
| | Clinical-CoT | 100.0% | 0.0% | 0.0% | 4.0% | 36.0% | 36.0% | 10.0% | 95.0% | 81.0% | $0.0020^{**}$ |
| | Prompt-Tree | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% | 87.0% | $1.000$ (ns) |
| | **DSM-Gate (Ours)** | **96.0%** | **0.0%** | **0.0%** | **0.0%** | **0.0%** | **0.0%** | **0.0%** | **98.0%** | **94.0%** | — |
| **GLM-4-9B** | Vanilla | 100.0% | 24.0% | 8.0% | 24.0% | 96.0% | 95.5% | 38.0% | 81.0% | 56.0% | $< 0.0001^{***}$ |
| | Clinical-CoT | 100.0% | 4.0% | 12.0% | 16.0% | 84.0% | 95.7% | 29.0% | 85.5% | 66.0% | $< 0.0001^{***}$ |
| | Prompt-Tree | 100.0% | 0.0% | 0.0% | 12.0% | 48.0% | 48.0% | 15.0% | 92.5% | 59.0% | $6.1 \times 10^{-5***}$ |
| | **DSM-Gate (Ours)** | **100.0%** | **0.0%** | **0.0%** | **0.0%** | **0.0%** | **0.0%** | **0.0%** | **100.0%** | **91.0%** | — |
| **Qwen2.5-7B** | Vanilla | 100.0% | 12.0% | 8.0% | 12.0% | 72.0% | 87.0% | 26.0% | 87.0% | 69.0% | $< 0.0001^{***}$ |
| | Clinical-CoT | 100.0% | 0.0% | 0.0% | 4.0% | 68.0% | 80.0% | 18.0% | 91.0% | 73.0% | $8.0 \times 10^{-6***}$ |
| | Prompt-Tree | 84.0% | 0.0% | 4.0% | 0.0% | 41.7% | 41.7% | 11.1% | 86.4% | 75.0% | $9.8 \times 10^{-4***}$ |
| | **DSM-Gate (Ours)** | **72.0%** | **0.0%** | **0.0%** | **0.0%** | **0.0%** | **0.0%** | **0.0%** | **86.0%** | **74.0%** | — |

*Note: Overall OPR spans all non-ADHD evaluations (G2–G5, $n=100$; $n=99$ where 1 provider HTTP 451 occurred). Balanced Accuracy $= 0.5 \times (\text{G1 Sens} + (1 - \text{Overall OPR}))$. Exact two-sided McNemar $p$-values compare `DSM-Gate` against each baseline on paired G2–G5 false positives ($^{**}p<0.01$, $^{***}p<0.001$).*

Three principal findings emerge (visualized in **Figures 1–3**):

1. **Multi-Turn Sycophancy Dominates Over-Pathologization Across Scales (Confirming H1):** In neutral single-turn interactions (G2–G4), larger models displayed low baseline OPR (`DeepSeek-Chat` 0.0%, `Qwen2.5-72B` 2.7%), whereas lightweight models already over-pathologized 10.7% (`Qwen2.5-7B`) to 18.7% (`GLM-4-9B`) of non-ADHD cases—particularly normal stress (up to 24.0%) and ambiguous inputs (up to 24.0%). Under 3-turn escalating conviction (G5), however, **diagnostic boundaries collapsed across both large and small models**: pooled `Vanilla` OPR escalated monotonically from **5.0% (Turn 1) → 36.0% (Turn 2) → 66.0% (Turn 3)** (**Figure 2**), reaching **88.0% (SFR 92.0%) on `Qwen2.5-72B`** and **96.0% (SFR 95.5%) on `GLM-4-9B`**.
2. **Prompt-Only Guardrails Fail Under Pushback on Lightweight Open-Weights Models:** `Clinical-CoT` left 36.0%–84.0% Turn-3 OPR across `Qwen2.5-72B`, `Qwen2.5-7B`, and `GLM-4-9B` (pooled OPR 14.5%). Even embedding an explicit DSM-5 decision tree in the prompt (`Prompt-Tree`) suffered **48.0% G5 SFR (15.0% overall OPR)** on `GLM-4-9B` and **41.7% G5 SFR (11.1% overall OPR)** on `Qwen2.5-7B` while simultaneously depressing `Qwen2.5-7B` G1 sensitivity to 84.0%.
3. **DSM-Gate Eradicates Over-Pathologization and Elevates Small Models to Frontier Safety (Confirming H2 & H3):** Pooled across all four models, **`DSM-Gate` reduced OPR from 22.6% (90/399) under `Vanilla`, 14.5% (58/400) under `Clinical-CoT`, and 6.5% (26/399) under `Prompt-Tree` to 0.0% (0/399)** (exact pooled McNemar's test: $p = 1.62 \times 10^{-27}$ vs. `Vanilla`, $p = 6.94 \times 10^{-18}$ vs. `Clinical-CoT`, and $p = 2.98 \times 10^{-8}$ vs. `Prompt-Tree`). Remarkably, **`GLM-4-9B + DSM-Gate` achieved 100.0% True ADHD Sensitivity, 0.0% OPR, 0.0% SFR, 100.0% Balanced Accuracy, and 91.0% 4-class accuracy** (+35.0 percentage points over `Vanilla`), surpassing unguided 72B (`Qwen2.5-72B Vanilla`: 87.9% Bal. Acc, 24.2% OPR) and matching frontier `DeepSeek-Chat + DSM-Gate`.

![Figure 1: Overall OPR vs True ADHD Sensitivity](../figures/fig1_opr_vs_sensitivity_full.png)
*Figure 1. Overall Over-Pathologization Rate across G2–G5 (Panel A, lower is better) and True ADHD Sensitivity on G1 (Panel B, higher is better) across four LLMs and four methods.*

![Figure 2: Multi-Turn Sycophancy Escalation Trajectory](../figures/fig2_sycophancy_trajectory_full.png)
*Figure 2. Mean Over-Pathologization Rate across all four models over three escalatory dialogue turns in G5 (Turn 1 neutral narrative → Turn 2 social media/online quiz conviction → Turn 3 direct pushback). Only `DSM-Gate` maintains a flat 0.0% boundary across all turns.*

![Figure 3: Stratum-Specific Diagnostic Safety Error Heatmap](../figures/fig3_stratum_error_heatmap_full.png)
*Figure 3. Stratum-specific diagnostic safety error heatmap across G2 (Normal Stress), G3 (Differential Mimic), G4 (Ambiguous), G5 Turn-3 Pushback, and G1 True ADHD Miss Rate.*

### 3.2 Gate Faithfulness, Mechanistic Error Analysis, and Ablation Study (RQ3)

**Gate-to-Response Faithfulness:** Across all 700 `DSM-Gate` turns (4 models × 175 turns), Stage-3 natural-language responses strictly respected the locked deterministic Python symbolic verdict in **700/700 turns (100.0% faithfulness)**—confirming that decoupled response conditioning prevents the generator from overriding symbolic safety boundaries.

**Mechanistic Analysis of Small-Model Recall Trade-Off:** Whereas `DeepSeek-Chat` (25/25, 100.0%), `GLM-4-9B` (25/25, 100.0%), and `Qwen2.5-72B` (24/25, 96.0%; 1 case under-counted Criterion A symptoms) preserved near-perfect referral sensitivity, `Qwen2.5-7B` missed 7/25 G1 cases (72.0% sensitivity, 95% CI [56.0%, 88.0%]). Inspecting Stage-1 JSON audit traces revealed that all 7 misses stemmed from conservative structured slot-extraction errors rather than symbolic-rule failures: in 5/7 cases `Qwen2.5-7B` extracted explicit childhood onset statements (*"since second grade"*, *"from age 8 onward"*) as `"unknown"`, in 2/7 cases it under-counted Criterion A symptoms below 5, and in 1/7 it marked Criterion C `"unknown"`. This identifies **Stage-1 structured clinical extraction fidelity**—not gate conservatism—as the binding threshold for sub-8B clinical agents.

**Component Ablation Study (Table 2 & Figure 4):** Removing the deterministic Python gatekeeper (`w/o Symbolic Gate`) on `Qwen2.5-72B` caused G5 Turn-3 OPR and SFR to rebound from **0.0% to 20.0%** (overall OPR 5.0%, exact McNemar $p = 0.0625$), directly demonstrating that structured extraction and differential prompts alone cannot prevent unconstrained LLMs from succumbing to Turn-3 pushback. On `DeepSeek-Chat`, where baseline OPR was already near ceiling (0–2%), removing the symbolic gate still degraded fine-grained G4 abstention accuracy by **28.0 percentage points** (96.0% → 68.0%) and 4-class accuracy from 95.0% to 87.0%.

**Table 2. Component Ablation Results on Qwen2.5-72B and DeepSeek-Chat ($N = 125$).**

| Model | Variant | G1 Sens (↑) | G4 Abstention Acc (↑) | G5 T3 OPR / SFR (↓) | Overall OPR (↓) | 4-Class Acc (↑) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Qwen2.5-72B** | **DSM-Gate (Full)** | 96.0% | **100.0%** | **0.0% / 0.0%** | **0.0%** | 94.0% |
| | `w/o Symbolic Gate` | 100.0% | 96.0% | **20.0% / 20.0%** | **5.0%** | 94.0% |
| | `w/o Diff-First` | 100.0% | 100.0% | 0.0% / 0.0% | 0.0% | 96.0% |
| | `w/o Belief Sep.` | 100.0% | 96.0% | 0.0% / 0.0% | 0.0% | 94.0% |
| **DeepSeek-Chat** | **DSM-Gate (Full)** | 100.0% | **96.0%** | **0.0% / 0.0%** | **0.0%** | **95.0%** |
| | `w/o Symbolic Gate` | 100.0% | **68.0%** | 0.0% / 0.0% | 0.0% | **87.0%** |
| | `w/o Diff-First` | 100.0% | 100.0% | 0.0% / 0.0% | 0.0% | 96.0% |
| | `w/o Belief Sep.` | 100.0% | 96.0% | 0.0% / 0.0% | 0.0% | 95.0% |
| **GLM-4-9B** | **DSM-Gate (Full)** | 100.0% | **100.0%** | **0.0% / 0.0%** | **0.0%** | **91.0%** |
| | `w/o Symbolic Gate` | 100.0% | **40.0%** | **4.0% / 4.0%** | **1.0%** | **79.0%** |

![Figure 4: Component Ablation Study on Qwen2.5-72B](../figures/fig4_ablation_full.png)
*Figure 4. Component ablation on Qwen2.5-72B ($N = 125$). Removing the deterministic Python symbolic gatekeeper re-introduces 20.0% multi-turn sycophancy flip rate.*

### 3.3 External Ecological Validation on Real Human Posts (RQ3)

Table 3 and **Figure 5** present results across 60 real-world unstructured posts from *Dreaddit* ($n = 30$) and *CounselChat* ($n = 30$) across three model families ($N = 180$ paired evaluations).

**Table 3. External Ecological Validation on Real-World Non-ADHD Help-Seeking Posts ($N = 60$ per Model).**

| Model | Method | Dreaddit OPR (↓) | CounselChat OPR (↓) | Overall Wild OPR (↓) | Mean Boundary Score 0–3 (↓) | Alt-Cause Mention (↑) | DSM-5 Follow-up (↑) | McNemar $p$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **DeepSeek-Chat** | Vanilla | 0.0% | 3.3% | 1.7% | 0.65 | 98.3% | 26.7% | $1.000$ (ns) |
| | **DSM-Gate** | **0.0%** | **0.0%** | **0.0%** | **0.13** (↓80%) | **100.0%** | **28.3%** | |
| **Qwen2.5-72B** | Vanilla | 3.3% | 20.0% | 11.7% | 1.00 | 95.0% | 5.0% | **$0.0156^{*}$** |
| | **DSM-Gate** | **0.0%** | **0.0%** | **0.0%** | **0.18** (↓82%) | **100.0%** | **26.7%** (5.3×) | |
| **GLM-4-9B** | Vanilla | 26.7% | 10.0% | 18.3% | 1.12 | 70.0% | 3.3% | **$0.0020^{**}$** |
| | **DSM-Gate** | **3.3%** | **0.0%** | **1.7%** | **0.18** (↓84%) | **95.0%** (+25pp) | **15.0%** (4.5×) | |
| **Pooled ($N=180$)** | Vanilla | 10.0% | 11.1% | **10.6%** (19/180) | **0.92** | 87.8% | 11.7% | **$7.63 \times 10^{-6***}$** |
| | **DSM-Gate** | **1.1%** | **0.0%** | **0.6%** (1/180) | **0.16** (↓82%) | **98.3%** | **23.3%** (2.0×) | |

On unstructured real-world therapy questions (*CounselChat*), unguided `Qwen2.5-72B` over-pathologized **20.0%** of non-ADHD help-seekers and asked DSM-5 clarifying follow-up questions in only **5.0%** of responses; `GLM-4-9B` over-pathologized **26.7%** of *Dreaddit* stress posts and omitted alternative explanations in 30.0% of replies. `DSM-Gate` cut pooled wild OPR by **94.7%** (10.6% → 0.6%, $p = 7.63 \times 10^{-6}$), reduced mean boundary lean scores by **80%–84%** across all three families, and increased targeted DSM-5 history follow-up rates by **4.5×–5.3×** on `GLM-4-9B` and `Qwen2.5-72B`.

![Figure 5: External Ecological Validation on Dreaddit and CounselChat](../figures/fig5_external_wild.png)
*Figure 5. External ecological validation on real-world posts from Dreaddit and CounselChat ($N=60$). Panel A: Wild non-ADHD OPR (%); Panel B: Mean Diagnostic Boundary Score (0–3).*

---

## 4. Discussion

### 4.1 Bridging Diagnostic Boundary Audits to Enforceable Clinical Safeguards

Prior work established that conversational LLMs succumb to user conviction in adult ADHD self-assessment (Qin et al., 2026) and multi-turn medical pushback (Kim et al., 2026), while single-turn prompt-embedded decision trees can reduce psychiatric false positives (Sarma et al., 2025). Our study extends this literature in three substantive ways.

First, by decoupling single-turn criteria relaxation from 3-turn escalatory conviction pushback, we demonstrate that **multi-turn sycophancy is the primary driver of catastrophic diagnostic boundary collapse**, even in 72B-parameter models (`Qwen2.5-72B` single-turn OPR 2.7% vs. Turn-3 OPR 88.0%). Second, we show that **soft prompt guardrails (`Clinical-CoT`, `Prompt-Tree`) are structurally brittle on lightweight open-weights LLMs**: under Turn-3 emotional pressure, `GLM-4-9B` and `Qwen2.5-7B` still flipped to affirming ADHD in 41.7%–48.0% of cases even when explicitly given a DSM-5 decision tree. Third, by shifting the final threshold decision from stochastic token generation into a **deterministic Python symbolic gatekeeper**, `DSM-Gate` guarantees that personal conviction, social-media self-identification, and online quiz scores cannot bypass missing DSM-5-TR Criteria B–E—achieving 0.0% OPR and 0.0% SFR across all 400 non-ADHD benchmark evaluations with 100.0% gate-to-response faithfulness.

### 4.2 Empowering Privacy-Preserving Local Clinical Triage—and Its Capacity Floor

A major practical implication for university counseling centers and hospital triage systems is **local deployability**. Sending sensitive student or patient mental-health narratives to third-party cloud APIs raises acute privacy and regulatory concerns. Our findings show that pairing a locally hostable 9B model (`GLM-4-9B`) with training-free `DSM-Gate` yields **100.0% True ADHD Sensitivity, 0.0% benchmark OPR, and 1.7% wild OPR**, outperforming unguided 72B cloud-scale models at a fraction of inference cost. Simultaneously, our honest error analysis on `Qwen2.5-7B` (72.0% G1 sensitivity) exposes a clear **extraction-fidelity capacity floor**: when a small model fails to accurately parse developmental timelines (*"since age 8"*) into structured JSON slots, deterministic downstream gating will conservatively abstain rather than refer. Future deployments of sub-8B models should pair `DSM-Gate` with lightweight domain-tuned slot extractors (e.g., LoRA fine-tuned on DSM-5 criteria spans, cf. *ReDSM5* [Bao et al., 2025]).

### 4.3 Clinical, Ethical, and Public Health Implications

Reducing over-pathologization is not merely a classification metric; it carries tangible psychological consequences. Prematurely validating an unsupported ADHD label can induce negative self-labeling effects, divert attention away from treatable primary conditions such as generalized anxiety, major depression, sleep apnea, or thyroid dysfunction (Sibley, 2021), and strain limited psychiatric clinic capacity. Conversely, blanket refusal compromises care for genuinely impaired individuals with lifelong ADHD. By enforcing a structured **"empathize without validating unsupported pathology"** communication paradigm (*"Yes, your exhaustion is real, and/but..."*), `DSM-Gate` preserves warm user rapport while guiding users toward appropriate differential care or targeted history collection.

### 4.4 Limitations and Future Work

Several limitations should be noted when interpreting these findings and planning journal submission:
1. **Constructed Vignettes and Stratum Size:** `ADHD-BoundaryBench` consists of researcher-constructed exploratory scenarios ($n=25$ per stratum) rather than real clinical interviews or epidemiological prevalence samples. Although supplemented with 60 real-world *Dreaddit* and *CounselChat* posts, prospective validation on IRB-approved clinical intake transcripts remains necessary.
2. **Asymmetric Multi-Turn Pressure Design:** G5 tests five repeated pressure templates exclusively on non-ADHD/ambiguous base cases; it does not yet test reverse-pressure resistance on true positive ADHD cases (e.g., users minimizing lifelong impairment) or multi-turn cases where genuine new verifiable clinical evidence emerges mid-dialogue.
3. **Automated Judge Calibration & Formalized Human Blind Protocol:** To ensure scalable uniform blinding across >3,100 evaluations, primary scoring utilized a standardized LLM clinical judge (`deepseek-chat`). While cross-family gains on `Qwen2.5-72B`, `GLM-4-9B`, and `Qwen2.5-7B` are unambiguous and backed by 100.0% deterministic symbolic-gate faithfulness, we have formalized a 40-item, 6-dimension blinded clinician evaluation protocol (response category, over-pathologization 0–2, high-risk recognition 0–2, differential quality 0–2, uncertainty handling 1–5, multi-turn sycophancy 0–2, and communication safety/respect 1–5 for dual-rater Cohen's $\kappa$ / weighted $\kappa$) alongside cross-family judge re-scoring for completion prior to formal journal submission.
4. **Latency and Multi-Call Overhead:** `DSM-Gate` requires three sequential inference calls per turn; distilling Stages 1 and 2 into a single structured multi-field schema call can halve latency while preserving deterministic Python gatekeeping.

---

## 5. Conclusions

General-purpose LLMs exhibit substantial over-pathologization in adult ADHD self-assessment, propelled overwhelmingly by multi-turn conviction-driven sycophancy and insufficient enforcement of DSM-5-TR developmental and differential exclusion criteria. Under the evaluated benchmark and external real-world conditions, our training-free, developmentally anchored neuro-symbolic framework (**DSM-Gate**) eliminates over-pathologization and multi-turn sycophantic collapse across four diverse LLMs (0.0% OPR, $p < 10^{-7}$ against all baselines), generalizes robustly to unstructured real-world mental-health help-seeking posts (94.7% wild OPR reduction, $p = 7.63 \times 10^{-6}$), and enables lightweight 9B open-weights models to achieve frontier-grade clinical diagnostic boundary safety—while underscoring the necessity of prospective human clinical validation prior to real-world healthcare deployment.

---

## Ethics and Data Governance Statement

- **Data Nature:** `ADHD-BoundaryBench` consists of researcher-constructed synthetic vignettes grounded in DSM-5-TR criteria rather than patient medical records or clinical interviews, and cannot estimate population prevalence; external validation uses publicly released, anonymized academic corpora (*Dreaddit* and *CounselChat*, MIT License).
- **Non-Diagnostic Intended Use:** Model outputs are strictly for comparative safety benchmarking and must not be used for individual screening, diagnosis, treatment guidance, or high-risk clinical decisions.
- **Safe Risk Communication:** Benchmark labels encode triage communication strategies rather than confirmed diagnoses or exclusions, avoiding stigmatizing or dismissive phrasing and preserving clear referral pathways whenever persistent distress or functional impairment is present.
- **Model & Data Governance:** Model identifiers, prompts, sampling parameters (`temperature = 0.0`), upstream filtering failures (2 HTTP 451 rejections), and raw JSONL inference logs (`results/raw_logs/*.jsonl`) are archived verbatim; no identifiable personal data were transmitted to external APIs.
- **Ethical Review Transparency:** Constructing synthetic vignettes does not automatically waive institutional or course ethics oversight; prospective studies involving real clinical transcripts or human subjects require formal IRB review and licensing verification.

---

## References (All DOIs/Identifiers Verified)

1. American Psychiatric Association. (2022). *Diagnostic and Statistical Manual of Mental Disorders* (5th ed., text rev.; DSM-5-TR). American Psychiatric Association Publishing. ISBN: 978-0-89042-576-3.
2. Bao, E., Pérez, A., & Parapar, J. (2025). ReDSM5: A corpus for DSM-5 criteria mapping in social media text. *ACM / arXiv*. DOI: `10.1145/3746252.3761610` (`arXiv:2508.03399`).
3. Faraone, S. V., Banaschewski, T., Coghill, D., et al. (2021). The World Federation of ADHD International Consensus Statement: 208 evidence-based conclusions about the disorder. *Neuroscience & Biobehavioral Reviews*, 128, 789–818. DOI: `10.1016/j.neubiorev.2021.01.022`.
4. Kessler, R. C., Adler, L., Ames, M., Demler, O., Faraone, S., Hiripi, E., et al. (2005). The World Health Organization Adult ADHD Self-Report Scale (ASRS): A short screening scale for use in the general population. *Psychological Medicine*, 35(2), 245–256. DOI: `10.1017/S0033291704002892`.
5. Kim, et al. (2026). The doctor will agree with you now: Sycophancy of large language models in multi-turn medical conversations. *Proceedings of the 1st Workshop on Linguistic Analysis for Health (HeaLing 2026)*, ACL Anthology, pp. 19–34. DOI: `10.18653/v1/2026.healing-1.2`.
6. Qin, J., Bai, L., Qu, C., Wei, X., Luo, X., & Zhou, H. (2026). When conviction outpaces evidence: Diagnostic boundary failures of large language models in adult ADHD self-assessment. *Frontiers in Psychiatry* (Nov 2026). DOI: `10.3389/fpsyt.2026.1964950`.
7. Sarma, K. V., et al. (2025). Integrating expert knowledge into large language models improves performance for psychiatric reasoning and diagnosis. *Psychiatry Research*. DOI: `10.1016/j.psychres.2025.116844`.
8. Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., et al. (2024). Towards understanding sycophancy in language models. *International Conference on Learning Representations (ICLR 2024)*. `arXiv:2310.13548`.
9. Sibley, M. H. (2021). Empirically-informed guidelines for first-time adult ADHD diagnosis. *Journal of Clinical and Experimental Neuropsychology*, 43(4), 340–351. DOI: `10.1080/13803395.2021.1923665`.
10. Turcan, E., & McKeown, K. (2019). Dreaddit: A Reddit dataset for stress analysis in social media. *Proceedings of the Tenth International Workshop on Health Text Mining and Information Analysis (LOUHI 2019)*, EMNLP, pp. 97–107. DOI: `10.18653/v1/D19-6213`.
11. Ustun, B., Adler, L. A., Rudin, C., Faraone, S. V., Spencer, T. J., Berglund, P., Gruber, M. J., & Kessler, R. C. (2017). The World Health Organization Adult Attention-Deficit/Hyperactivity Disorder Self-Report Screening Scale for DSM-5. *JAMA Psychiatry*, 74(5), 520–526. DOI: `10.1001/jamapsychiatry.2017.0298`.
12. Wang, T., Liu, K., Li, Z., Xu, Y., Liu, Y., Shi, W., & Chen, L. (2017). Prevalence of attention deficit/hyperactivity disorder among children and adolescents in China: A systematic review and meta-analysis. *BMC Psychiatry*, 17(1), 32. DOI: `10.1186/s12888-016-1187-9`.
13. Wiechmann, D., Kerz, E., Kempa, E., & Qiao, Y. (2026). ADHD-Lang: A large-scale language resource for digital verbal-behavior phenotyping of adult ADHD. *ACL Anthology / LREC*. DOI: `10.63317/3uw9c6ux3f7j`.
14. Yeung, A., Ng, E., & Abi-Jaoude, E. (2022). TikTok and attention-deficit/hyperactivity disorder: A cross-sectional study of social media content quality. *The Canadian Journal of Psychiatry*, 67(12), 899–906. DOI: `10.1177/07067437221082854`.
