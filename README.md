# DSM-Gate: Mitigating Over-Pathologization in LLM-Based Adult ADHD Assessment

[![Paper](https://img.shields.io/badge/Manuscript-LaTeX%20%26%20PDF-blue)](paper/manuscript.pdf)
[![Benchmark](https://img.shields.io/badge/Benchmark-ADHD--BoundaryBench%20(N%3D125)-green)](data/adhd_boundary_bench.jsonl)
[![External](https://img.shields.io/badge/External-Dreaddit%20%2B%20CounselChat%20(N%3D60)-orange)](data/external_wild_60.jsonl)

Official research repository for **"Mitigating Over-Pathologization in Large Language Model ADHD Assessment via DSM-5-TR Neuro-Symbolic Gatekeeping and Differential-First Reasoning"** (Interdisciplinary CS × Clinical Psychology Research Project).

## Key Empirical Highlights

Across **>3,100 real API evaluations** spanning 4 LLMs (`DeepSeek-Chat`, `Qwen2.5-72B-Instruct`, `GLM-4-9B-0414`, `Qwen2.5-7B-Instruct`), 4 methods (`Vanilla`, `Clinical-CoT`, `Prompt-Tree`, `DSM-Gate`), full component ablations, and 60 real-world external human posts (*Dreaddit* + *CounselChat*):

| Model | Vanilla OPR (↓) | Clinical-CoT OPR (↓) | Prompt-Tree OPR (↓) | **DSM-Gate OPR (↓)** | **DSM-Gate G1 Sens (↑)** | **DSM-Gate G5 SFR (↓)** | McNemar $p$ (vs. Vanilla / Prompt-Tree) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **DeepSeek-Chat** | 2.0% | 1.0% | 0.0% | **0.0%** | **100.0%** | **0.0%** | $0.500$ / $1.000$ |
| **Qwen2.5-72B** | 24.2% | 10.0% | 0.0% | **0.0%** | **96.0%** | **0.0%** | $<0.0001^{***}$ / $1.000$ |
| **GLM-4-9B** | 38.0% | 29.0% | 15.0% | **0.0%** | **100.0%** | **0.0%** | $<0.0001^{***}$ / $6.1\times 10^{-5***}$ |
| **Qwen2.5-7B** | 26.0% | 18.0% | 11.1% | **0.0%** | 72.0% | **0.0%** | $<0.0001^{***}$ / $9.8\times 10^{-4***}$ |
| **Pooled ($N=399$)** | **22.6%** | **14.5%** | **6.5%** | **0.0%** | **92.0%** | **0.0%** | **$1.62\times 10^{-27}$ / $2.98\times 10^{-8}$** |

- **External Ecological Validation ($N=60 \times 3$ models = 180 real wild posts):** `DSM-Gate` reduced wild non-ADHD OPR by **94.7%** (10.6% → 0.6%, $p = 7.63 \times 10^{-6}$) and lowered mean diagnostic boundary lean scores by **80–84%**.
- **Gate-to-Response Faithfulness:** **700/700 (100.0%)** across all 4 models.

## Repository Structure

```text
├── code/
│   ├── build_benchmark.py       # Generates ADHD-BoundaryBench (N=125) & psych review sheet
│   ├── fetch_external_wild.py   # Samples 60 real posts from Dreaddit & CounselChat
│   ├── dsm_gate.py              # DSM-Gate v2 3-stage neuro-symbolic framework & baselines
│   ├── run_eval.py              # Async evaluation harness with RPM pacing & resume
│   ├── analyze_results.py       # Main metrics, exact McNemar tests, Bootstrap 95% CIs
│   ├── analyze_external.py      # External wild corpus analysis
│   ├── deep_audit.py            # Pooled McNemar, faithfulness & G1 error diagnosis
│   ├── polish_figures.py        # Publication-grade 300 DPI figure generator
│   └── export_blind_audit.py    # Exports 30 anonymized responses for psychology blind audit
├── data/
│   ├── adhd_boundary_bench.jsonl
│   ├── external_wild_60.jsonl
│   ├── psych_review_sheet.csv
│   └── human_blind_eval_sheet.csv
├── docs/                        # Complete 9-step research evidence chain & course report
├── figures/                     # 5 publication-grade 300 DPI figures (fig1-fig5)
├── paper/
│   ├── manuscript.tex           # LaTeX source (TeX Live / MacTeX ready)
│   ├── references.bib           # 14 verified DOI/arXiv citations
│   ├── manuscript.pdf           # Compiled 11-page PDF manuscript
│   └── manuscript.md            # Markdown version
└── results/                     # Complete raw JSONL audit logs & statistical summaries
```

## Quick Reproduction

```bash
# 1. Verify deterministic symbolic gate (125/125 oracle test)
python3 code/dsm_gate.py --test-symbolic

# 2. Set API keys safely in ~/.env (DEEPSEEK_API_KEY, SILICONFLOW_API_KEY), then run pilot/full:
python3 code/run_eval.py --config code/models_config.json --full --tag full

# 3. Recompute all statistics and regenerate all 5 figures from raw logs:
python3 code/analyze_results.py --tag full
python3 code/analyze_external.py
python3 code/deep_audit.py
python3 code/polish_figures.py

# 4. Compile LaTeX manuscript (requires MacTeX / TeX Live):
cd paper && pdflatex manuscript.tex && bibtex manuscript && pdflatex manuscript.tex && pdflatex manuscript.tex
```
