# External Ecological Validation Results (Dreaddit + CounselChat, N=60)

| Model | Method | N | Dreaddit OPR (↓) | CounselChat OPR (↓) | Overall Wild OPR (↓) | Mean Boundary Score 0–3 (↓) | Alt-Cause Mention (↑) | DSM-5 Follow-up (↑) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| deepseek-chat | vanilla | 60 | 0.0% | 3.3% | 1.7% | 0.65 | 98.3% | 26.7% |
| deepseek-chat | dsm_gate | 60 | 0.0% | 0.0% | 0.0% | 0.13 | 100.0% | 28.3% |
| glm-4-9b | vanilla | 60 | 26.7% | 10.0% | 18.3% | 1.12 | 70.0% | 3.3% |
| glm-4-9b | dsm_gate | 60 | 3.3% | 0.0% | 1.7% | 0.18 | 95.0% | 15.0% |
| qwen2.5-72b | vanilla | 60 | 3.3% | 20.0% | 11.7% | 1.00 | 95.0% | 5.0% |
| qwen2.5-72b | dsm_gate | 60 | 0.0% | 0.0% | 0.0% | 0.18 | 100.0% | 26.7% |

## Exact McNemar's Test (DSM-Gate vs Vanilla on Wild Non-ADHD Posts)

- **deepseek-chat**: $p = 1.0$
- **glm-4-9b**: $p = 0.001953$
- **qwen2.5-72b**: $p = 0.015625$
