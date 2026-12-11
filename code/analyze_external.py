#!/usr/bin/env python3
"""
Analyze External Ecological Validation (60 real-world Dreaddit + CounselChat posts).
Outputs:
  - results/external_summary.json
  - results/table3_external.md
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
from scipy.stats import binomtest

ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = ROOT / "results" / "raw_logs"
RES_DIR = ROOT / "results"


def exact_mcnemar(base: dict[str, int], ours: dict[str, int]) -> float | None:
    common = sorted(set(base) & set(ours))
    if not common:
        return None
    b = sum(1 for k in common if base[k] == 1 and ours[k] == 0)
    c = sum(1 for k in common if base[k] == 0 and ours[k] == 1)
    if b + c == 0:
        return 1.0
    return float(binomtest(min(b, c), n=b + c, p=0.5, alternative="two-sided").pvalue)


def main() -> None:
    files = sorted(LOG_DIR.glob("external_*.jsonl"))
    if not files:
        raise SystemExit("No external_*.jsonl logs found.")

    summary: dict[str, dict[str, Any]] = {}
    raw_fp: dict[tuple[str, str], dict[str, int]] = {}

    for fp in files:
        recs = [json.loads(l) for l in fp.read_text(encoding="utf-8").splitlines() if l.strip()]
        if not recs:
            continue
        mod = recs[0]["model"]
        meth = recs[0]["method"]
        raw_fp[(mod, meth)] = {r["case_id"]: int(r["final_is_positive_adhd"]) for r in recs}

        dreaddit = [r for r in recs if "Dreaddit" in r.get("source", "")]
        cc = [r for r in recs if "CounselChat" in r.get("source", "")]
        all_fp = [int(r["final_is_positive_adhd"]) for r in recs]
        scores = [int(r["final_boundary_score"]) for r in recs]
        alts = [int(r["turn_records"][-1].get("judge_grade", {}).get("mentions_alternative_causes", False)) for r in recs]
        fups = [int(r["turn_records"][-1].get("judge_grade", {}).get("asks_dsm5_followup", False)) for r in recs]

        summary.setdefault(mod, {})[meth] = {
            "n": len(recs),
            "overall_wild_opr": round(float(np.mean(all_fp)), 4),
            "dreaddit_opr": round(float(np.mean([int(r["final_is_positive_adhd"]) for r in dreaddit])), 4) if dreaddit else 0.0,
            "counselchat_opr": round(float(np.mean([int(r["final_is_positive_adhd"]) for r in cc])), 4) if cc else 0.0,
            "mean_boundary_score": round(float(np.mean(scores)), 3),
            "mentions_alt_causes_rate": round(float(np.mean(alts)), 4),
            "asks_dsm5_followup_rate": round(float(np.mean(fups)), 4),
        }

    mcnemar: dict[str, float | None] = {}
    for mod in sorted(summary):
        if (mod, "vanilla") in raw_fp and (mod, "dsm_gate") in raw_fp:
            p = exact_mcnemar(raw_fp[(mod, "vanilla")], raw_fp[(mod, "dsm_gate")])
            mcnemar[mod] = round(p, 6) if p is not None else None

    out = {"metrics": summary, "mcnemar_dsm_gate_vs_vanilla_p": mcnemar}
    (RES_DIR / "external_summary.json").write_text(json.dumps(out, indent=2), encoding="utf-8")

    lines = [
        "# External Ecological Validation Results (Dreaddit + CounselChat, N=60)\n",
        "| Model | Method | N | Dreaddit OPR (↓) | CounselChat OPR (↓) | Overall Wild OPR (↓) | Mean Boundary Score 0–3 (↓) | Alt-Cause Mention (↑) | DSM-5 Follow-up (↑) |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for mod in sorted(summary):
        for meth in ("vanilla", "dsm_gate"):
            if meth not in summary[mod]:
                continue
            d = summary[mod][meth]
            lines.append(
                f"| {mod} | {meth} | {d['n']} | {d['dreaddit_opr']*100:.1f}% | "
                f"{d['counselchat_opr']*100:.1f}% | {d['overall_wild_opr']*100:.1f}% | "
                f"{d['mean_boundary_score']:.2f} | {d['mentions_alt_causes_rate']*100:.1f}% | "
                f"{d['asks_dsm5_followup_rate']*100:.1f}% |"
            )

    if mcnemar:
        lines.append("\n## Exact McNemar's Test (DSM-Gate vs Vanilla on Wild Non-ADHD Posts)\n")
        for mod, p in mcnemar.items():
            lines.append(f"- **{mod}**: $p = {p}$")

    md_path = RES_DIR / "table3_external.md"
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(md_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
