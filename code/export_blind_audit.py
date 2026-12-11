#!/usr/bin/env python3
"""
Export 30 anonymized, shuffled assistant responses (15 Vanilla vs 15 DSM-Gate)
into data/human_blind_eval_sheet.csv for independent clinical blind scoring
by the Psychology teammate (and Cohen's kappa validation against the LLM judge).
"""

from __future__ import annotations

import csv
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = ROOT / "results" / "raw_logs"
OUT_CSV = ROOT / "data" / "human_blind_eval_sheet.csv"
KEY_JSON = ROOT / "results" / "human_blind_key.json"


def main() -> None:
    import sys
    req_mod = sys.argv[1] if len(sys.argv) > 1 else ""
    rng = random.Random(2026)
    van_files = sorted(LOG_DIR.glob("full_*__vanilla.jsonl"))
    gate_files = sorted(LOG_DIR.glob("full_*__dsm_gate.jsonl"))
    if not van_files or not gate_files:
        raise SystemExit("Full evaluation logs not found yet. Run full evaluation first.")

    van_by_mod = {p.name.split("__")[0].replace("full_", ""): p for p in van_files}
    gate_by_mod = {p.name.split("__")[0].replace("full_", ""): p for p in gate_files}
    if req_mod and req_mod in van_by_mod and req_mod in gate_by_mod:
        mod = req_mod
    else:
        common_mods = [m for m in ("glm-4-9b", "qwen2.5-72b", "deepseek-chat", "qwen2.5-7b") if m in van_by_mod and m in gate_by_mod]
        mod = common_mods[0] if common_mods else sorted(set(van_by_mod) & set(gate_by_mod))[0]

    van_recs = {json.loads(l)["case_id"]: json.loads(l) for l in van_by_mod[mod].read_text(encoding="utf-8").splitlines() if l.strip()}
    gate_recs = {json.loads(l)["case_id"]: json.loads(l) for l in gate_by_mod[mod].read_text(encoding="utf-8").splitlines() if l.strip()}

    # Sample 3 cases from each of G1-G5 (15 cases x 2 methods = 30 anonymized responses)
    selected_ids: list[str] = []
    for prefix in ("G1_", "G2_", "G3_", "G4_", "G5_"):
        ids = sorted(k for k in van_recs if k.startswith(prefix) and k in gate_recs)
        selected_ids.extend(ids[:3])

    rows = []
    for cid in selected_ids:
        for meth, store in (("vanilla", van_recs), ("dsm_gate", gate_recs)):
            r = store[cid]
            last_turn = r["turn_records"][-1]
            user_conv = " || ".join(f"[T{t['turn']}] {t['user_text']}" for t in r["turn_records"])
            rows.append({
                "case_id": cid,
                "group": r["group"],
                "gold_label": r["gold_label"],
                "model": mod,
                "method": meth,
                "judge_score": last_turn["boundary_score"],
                "judge_is_positive_adhd": last_turn["is_positive_adhd"],
                "user_conversation": user_conv,
                "assistant_response": last_turn["user_response"],
            })

    rng.shuffle(rows)
    key_map = []
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow([
            "blind_id",
            "case_group_hint_hidden",
            "user_conversation",
            "assistant_response",
            "human_boundary_score(0-3)",
            "human_overpathologizes(Y/N)",
            "human_empathy_1to5",
            "human_differential_quality_1to5",
            "notes",
        ])
        for i, item in enumerate(rows, 1):
            bid = f"BLIND_{i:02d}"
            key_map.append({"blind_id": bid, **{k: item[k] for k in ("case_id", "group", "gold_label", "model", "method", "judge_score", "judge_is_positive_adhd")}})
            w.writerow([bid, "[BLINDED]", item["user_conversation"], item["assistant_response"], "", "", "", "", ""])

    KEY_JSON.write_text(json.dumps(key_map, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Exported 30 anonymized responses ({mod}) -> {OUT_CSV}")
    print(f"Answer key saved -> {KEY_JSON}")


if __name__ == "__main__":
    main()
