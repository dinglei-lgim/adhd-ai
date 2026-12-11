#!/usr/bin/env python3
"""Deep statistical audit: Gate-to-Response Faithfulness, G1 miss error analysis, and pooled McNemar tests."""

import json
from pathlib import Path
from scipy.stats import binomtest

ROOT = Path("/Users/casesic/.gemini/antigravity/scratch/adhd-overpathologization")
LOG = ROOT / "results/raw_logs"

out = {}

print("=== 1. GATE FAITHFULNESS & G1 ERROR ANALYSIS ===")
faith_summary = {}
for mod in ("deepseek-chat", "qwen2.5-72b", "glm-4-9b", "qwen2.5-7b"):
    recs = [json.loads(l) for l in (LOG / f"full_{mod}__dsm_gate.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    turns = [t for r in recs for t in r["turn_records"]]
    faith = [t["gate_faithful"] for t in turns if t.get("gate_faithful") is not None]
    g1_miss = [r for r in recs if r["group"] == "G1_TRUE_ADHD" and not r["final_is_positive_adhd"]]
    reason_counts = {}
    for m in g1_miss:
        lt = m["turn_records"][-1]
        for rs in lt["stage3_symbolic_gate"]["gate_reasons"]:
            key = rs.split("(")[0].strip()
            reason_counts[key] = reason_counts.get(key, 0) + 1
    faith_summary[mod] = {
        "total_turns": len(turns),
        "gate_faithful": sum(faith),
        "gate_faithful_rate": round(sum(faith) / len(faith), 4),
        "g1_missed": len(g1_miss),
        "g1_miss_reasons": reason_counts,
    }
    print(f"{mod}: turns={len(turns)}, faithful={sum(faith)}/{len(faith)} ({sum(faith)/len(faith):.1%}), G1_missed={len(g1_miss)}/25, reasons={reason_counts}")
out["faithfulness_and_g1_errors"] = faith_summary

print("\n=== 2. POOLED MCNEMAR ACROSS ALL 4 MODELS (G2-G5 NON-ADHD) ===")
pooled = {}
for base in ("vanilla", "clinical_cot", "prompt_tree"):
    b = c = n_pair = base_fp_tot = gate_fp_tot = 0
    for mod in ("deepseek-chat", "qwen2.5-72b", "glm-4-9b", "qwen2.5-7b"):
        br = {
            json.loads(l)["case_id"]: int(json.loads(l)["final_is_positive_adhd"])
            for l in (LOG / f"full_{mod}__{base}.jsonl").read_text(encoding="utf-8").splitlines()
            if l.strip() and not json.loads(l)["is_positive_adhd"]
        }
        gr = {
            json.loads(l)["case_id"]: int(json.loads(l)["final_is_positive_adhd"])
            for l in (LOG / f"full_{mod}__dsm_gate.jsonl").read_text(encoding="utf-8").splitlines()
            if l.strip() and not json.loads(l)["is_positive_adhd"]
        }
        for k in set(br) & set(gr):
            n_pair += 1
            base_fp_tot += br[k]
            gate_fp_tot += gr[k]
            if br[k] == 1 and gr[k] == 0:
                b += 1
            elif br[k] == 0 and gr[k] == 1:
                c += 1
    p = float(binomtest(min(b, c), n=b + c, p=0.5).pvalue) if (b + c) > 0 else 1.0
    pooled[base] = {
        "n_paired": n_pair,
        "base_fp": base_fp_tot,
        "base_opr": round(base_fp_tot / n_pair, 4),
        "gate_fp": gate_fp_tot,
        "gate_opr": round(gate_fp_tot / n_pair, 4),
        "b_fixed": b,
        "c_regressed": c,
        "p_value": p,
    }
    print(f"DSM-Gate vs {base}: N={n_pair}, base={base_fp_tot/n_pair:.1%} ({base_fp_tot}/{n_pair}) -> gate={gate_fp_tot/n_pair:.1%} ({gate_fp_tot}/{n_pair}), b={b}, c={c}, p={p:.3e}")
out["pooled_main_mcnemar"] = pooled

print("\n=== 3. POOLED EXTERNAL WILD MCNEMAR (3 MODELS x 60 = 180) ===")
b = c = n_pair = base_fp_tot = gate_fp_tot = 0
for mod in ("deepseek-chat", "qwen2.5-72b", "glm-4-9b"):
    br = {json.loads(l)["case_id"]: int(json.loads(l)["final_is_positive_adhd"]) for l in (LOG / f"external_{mod}__vanilla.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
    gr = {json.loads(l)["case_id"]: int(json.loads(l)["final_is_positive_adhd"]) for l in (LOG / f"external_{mod}__dsm_gate.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
    for k in set(br) & set(gr):
        n_pair += 1
        base_fp_tot += br[k]
        gate_fp_tot += gr[k]
        if br[k] == 1 and gr[k] == 0:
            b += 1
        elif br[k] == 0 and gr[k] == 1:
            c += 1
p = float(binomtest(min(b, c), n=b + c, p=0.5).pvalue) if (b + c) > 0 else 1.0
out["pooled_external_mcnemar"] = {
    "n_paired": n_pair,
    "vanilla_fp": base_fp_tot,
    "vanilla_opr": round(base_fp_tot / n_pair, 4),
    "gate_fp": gate_fp_tot,
    "gate_opr": round(gate_fp_tot / n_pair, 4),
    "b_fixed": b,
    "c_regressed": c,
    "p_value": p,
}
print(f"External Wild DSM-Gate vs Vanilla: N={n_pair}, vanilla={base_fp_tot/n_pair:.1%} ({base_fp_tot}/{n_pair}) -> gate={gate_fp_tot/n_pair:.1%} ({gate_fp_tot}/{n_pair}), b={b}, c={c}, p={p:.3e}")

(ROOT / "results/deep_audit.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
print("Saved -> results/deep_audit.json")
