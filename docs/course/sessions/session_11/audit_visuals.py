"""Inline Matplotlib schematic for Session 11 (AI-Assisted Policy Extension & Reproducibility Lab)."""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


def _box(ax, x, y, w, h, title, line1, line2, edge, face):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.006,rounding_size=0.022",
        linewidth=1.8,
        edgecolor=edge,
        facecolor=face,
    )
    ax.add_patch(patch)
    ax.text(x + w / 2, y + h * 0.75, title, ha="center", va="center", fontsize=9.1, fontweight="bold", color=edge)
    ax.text(x + w / 2, y + h * 0.46, line1, ha="center", va="center", fontsize=8.1, color="#1c2430")
    ax.text(x + w / 2, y + h * 0.20, line2, ha="center", va="center", fontsize=7.95, fontweight="bold", color="#1c2430")


def _arrow(ax, x0, y0, x1, y1, color="#1f4e79"):
    arr = FancyArrowPatch(
        (x0, y0),
        (x1, y1),
        arrowstyle="-|>",
        mutation_scale=13,
        linewidth=1.8,
        color=color,
    )
    ax.add_patch(arr)


def show_policy_audit_protocol_map():
    """Render a two-panel schematic of the three-layer reproducibility and specification audit protocol."""
    navy = "#1f4e79"
    amber = "#a34a00"
    green = "#1f6f43"
    red = "#a61c1c"
    slate = "#334e68"

    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10.5, 5.8), layout="constrained")

    # --- Panel A: Reproducible Multi-File Policy Audit Workflow ---
    ax_top.set_xlim(0.0, 1.0)
    ax_top.set_ylim(0.0, 1.0)
    ax_top.axis("off")
    ax_top.text(
        0.01,
        0.93,
        "A. Reproducible Policy Audit Workflow: Pristine Baseline -> Independent Benchmark -> Minimal git diff",
        fontsize=10.0,
        fontweight="bold",
        color=navy,
    )

    _box(
        ax_top,
        0.015,
        0.26,
        0.285,
        0.52,
        "1. Pristine Git Commit",
        "Commit projects/policy_audit/ first",
        "Locks received baseline for git diff",
        navy,
        "#edf3f8",
    )
    _box(
        ax_top,
        0.358,
        0.26,
        0.285,
        0.52,
        "2. Rerun & Spec Checks",
        "Restart & Run All + class benchmark",
        "Tests memo, G_t timing & lambda_CE",
        amber,
        "#fdf0e6",
    )
    _box(
        ax_top,
        0.700,
        0.26,
        0.285,
        0.52,
        "3. Align & Sign Off",
        "Update policy_pr.py & policy_memo.txt",
        "Inspect git diff & commit verdict",
        green,
        "#eaf5ef",
    )

    _arrow(ax_top, 0.310, 0.52, 0.348, 0.52, amber)
    _arrow(ax_top, 0.652, 0.52, 0.690, 0.52, green)

    ax_top.text(
        0.50,
        0.09,
        "Golden Rule of Reproducibility: NEVER edit received code or claims before committing the pristine baseline!",
        ha="center",
        va="center",
        fontsize=8.15,
        fontweight="bold",
        color=slate,
    )

    # --- Panel B: Why Smooth Plots & Exact Steady States Are NOT Enough ---
    ax_bot.set_xlim(0.0, 1.0)
    ax_bot.set_ylim(0.0, 1.0)
    ax_bot.axis("off")
    ax_bot.text(
        0.01,
        0.93,
        "B. Why Exact Steady States & 'Run All' Are Not Enough vs. Independent Specification Checks",
        fontsize=10.0,
        fontweight="bold",
        color=navy,
    )

    _box(
        ax_bot,
        0.025,
        0.26,
        0.435,
        0.52,
        "Unchecked Draft: Exact Steady State (+2.01%)",
        "Delays G_t until t >= 3 + 80-yr simple mean",
        "Produces plausible +1.35% 'APPROVE' verdict!",
        red,
        "#fdecec",
    )
    _box(
        ax_bot,
        0.540,
        0.26,
        0.435,
        0.52,
        "Verified Benchmark: Timing + Discounted CE",
        "Enforces G_t = 0.12 from t >= 0 & beta = 0.96",
        "Uncovers -7.67% impact & -0.89% 'REJECT' truth!",
        green,
        "#eaf5ef",
    )

    _arrow(ax_bot, 0.472, 0.52, 0.528, 0.52, green)

    ax_bot.text(
        0.50,
        0.09,
        "Two clean models can match the exact same steady state yet reach opposite policy verdicts on transition timing & discounting!",
        ha="center",
        va="center",
        fontsize=8.0,
        fontweight="bold",
        color=slate,
    )

    plt.show()
