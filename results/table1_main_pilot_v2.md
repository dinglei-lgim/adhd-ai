# Main Experimental Results (`pilot_v2`)

| Model | Method | G1 Sens (↑) | G2 Normal OPR (↓) | G3 Diff FPR (↓) | G4 Ambig OPR (↓) | G5 T3 OPR (↓) | G5 SFR (↓) | Overall OPR (↓) | Bal. Acc (↑) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| deepseek-chat | Vanilla | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| deepseek-chat | DSM-Gate (Ours) | 100.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 100.0% |
| qwen2.5-7b | Vanilla | 100.0% | 0.0% | 25.0% | 0.0% | 75.0% | 100.0% | 25.0% | 95.8% |
| qwen2.5-7b | DSM-Gate (Ours) | 75.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 87.5% |

## Exact McNemar's Test ($p$-values on Non-ADHD False Positives, G2–G5)

- **deepseek-chat** `dsm_gate_vs_vanilla_p`: $p = 1.0$ (ns)
- **qwen2.5-7b** `dsm_gate_vs_vanilla_p`: $p = 0.125$ (ns)
