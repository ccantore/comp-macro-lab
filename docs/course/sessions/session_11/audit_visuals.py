"""Inline Matplotlib schematic for Session 11 (Agentic Model Audit & Reproducibility Protocol)."""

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


def show_agent_audit_protocol_map():
    """Render a two-panel schematic of the Economist-in-the-Loop reproducibility and PR audit protocol."""
    navy = "#1f4e79"
    amber = "#a34a00"
    green = "#1f6f43"
    red = "#a61c1c"
    slate = "#334e68"

    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10.5, 5.8), layout="constrained")

    # --- Panel A: Reproducible Agentic Pull-Request Audit Workflow ---
    ax_top.set_xlim(0.0, 1.0)
    ax_top.set_ylim(0.0, 1.0)
    ax_top.axis("off")
    ax_top.text(
        0.01,
        0.93,
        "A. Reproducible Agentic Audit Workflow: Pristine Baseline -> Independent Tests -> Minimal git diff",
        fontsize=10.1,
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
        "Commit projects/agent_audit/ first",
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
        "2. Rerun & Macro Invariants",
        "Restart & Run All + assert suite",
        "Tests memo horizons & Y = C + I + G",
        amber,
        "#fdf0e6",
    )
    _box(
        ax_top,
        0.700,
        0.26,
        0.285,
        0.52,
        "3. Narrow Fix & Sign-Off",
        "Repair .py + update policy_memo.txt",
        "Verify git diff & commit verdict",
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

    # --- Panel B: Why Smooth Plots & Solver Convergence Are NOT Enough ---
    ax_bot.set_xlim(0.0, 1.0)
    ax_bot.set_ylim(0.0, 1.0)
    ax_bot.axis("off")
    ax_bot.text(
        0.01,
        0.93,
        "B. Why Naive 'Run All' Rubber-Stamping Fails vs. Independent Economist-in-the-Loop Invariants",
        fontsize=10.1,
        fontweight="bold",
        color=navy,
    )

    _box(
        ax_bot,
        0.025,
        0.26,
        0.435,
        0.52,
        "Naive Check: 'No Errors & Smooth Plot' (TRAP!)",
        "Solver max |Euler| = 1.44e-15 on WRONG equations",
        "Rubber-stamps a fake +11.12% 'APPROVE' boom!",
        red,
        "#fdecec",
    )
    _box(
        ax_bot,
        0.540,
        0.26,
        0.435,
        0.52,
        "Economist Audit: Horizon + Accounting + Welfare",
        "Enforces Y = C + I + G & discounted lambda_CE",
        "Uncovers -7.67% impact & -0.89% 'REJECT' truth!",
        green,
        "#eaf5ef",
    )

    _arrow(ax_bot, 0.472, 0.52, 0.528, 0.52, green)

    ax_bot.text(
        0.50,
        0.09,
        "Internal convergence proves Newton solved the coded equations — NOT that the coded equations obey macroeconomics!",
        ha="center",
        va="center",
        fontsize=8.1,
        fontweight="bold",
        color=slate,
    )

    plt.show()
