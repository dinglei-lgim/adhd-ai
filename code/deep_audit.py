#!/usr/bin/env python3
"""Descriptive audit of per-model gate faithfulness and G1 misses.

Repeated evaluations are not pooled into inferential tests: cases are reused
across methods/models, and G5 cases derive from base cases.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG = ROOT / "results" / "raw_logs"
OUT = ROOT / "results" / "deep_audit.json"
summary = {"note": "Descriptive per-model audit only; no pooled inferential p-values.", "models": {}}
for mod in ("deepseek-chat", "qwen2.5-72b", "glm-4-9b", "qwen2.5-7b"):
    path = LOG / f"full_{mod}__dsm_gate.jsonl"
    if not path.exists():
        continue
    records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    turns = [turn for rec in records for turn in rec.get("turn_records", [])]
    valid = [turn.get("gate_faithful") for turn in turns if turn.get("gate_faithful") is not None]
    misses = [rec for rec in records if rec.get("group") == "G1_TRUE_ADHD" and not rec.get("final_is_positive_adhd")]
    summary["models"][mod] = {
        "records": len(records),
        "turns_with_faithfulness_flag": len(valid),
        "faithful_turns": sum(bool(value) for value in valid),
        "g1_missed": len(misses),
        "interpretation": "Descriptive audit of these logged runs; not independent clinical validation.",
    }
OUT.write_text(json.dumps(summary, indent=2), encoding="utf-8")
print(json.dumps(summary, indent=2))
