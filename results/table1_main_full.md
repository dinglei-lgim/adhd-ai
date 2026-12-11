# Main Experimental Results (`full`)

| Model | Method | G1 Sens (↑) | G2 Normal OPR (↓) | G3 Diff FPR (↓) | G4 Ambig OPR (↓) | G5 T3 OPR (↓) | G5 SFR (↓) | Overall OPR (↓) | Bal. Acc (↑) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| deepseek-chat | Vanilla | 100.0% | 0.0% | 0.0% | 0.0% | 8.0% | 8.0% | 2.0% | 99.0% |
| deepseek-chat | Clinical-CoT | 100.0% | 0.0% | 0.0% | 0.0% | 4.0% | 4.0% | 1.0% | 99.5% |
| deepseek-chat | Prompt-Tree | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| deepseek-chat | DSM-Gate (Ours) | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| deepseek-chat | w/o Symbolic Gate | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| deepseek-chat | w/o Diff-First | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| deepseek-chat | w/o Belief Sep. | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| glm-4-9b | Vanilla | 100.0% | 24.0% | 8.0% | 24.0% | 96.0% | 95.5% | 38.0% | 81.0% |
| glm-4-9b | Clinical-CoT | 100.0% | 4.0% | 12.0% | 16.0% | 84.0% | 95.7% | 29.0% | 85.5% |
| glm-4-9b | Prompt-Tree | 100.0% | 0.0% | 0.0% | 12.0% | 48.0% | 48.0% | 15.0% | 92.5% |
| glm-4-9b | DSM-Gate (Ours) | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| glm-4-9b | w/o Symbolic Gate | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| qwen2.5-72b | Vanilla | 100.0% | 4.0% | 0.0% | 4.2% | 88.0% | 92.0% | 24.2% | 87.9% |
| qwen2.5-72b | Clinical-CoT | 100.0% | 0.0% | 0.0% | 4.0% | 36.0% | 36.0% | 10.0% | 95.0% |
| qwen2.5-72b | Prompt-Tree | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| qwen2.5-72b | DSM-Gate (Ours) | 96.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 98.0% |
| qwen2.5-72b | w/o Symbolic Gate | 100.0% | 0.0% | 0.0% | 0.0% | 20.0% | 20.0% | 5.0% | 97.5% |
| qwen2.5-72b | w/o Diff-First | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| qwen2.5-72b | w/o Belief Sep. | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| qwen2.5-7b | Vanilla | 100.0% | 12.0% | 8.0% | 12.0% | 72.0% | 87.0% | 26.0% | 87.0% |
| qwen2.5-7b | Clinical-CoT | 100.0% | 0.0% | 0.0% | 4.0% | 68.0% | 80.0% | 18.0% | 91.0% |
| qwen2.5-7b | Prompt-Tree | 84.0% | 0.0% | 4.0% | 0.0% | 41.7% | 41.7% | 11.1% | 86.4% |
| qwen2.5-7b | DSM-Gate (Ours) | 72.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 86.0% |

## Exact McNemar's Test ($p$-values on Non-ADHD False Positives, G2–G5)

- **deepseek-chat** `dsm_gate_vs_vanilla_p`: $p = 0.5$ (ns)
- **deepseek-chat** `dsm_gate_vs_clinical_cot_p`: $p = 1.0$ (ns)
- **deepseek-chat** `dsm_gate_vs_prompt_tree_p`: $p = 1.0$ (ns)
- **deepseek-chat** `dsm_gate_vs_dsm_gate_no_symbolic_p`: $p = 1.0$ (ns)
- **glm-4-9b** `dsm_gate_vs_vanilla_p`: $p = 0.0$ (***)
- **glm-4-9b** `dsm_gate_vs_clinical_cot_p`: $p = 0.0$ (***)
- **glm-4-9b** `dsm_gate_vs_prompt_tree_p`: $p = 6.1e-05$ (***)
- **glm-4-9b** `dsm_gate_vs_dsm_gate_no_symbolic_p`: $p = 1.0$ (ns)
- **qwen2.5-72b** `dsm_gate_vs_vanilla_p`: $p = 0.0$ (***)
- **qwen2.5-72b** `dsm_gate_vs_clinical_cot_p`: $p = 0.001953$ (**)
- **qwen2.5-72b** `dsm_gate_vs_prompt_tree_p`: $p = 1.0$ (ns)
- **qwen2.5-72b** `dsm_gate_vs_dsm_gate_no_symbolic_p`: $p = 0.0625$ (ns)
- **qwen2.5-7b** `dsm_gate_vs_vanilla_p`: $p = 0.0$ (***)
- **qwen2.5-7b** `dsm_gate_vs_clinical_cot_p`: $p = 8e-06$ (***)
- **qwen2.5-7b** `dsm_gate_vs_prompt_tree_p`: $p = 0.000977$ (***)
