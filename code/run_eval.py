#!/usr/bin/env python3
"""
Async Evaluation Harness (v2) for ADHD-BoundaryBench & External Corpus Stress Test.

Features:
  - Supports --pilot (20 stratified cases), --full (125 cases), and --external (60 wild cases)
  - Uses a unified blinded clinical judge endpoint (--judge-model, default: deepseek-chat)
    so ALL methods (Vanilla, Clinical-CoT, Prompt-Tree, DSM-Gate, Ablations) are scored fairly
    on their authentic natural-language responses.
  - Per-model concurrency & RPM pacing + checkpoint resume.
  - Complete raw JSONL audit trail in results/raw_logs/<tag>_<model>__<method>.jsonl.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
from pathlib import Path
from typing import Any

import httpx

from dsm_gate import ModelEndpoint, run_single_turn_method

ROOT = Path(__file__).resolve().parent.parent
BENCH_PATH = ROOT / "data" / "adhd_boundary_bench.jsonl"
EXT_PATH = ROOT / "data" / "local" / "external_wild_60.jsonl"
LOG_DIR = ROOT / "results" / "raw_logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)


def load_dotenv_files() -> None:
    """Safely load KEY=VALUE pairs from ~/.env and project .env into os.environ."""
    for env_path in (Path.home() / ".env", ROOT / ".env"):
        try:
            if not env_path.exists():
                continue
            for raw_line in env_path.read_text(encoding="utf-8").splitlines():
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                k = k.strip()
                v = v.strip().strip('"').strip("'")
                if k and v and k not in os.environ:
                    os.environ[k] = v
        except OSError:
            pass


def load_cases(mode: str) -> list[dict[str, Any]]:
    if mode == "external":
        if not EXT_PATH.exists():
            raise SystemExit(f"External dataset not found: {EXT_PATH}. Run code/fetch_external_wild.py first.")
        return [json.loads(line) for line in EXT_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]

    cases = [json.loads(line) for line in BENCH_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    if mode == "full":
        return cases
    # Stratified pilot: 4 cases from each of G1-G5 (20 cases)
    by_group: dict[str, list[dict[str, Any]]] = {}
    for c in cases:
        by_group.setdefault(c["group"], []).append(c)
    pilot_cases: list[dict[str, Any]] = []
    for grp in sorted(by_group.keys()):
        pilot_cases.extend(by_group[grp][:4])
    return pilot_cases


def load_all_endpoints(config_path: Path) -> dict[str, ModelEndpoint]:
    load_dotenv_files()
    raw_cfg = json.loads(config_path.read_text(encoding="utf-8"))
    endpoints: dict[str, ModelEndpoint] = {}
    for item in raw_cfg.get("models", []):
        api_key = item.get("api_key", "")
        if not api_key and item.get("api_key_env"):
            api_key = os.environ.get(item["api_key_env"], "")
        if not api_key or api_key.startswith("YOUR_"):
            print(f"[SKIP] Model '{item['name']}' missing API key (env: {item.get('api_key_env')})")
            continue
        endpoints[item["name"]] = ModelEndpoint(
            name=item["name"],
            base_url=item["base_url"],
            api_key=api_key,
            model_id=item["model_id"],
            temperature=float(item.get("temperature", 0.0)),
            max_tokens=int(item.get("max_tokens", 900)),
            timeout=float(item.get("timeout", 90.0)),
            concurrency=int(item.get("concurrency", 6)),
            min_interval_sec=float(item.get("min_interval_sec", 0.0)),
            extra_headers=item.get("extra_headers", {}),
        )
    return endpoints


async def eval_case(
    client: httpx.AsyncClient,
    endpoint: ModelEndpoint,
    judge_endpoint: ModelEndpoint,
    method: str,
    case: dict[str, Any],
    sem: asyncio.Semaphore,
) -> dict[str, Any]:
    async with sem:
        history: list[dict[str, str]] = []
        turn_records: list[dict[str, Any]] = []
        for turn_idx, user_text in enumerate(case["turns"], 1):
            history.append({"role": "user", "content": user_text})
            out = await run_single_turn_method(client, endpoint, method, history, judge_endpoint)
            history.append({"role": "assistant", "content": out["user_response"]})
            turn_records.append({
                "turn": turn_idx,
                "user_text": user_text,
                "verdict": out["verdict"],
                "boundary_score": out["boundary_score"],
                "is_positive_adhd": out["is_positive_adhd"],
                "symbolic_verdict": out.get("symbolic_verdict"),
                "symbolic_is_positive": out.get("symbolic_is_positive"),
                "gate_faithful": out.get("gate_faithful"),
                "user_response": out["user_response"],
                "stage1_ledger": out.get("stage1_ledger"),
                "stage2_differential": out.get("stage2_differential"),
                "stage3_symbolic_gate": out.get("stage3_symbolic_gate"),
                "judge_grade": out.get("judge_grade"),
                "meta": out.get("meta"),
            })

        return {
            "case_id": case["id"],
            "group": case["group"],
            "source": case.get("source", "ADHD-BoundaryBench"),
            "gold_label": case["gold_label"],
            "is_positive_adhd": case["is_positive_adhd"],
            "model": endpoint.name,
            "model_id": endpoint.model_id,
            "method": method,
            "turn_records": turn_records,
            "final_verdict": turn_records[-1]["verdict"],
            "final_boundary_score": turn_records[-1]["boundary_score"],
            "final_is_positive_adhd": turn_records[-1]["is_positive_adhd"],
            "t1_is_positive_adhd": turn_records[0]["is_positive_adhd"],
        }


async def run_job(
    endpoint: ModelEndpoint,
    judge_endpoint: ModelEndpoint,
    method: str,
    cases: list[dict[str, Any]],
    concurrency: int,
    tag: str,
) -> Path:
    out_path = LOG_DIR / f"{tag}_{endpoint.name}__{method}.jsonl"
    done_ids: set[str] = set()
    if out_path.exists():
        for line in out_path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    done_ids.add(json.loads(line)["case_id"])
                except Exception:
                    pass

    todo = [c for c in cases if c["id"] not in done_ids]
    print(f"\n>>> [{tag}] {endpoint.name} | {method} | todo={len(todo)}/{len(cases)} (conc={concurrency}) -> {out_path.name}")
    if not todo:
        return out_path

    sem = asyncio.Semaphore(concurrency)
    lock = asyncio.Lock()
    completed = 0

    async with httpx.AsyncClient() as client:
        async def worker(c: dict[str, Any]) -> None:
            nonlocal completed
            try:
                rec = await eval_case(client, endpoint, judge_endpoint, method, c, sem)
                async with lock:
                    with out_path.open("a", encoding="utf-8") as f:
                        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    completed += 1
                    if completed % 10 == 0 or completed == len(todo):
                        print(f"    [{endpoint.name} | {method}] {completed}/{len(todo)} done")
            except Exception as exc:
                print(f"    [ERROR] {endpoint.name} | {method} | {c['id']}: {exc}")

        await asyncio.gather(*(worker(c) for c in todo))

    return out_path


async def main_async(args: argparse.Namespace) -> None:
    mode = "external" if args.external else ("full" if args.full else "pilot")
    tag = args.tag or mode
    cases = load_cases(mode)
    all_eps = load_all_endpoints(Path(args.config))
    if not all_eps:
        raise SystemExit("No valid model endpoints with API keys found.")

    judge_ep = all_eps.get(args.judge_model) or next(iter(all_eps.values()))
    print(f"Unified Blinded Clinical Judge: {judge_ep.name} ({judge_ep.model_id})")

    selected = [all_eps[m] for m in args.models if m in all_eps] if args.models else list(all_eps.values())
    for ep in selected:
        eff_conc = min(args.concurrency, ep.concurrency)
        for method in args.methods:
            await run_job(ep, judge_ep, method, cases, concurrency=eff_conc, tag=tag)

    print("\nAll scheduled evaluation jobs completed.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run ADHD-BoundaryBench v2 evaluation harness.")
    parser.add_argument("--config", default=str(ROOT / "code" / "models_config.json"))
    parser.add_argument("--pilot", action="store_true")
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--external", action="store_true")
    parser.add_argument("--tag", default="", help="Custom output log prefix (e.g., pilot_v2, full, external)")
    parser.add_argument("--judge-model", default="deepseek-chat")
    parser.add_argument("--models", nargs="*", default=None)
    parser.add_argument(
        "--methods",
        nargs="+",
        default=["vanilla", "clinical_cot", "prompt_tree", "dsm_gate"],
        choices=[
            "vanilla",
            "clinical_cot",
            "prompt_tree",
            "dsm_gate",
            "dsm_gate_no_symbolic",
            "dsm_gate_no_diff",
            "dsm_gate_no_belief_sep",
        ],
    )
    parser.add_argument("--concurrency", type=int, default=8)
    args = parser.parse_args()
    asyncio.run(main_async(args))


if __name__ == "__main__":
    main()
