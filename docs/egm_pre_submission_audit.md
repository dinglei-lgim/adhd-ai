> **历史材料状态：** 本文包含早期计划或旧版结果描述，部分主张尚未按修订后的 DSM-Gate 代码重新评估。请勿将其中的模拟盲评、外部文本测试或旧统计结果理解为真人临床验证或确认性证据；当前状态以 `docs/revision_status.md` 为准。

# Pre-Submission Multi-Perspective Audit Report (EGM Fresh-Eyes Review)

**Target Manuscript:** *Mitigating Over-Pathologization in Large Language Model ADHD Assessment via DSM-5-TR Neuro-Symbolic Gatekeeping and Differential-First Reasoning*  
**Files Audited:** `paper/manuscript.tex` / `paper/manuscript_twocol.tex` (`\journal{Psychiatry Research}`)  
**Audit Method:** Elephant-Goldfish Model (EGM) — three isolated fresh-eyes reviewers with zero shared context:
1. **Hostile Methodology Reviewer (`egm-design`)** — experimental design, statistical validity, ablation logic, construct validity.
2. **Academic Copy Editor (`egm-style`)** — Elsevier *Psychiatry Research* compliance, LaTeX formatting, precision, redundancy, and prose hygiene.
3. **Naive Reader Auditor (`egm-comprehension`)** — undefined acronyms, missing operational definitions, numeric/denominator mismatches, and comprehension gaps.

---

## 1. Critical Blockers (Must Fix Before Submission / Course Defense)

### B1. Unfinished Draft Placeholder & Dimension Count Bug (`Section 2.2`, around L296)
- **Finding:** The text explicitly states *"for completion prior to formal journal submission"* (a drafting placeholder that triggers instant desk rejection) and labels a **7-item** rubric list as a **"6-dimension"** clinical protocol.
- **Fix:** Remove the placeholder clause, accurately state the current validation status (automated LLM judge + rule-verified symbolic audit, with independent clinician blind scoring explicitly scoped as future work / ongoing validation in Limitations), and correct `"6-dimension"` → `"7-dimension"` (or align the list to 6 items).

### B2. Unaddressed Ablation Contradiction (`Title`, `Section 3.2`, `Table 2`)
- **Finding:** Table 2 shows that removing Differential-First Reasoning (`w/o Diff-First`) **strictly outperforms** full `DSM-Gate` on both large models:
  - `Qwen2.5-72B`: G1 Sensitivity **100.0% vs. 96.0%**, 4-Cls Acc **96.0% vs. 94.0%**, while maintaining **0.0% OPR**.
  - `DeepSeek-Chat`: G4 Abstention **100.0% vs. 96.0%**, 4-Cls Acc **96.0% vs. 95.0%**, while maintaining **0.0% OPR**.
  - Similarly, `w/o Belief Sep.` shows **0.0% OPR degradation** on both models.
- Yet the title, abstract, and Section 3.2 foreground *"Differential-First Reasoning"* as essential and omit any discussion of why `w/o Diff-First` matches or beats full `DSM-Gate` on the primary metrics (while RQ3 explicitly asks about all three components).
- **Fix:** Directly analyze all three ablation rows in Section 3.2! Clarify that **Stage-3 symbolic rule enforcement (`w/o Rule Gate` → OPR jumps to 30%–44%) is the primary driver of zero-OPR safety**, whereas `Diff-First` and `Belief Sep.` primarily improve *explanation quality / differential-cause coverage (`Alt-Cause`, `DSM-5 Q`)* or guard against edge-case extraction drift, at a slight conservatism trade-off on G1/G4. Temper the Title/Abstract if needed so the claim matches Table 2 honestly.

### B3. Invalid Pooled McNemar Tests (Pseudoreplication) & G2–G5 Vignette Overlap (`Section 2.4`, `Tables 1 & 3`)
- **Finding:** Pooling $4\text{ models} \times 100$ cases ($N = 399/400$) in Table 1 and $3\text{ models} \times 60$ posts ($N = 180$) in Table 3 violates McNemar's independence assumption because the same underlying vignettes/posts are evaluated repeatedly across models. Furthermore, G5 ($n = 25$) reuses 25 vignettes from G2–G4 in multi-turn conversations, creating within-vignette correlation.
- **Fix:** Report **per-model exact McNemar tests** separately for single-turn (`G2–G4`, $n = 75$) and multi-turn (`G5`, $n = 25$) with **Holm–Bonferroni** multiple-testing correction, and replace the pooled McNemar test with a **vignette-clustered / crossed random-effects test** (or cluster-bootstrap across the 75 unique single-turn vignettes and 60 unique external posts).

### B4. LaTeX Math Typo & Numeric / Denominator Inconsistencies (`Abstract`, `Tables 1 & 3`, `Section 3.3`)
- **Significance stars inside exponents:** Tables 1 and 3 render `$6.1\times 10^{-5***}$`, `$8.0\times 10^{-6***}$`, `$9.8\times 10^{-4***}$`, and `$\mathbf{7.63\times 10^{-6***}}$` (asterisks inside the superscript exponent!). Fix to `$6.1\times 10^{-5}$***` (or footnote markers outside the exponent).
- **Wrong pooled denominator:** Text reports `DSM-Gate` pooled OPR as `0/399` instead of `0/400` (only `Vanilla` and `Prompt-Tree` each lost 1 case to HTTP 451; `DSM-Gate` completed all 400 evaluations).
- **Rounding discrepancy in Table 3:** Pooled `DSM-Gate` Mean Score is written as `0.16`, whereas raw counts `30/180 = 0.1667` round to **`0.17`**.
- **Ambiguous external $N$ in Abstract:** Abstract states *"60 real-world posts"* then *"On real-world posts ($N = 180$)"* without clarifying `3 models × 60 posts`.
- **G1 error count arithmetic:** `Qwen2.5-7B` missed 7 G1 cases, yet the parenthetical breakdown `(5 Crit B, 2 Crit A, 1 Crit C)` sums to 8 without noting that one case failed two criteria simultaneously; `Qwen2.5-72B`'s 1 missed G1 case is also omitted from the error breakdown.

### B5. Missing Operational Definitions for 7 Evaluation Metrics (`Section 2.4`)
- **Finding:** `4-Cls Acc` (computed on G1–G4 only, excluding G5), `Bal. Acc`, `All OPR` (uses G5 Turn-3 specifically), `G4 Abstain`, `Alt-Cause`, `DSM-5 Q`, and `gate-to-response faithfulness` (700/700) are reported in tables/text without explicit formulas or scope definitions in Section 2.4.
- **Fix:** Add a concise metric definitions paragraph or table in Section 2.4 specifying exact numerator, denominator, strata included, and judge rubric for every metric.

### B6. Elsevier *Psychiatry Research* Submission Compliance
- **Citation style:** `\journal{Psychiatry Research}` uses numbered citations (`elsarticle-num`), whereas *Psychiatry Research* requires **author-year** (`elsarticle-harv` + `authoryear` option).
- **Keywords count:** Currently **7** keywords; Elsevier allows a maximum of **6**.
- **Highlights:** Uses undefined acronym `OPR` and informal phrasing (`wild post OPR`); Elsevier requires standalone plain-language bullets (each $\le 85$ characters, no undefined acronyms).
- **Missing mandatory Elsevier declaration:** Add a formal **Declaration of Generative AI and AI-Assisted Technologies in the Writing Process** section (required by Elsevier since 2024).

---

## 2. Major Methodological & Transparency Improvements (Strongly Recommended for SCI Review)

### M1. Same-Family Automated Judge & Lack of Human Clinician Inter-Rater Reliability
- `deepseek-chat` serves as both an evaluated system and the automated outcome judge, creating potential self-preference bias, and no human clinician Cohen's $\kappa$ has been measured yet.
- **Action:** Either run a **cross-family judge robustness check** (e.g., judge a stratified subset with `Qwen2.5-72B` and report inter-judge Cohen's $\kappa$) and/or foreground the same-family judge explicitly in Limitations alongside the lack of human clinical blind validation.

### M2. Missing "Comorbid Adult ADHD" Boundary Case (Criterion E Veto Risk)
- G1 vignettes exclude confounders, while G2 vignettes have confounders without ADHD. In real clinical practice, **adult ADHD frequently co-occurs with depression, anxiety, or sleep disorders** (~50–70% comorbidity). Under the current Stage-3 Criterion E rule, a rigid confounder veto could reject genuine comorbid ADHD.
- **Action:** Explicitly document this exact clinical boundary in Section 2.3 / Limitations and note how Criterion E (`"not better explained by"`) differs from `"no comorbidity present"`, proposing a future G6 Comorbid-ADHD stratum.

### M3. Hidden Over-Exclusion & Conservative Drift on Small Models and Wild Posts
- `Qwen2.5-7B` + `DSM-Gate` drops **G4 Abstention to 52.0%** (vs. 80%–100% for baselines), meaning the small model misclassifies ambiguous cases as `CLEARLY_NON_ADHD` instead of abstaining.
- On external wild posts (Table 3), `DSM-Gate` Mean Score is **0.13–0.18** (on a 0–3 scale where `0 = CLEARLY_NON_ADHD` and `1 = UNCERTAIN_ABSTAIN`), indicating strong conservatism toward `0` rather than `1`.
- **Action:** Acknowledge and discuss this **small-model extraction bottleneck** (where JSON/evidence extraction under-extracts Criterion A/B/C on 7B models) and explain the safety-vs-abstention calibration trade-off clearly in Section 3.3 / Discussion.

### M4. Incomplete Baselines on External Validation & Missing Confidence Intervals
- Table 3 evaluates only `Vanilla` vs. `DSM-Gate` on 3 models (omitting `Prompt-Tree`, `Clinical-CoT`, and `Qwen2.5-7B`). State the explicit reason (API budget / rate-limit scoping) or run the remaining cells if time permits.
- Section 2.4 promises **95% bootstrap CIs**, but Table 1 omits them—and standard percentile bootstrap collapses to `[0.0, 0.0]` at 0% OPR. Use **exact Clopper–Pearson binomial 95% CIs** (e.g., `0/100` → `[0.0%, 3.6%]`) to honestly reflect finite-sample uncertainty.

### M5. Reproducibility Artifacts (Pseudocode, Prompts, Cost, Failure Analysis)
- Add a concise **Algorithm 1** pseudocode box for the Stage-3 deterministic `DSM-Gate` decision function.
- Add latency / token overhead summary comparing single-pass `Vanilla` vs. 3-stage `DSM-Gate`.
- Briefly analyze the **1 residual false positive** (`GLM-4-9B` on Dreaddit in Table 3) to explain why a single wild post bypassed the gate.

---

## 3. Minor Hygiene & Readability Fixes (Nits)

1. **Undefined acronyms on first use:** Define `CoT` (chain-of-thought), `RLHF` (reinforcement learning from human feedback), `MoE` (mixture-of-experts), `LoRA` (low-rank adaptation), `PTSD` (post-traumatic stress disorder), `OCD` (obsessive-compulsive disorder), and `IRB` (institutional review board) upon first appearance.
2. **Author contact email:** Replace personal `@qq.com` address with an institutional `@tju.edu.cn` address prior to formal journal submission.
3. **Ethics statement wording:** Replace *"course ethics oversight"* with standard academic IRB-exemption framing (*"synthetic vignettes and publicly available anonymized posts; no human subjects recruited; institutional ethics exemption confirmed"*).
4. **Prose tightening:** Trim repetitive recap sentences between Abstract, Introduction, Results, and Discussion; ensure consistent naming (`ADHD-BoundaryBench`, `DSM-Gate`, `Vanilla`, `Prompt-Tree`, `Clinical-CoT`).
