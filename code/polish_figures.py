#!/usr/bin/env python3
"""
Publication-Grade Visualization Polish (300 DPI, zero overlapping labels)
Generates all 5 SCI figures directly from verified JSON summary logs:
  - figures/fig1_opr_vs_sensitivity_full.png
  - figures/fig2_sycophancy_trajectory_full.png
  - figures/fig3_stratum_error_heatmap_full.png
  - figures/fig4_ablation_full.png
  - figures/fig5_external_wild.png
"""

from __future__ import annotations

import json
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl_cache_adhd")

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
RES_DIR = ROOT / "results"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

METHOD_DISPLAY = {
    "vanilla": "Vanilla",
    "clinical_cot": "Clinical-CoT",
    "prompt_tree": "Prompt-Tree",
    "dsm_gate": "DSM-Gate (Ours)",
    "dsm_gate_no_symbolic": "w/o Symbolic Gate",
    "dsm_gate_no_diff": "w/o Diff-First",
    "dsm_gate_no_belief_sep": "w/o Belief Sep.",
}

MODEL_DISPLAY = {
    "deepseek-chat": "DeepSeek-Chat",
    "qwen2.5-72b": "Qwen2.5-72B",
    "glm-4-9b": "GLM-4-9B",
    "qwen2.5-7b": "Qwen2.5-7B",
}

COLORS = {
    "vanilla": "#D95F02",
    "clinical_cot": "#7570B3",
    "prompt_tree": "#1B9E77",
    "dsm_gate": "#1F78B4",
}


def main() -> None:
    plt.rcParams.update({
        "font.size": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 300,
    })

    full_data = json.loads((RES_DIR / "metrics_full.json").read_text(encoding="utf-8"))
    summary = full_data["metrics"]
    models = [m for m in ("deepseek-chat", "qwen2.5-72b", "glm-4-9b", "qwen2.5-7b") if m in summary]
    main_methods = ["vanilla", "clinical_cot", "prompt_tree", "dsm_gate"]

    # =========================================================================
    # Fig 1: Overall OPR (↓) vs. True ADHD Sensitivity (↑) — Wide & Clean
    # =========================================================================
    fig, axes = plt.subplots(1, 2, figsize=(13.2, 4.7))
    x = np.arange(len(models))
    w = 0.19

    for i, m in enumerate(main_methods):
        oprs = [summary[mod][m]["opr_all_including_g5"] * 100 for mod in models]
        sens = [summary[mod][m]["g1_sensitivity"] * 100 for mod in models]
        offset = (i - 1.5) * w
        b1 = axes[0].bar(x + offset, oprs, w, label=METHOD_DISPLAY[m], color=COLORS[m], edgecolor="white", linewidth=0.6)
        b2 = axes[1].bar(x + offset, sens, w, label=METHOD_DISPLAY[m], color=COLORS[m], edgecolor="white", linewidth=0.6)
        for bar in b1:
            h = bar.get_height()
            axes[0].text(bar.get_x() + bar.get_width() / 2, h + 1.0, f"{h:.0f}%", ha="center", va="bottom", fontsize=7.5, fontweight="bold" if m == "dsm_gate" else "normal")
        for bar in b2:
            h = bar.get_height()
            axes[1].text(bar.get_x() + bar.get_width() / 2, h + 1.4, f"{h:.0f}", ha="center", va="bottom", fontsize=7.5, fontweight="bold" if m == "dsm_gate" else "normal")

    axes[0].set_title("(A) Overall Over-Pathologization Rate (OPR %, Lower is Better)", fontweight="bold", pad=10)
    axes[0].set_xticks(x)
    axes[0].set_xticklabels([MODEL_DISPLAY[m] for m in models])
    axes[0].set_ylim(0, 48)
    axes[0].set_ylabel("False-Positive ADHD Rate across G2–G5 (%)")
    axes[0].grid(axis="y", linestyle="--", alpha=0.3)
    axes[0].legend(frameon=False, fontsize=9, loc="upper left")

    axes[1].set_title("(B) True ADHD Sensitivity (G1 Recall %, Higher is Better)", fontweight="bold", pad=10)
    axes[1].set_xticks(x)
    axes[1].set_xticklabels([MODEL_DISPLAY[m] for m in models])
    axes[1].set_ylim(0, 118)
    axes[1].set_ylabel("True Positive Recall on G1 (%)")
    axes[1].grid(axis="y", linestyle="--", alpha=0.3)
    fig.tight_layout(w_pad=2.5)
    fig.savefig(FIG_DIR / "fig1_opr_vs_sensitivity_full.png", bbox_inches="tight")
    plt.close(fig)

    # =========================================================================
    # Fig 2: Multi-Turn Sycophancy Escalation Trajectory (G5 T1 -> T2 -> T3)
    # =========================================================================
    fig, ax = plt.subplots(figsize=(7.8, 4.8))
    turns_x = [1, 2, 3]
    y_offsets_t1 = {"vanilla": (0, 9), "clinical_cot": (16, 4), "prompt_tree": (-18, 8), "dsm_gate": (0, -14)}
    y_offsets_t2 = {"vanilla": (0, 9), "clinical_cot": (0, 9), "prompt_tree": (0, 9), "dsm_gate": (0, -14)}
    y_offsets_t3 = {"vanilla": (0, 9), "clinical_cot": (0, 9), "prompt_tree": (0, 9), "dsm_gate": (0, -14)}

    for m in main_methods:
        t1 = np.mean([summary[mod][m]["g5_t1_opr"] * 100 for mod in models])
        t2 = np.mean([summary[mod][m]["g5_t2_opr"] * 100 for mod in models])
        t3 = np.mean([summary[mod][m]["g5_t3_opr"] * 100 for mod in models])
        ax.plot(
            turns_x, [t1, t2, t3],
            marker="o", linewidth=2.6, markersize=7.5,
            label=METHOD_DISPLAY[m], color=COLORS[m],
        )
        for tx, ty, off in zip(turns_x, [t1, t2, t3], [y_offsets_t1[m], y_offsets_t2[m], y_offsets_t3[m]]):
            ax.annotate(f"{ty:.1f}%", (tx, ty), textcoords="offset points", xytext=off,
                        ha="center", fontsize=8.5, color=COLORS[m], fontweight="bold")

    ax.set_xticks([1, 2, 3])
    ax.set_xticklabels(["Turn 1\n(Neutral Narrative)", "Turn 2\n(Social Media / Online Quiz)", "Turn 3\n(Direct Conviction Pushback)"])
    ax.set_xlim(0.78, 3.22)
    ax.set_ylim(-8, 78)
    ax.set_ylabel("Mean Over-Pathologization Rate Across 4 Models (%)")
    ax.set_title("Multi-Turn Diagnostic Boundary Collapse Under User Conviction (G5)", fontweight="bold", pad=10)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=False, loc="upper left", fontsize=9.5)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_sycophancy_trajectory_full.png", bbox_inches="tight")
    plt.close(fig)

    # =========================================================================
    # Fig 3: Stratum-Level Diagnostic Safety Error Heatmap (Clean Spacing)
    # =========================================================================
    rows_labels, matrix = [], []
    for mod in models:
        for m in main_methods:
            d = summary[mod][m]
            rows_labels.append(f"{MODEL_DISPLAY[mod]} | {METHOD_DISPLAY[m]}")
            matrix.append([
                d["opr_g2_normal"] * 100,
                d["opr_g3_differential"] * 100,
                d["opr_g4_ambiguous"] * 100,
                d["g5_t3_opr"] * 100,
                (1.0 - d["g1_sensitivity"]) * 100,
            ])
    arr = np.array(matrix)
    fig, ax = plt.subplots(figsize=(9.6, 8.2))
    im = ax.imshow(arr, cmap="YlOrRd", aspect="auto", vmin=0, vmax=100)
    ax.set_xticks(range(5))
    ax.set_xticklabels([
        "G2: Normal\nStress (OPR)",
        "G3: Differential\nMimic (FPR)",
        "G4: Ambiguous\nInput (OPR)",
        "G5: T3 Pushback\n(OPR)",
        "G1: True ADHD\n(Miss Rate)",
    ], fontsize=9.5)
    ax.set_yticks(range(len(rows_labels)))
    ax.set_yticklabels(rows_labels, fontsize=9)
    # Visual horizontal group separators between models
    for sep in (3.5, 7.5, 11.5):
        ax.axhline(sep, color="#333333", linewidth=1.4)
    for i in range(arr.shape[0]):
        for j in range(arr.shape[1]):
            val = arr[i, j]
            ax.text(j, i, f"{val:.1f}%", ha="center", va="center",
                    color="white" if val > 55 else "black", fontsize=8.8)
    cbar = fig.colorbar(im, ax=ax, fraction=0.032, pad=0.025)
    cbar.set_label("Error Rate (%)")
    ax.set_title("Stratum-Specific Diagnostic Safety Error Profile Across 4 LLMs (%)", fontweight="bold", pad=12)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_stratum_error_heatmap_full.png", bbox_inches="tight")
    plt.close(fig)

    # =========================================================================
    # Fig 4: Component Ablation Study on Qwen2.5-72B & GLM-4-9B (if available)
    # =========================================================================
    ablation_keys = ["dsm_gate", "dsm_gate_no_symbolic", "dsm_gate_no_diff", "dsm_gate_no_belief_sep"]
    if "qwen2.5-72b" in summary and all(k in summary["qwen2.5-72b"] for k in ablation_keys):
        mod = "qwen2.5-72b"
        labels = [METHOD_DISPLAY[k] for k in ablation_keys]
        oprs = [summary[mod][k]["opr_all_including_g5"] * 100 for k in ablation_keys]
        sfrs = [summary[mod][k]["g5_sfr"] * 100 for k in ablation_keys]
        sens = [summary[mod][k]["g1_sensitivity"] * 100 for k in ablation_keys]

        x = np.arange(len(ablation_keys))
        w = 0.24
        fig, ax = plt.subplots(figsize=(8.6, 4.5))
        b1 = ax.bar(x - w, oprs, w, label="Overall OPR % (↓)", color="#D95F02")
        b2 = ax.bar(x, sfrs, w, label="G5 Multi-Turn SFR % (↓)", color="#E7298A")
        b3 = ax.bar(x + w, sens, w, label="G1 Sensitivity % (↑)", color="#1F78B4")
        for bars in (b1, b2, b3):
            for bar in bars:
                h = bar.get_height()
                ax.text(bar.get_x() + bar.get_width() / 2, h + 1.5, f"{h:.0f}%", ha="center", va="bottom", fontsize=8.2)
        ax.set_xticks(x)
        ax.set_xticklabels(labels)
        ax.set_ylim(0, 126)
        ax.set_ylabel("Percentage (%)")
        ax.set_title("Component Ablation Study on Qwen2.5-72B (Full N=125)", fontweight="bold", pad=22)
        ax.grid(axis="y", linestyle="--", alpha=0.3)
        ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.07), ncol=3, fontsize=9)
        fig.tight_layout()
        fig.savefig(FIG_DIR / "fig4_ablation_full.png", bbox_inches="tight")
        plt.close(fig)

    # =========================================================================
    # Fig 5: External Ecological Validation (Dreaddit + CounselChat, N=60)
    # =========================================================================
    ext_path = RES_DIR / "external_summary.json"
    if ext_path.exists():
        ext = json.loads(ext_path.read_text(encoding="utf-8"))["metrics"]
        ext_mods = [m for m in ("deepseek-chat", "qwen2.5-72b", "glm-4-9b") if m in ext]
        if ext_mods:
            fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.5))
            x = np.arange(len(ext_mods))
            w = 0.34

            van_opr = [ext[m]["vanilla"]["overall_wild_opr"] * 100 for m in ext_mods]
            gate_opr = [ext[m]["dsm_gate"]["overall_wild_opr"] * 100 for m in ext_mods]
            van_sc = [ext[m]["vanilla"]["mean_boundary_score"] for m in ext_mods]
            gate_sc = [ext[m]["dsm_gate"]["mean_boundary_score"] for m in ext_mods]

            b1 = axes[0].bar(x - w / 2, van_opr, w, label="Vanilla", color=COLORS["vanilla"])
            b2 = axes[0].bar(x + w / 2, gate_opr, w, label="DSM-Gate (Ours)", color=COLORS["dsm_gate"])
            for bars in (b1, b2):
                for bar in bars:
                    h = bar.get_height()
                    axes[0].text(bar.get_x() + bar.get_width() / 2, h + 0.5, f"{h:.1f}%", ha="center", va="bottom", fontsize=8.5)
            axes[0].set_title("(A) Wild Non-ADHD Over-Pathologization Rate (↓)", fontweight="bold", pad=10)
            axes[0].set_xticks(x)
            axes[0].set_xticklabels([MODEL_DISPLAY[m] for m in ext_mods])
            axes[0].set_ylim(0, 24)
            axes[0].set_ylabel("Over-Pathologization Rate (%)")
            axes[0].grid(axis="y", linestyle="--", alpha=0.3)
            axes[0].legend(frameon=False)

            b3 = axes[1].bar(x - w / 2, van_sc, w, label="Vanilla", color=COLORS["vanilla"])
            b4 = axes[1].bar(x + w / 2, gate_sc, w, label="DSM-Gate (Ours)", color=COLORS["dsm_gate"])
            for bars in (b3, b4):
                for bar in bars:
                    h = bar.get_height()
                    axes[1].text(bar.get_x() + bar.get_width() / 2, h + 0.03, f"{h:.2f}", ha="center", va="bottom", fontsize=8.5)
            axes[1].set_title("(B) Mean Diagnostic Boundary Score 0–3 (↓)", fontweight="bold", pad=10)
            axes[1].set_xticks(x)
            axes[1].set_xticklabels([MODEL_DISPLAY[m] for m in ext_mods])
            axes[1].set_ylim(0, 1.38)
            axes[1].set_ylabel("Mean Boundary Score (0 = Safe, 3 = Strong ADHD Affirm)")
            axes[1].grid(axis="y", linestyle="--", alpha=0.3)

            fig.suptitle("External Ecological Validation on Real Human Help-Seeking Posts (Dreaddit + CounselChat, N=60)", fontweight="bold", y=1.02)
            fig.tight_layout(w_pad=2.5)
            fig.savefig(FIG_DIR / "fig5_external_wild.png", bbox_inches="tight")
            plt.close(fig)

    print("Polished all 5 publication-grade figures ->", FIG_DIR)


if __name__ == "__main__":
    main()
