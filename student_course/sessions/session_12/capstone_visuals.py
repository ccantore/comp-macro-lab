"""Inline Matplotlib schematic for Session 12 (Capstone Macro Policy & Welfare Synthesis)."""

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
    ax.text(x + w / 2, y + h * 0.75, title, ha="center", va="center", fontsize=9.0, fontweight="bold", color=edge)
    ax.text(x + w / 2, y + h * 0.46, line1, ha="center", va="center", fontsize=8.0, color="#1c2430")
    ax.text(x + w / 2, y + h * 0.20, line2, ha="center", va="center", fontsize=7.9, fontweight="bold", color="#1c2430")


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


def show_macro_synthesis_map():
    """Render a two-panel schematic uniting Acts I-III and the Economist-in-the-Loop sign-off gate."""
    navy = "#1f4e79"
    amber = "#a34a00"
    green = "#1f6f43"
    red = "#a61c1c"
    slate = "#334e68"

    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10.5, 5.8), layout="constrained")

    # --- Panel A: Three Acts of Computational Macroeconomics ---
    ax_top.set_xlim(0.0, 1.0)
    ax_top.set_ylim(0.0, 1.0)
    ax_top.axis("off")
    ax_top.text(
        0.01,
        0.93,
        "A. Three-Act Synthesis: Capital Accumulation -> Intertemporal Welfare -> Nominal Stabilization",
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
        "Act I: Solow (solow.py)",
        "Predetermined k_t & fixed saving s",
        "Checks Golden Rule & MPK vs. delta",
        navy,
        "#edf3f8",
    )
    _box(
        ax_top,
        0.358,
        0.26,
        0.285,
        0.52,
        "Act II: Ramsey (ramsey.py)",
        "Jump c_0, curvature sigma & beta",
        "Scores transition welfare lambda_CE",
        green,
        "#eaf5ef",
    )
    _box(
        ax_top,
        0.700,
        0.26,
        0.285,
        0.52,
        "Act III: New Keynesian (nk3.py)",
        "Sticky prices kappa & Taylor rules",
        "Weighs disinflation sacrifice SR",
        amber,
        "#fdf0e6",
    )

    _arrow(ax_top, 0.310, 0.52, 0.348, 0.52, green)
    _arrow(ax_top, 0.652, 0.52, 0.690, 0.52, amber)

    ax_top.text(
        0.50,
        0.09,
        "Long-run rebalancing alters capital & transition welfare; short-run supply shocks test monetary stabilization!",
        ha="center",
        va="center",
        fontsize=8.1,
        fontweight="bold",
        color=slate,
    )

    # --- Panel B: Economist-in-the-Loop Policy Memo Gate ---
    ax_bot.set_xlim(0.0, 1.0)
    ax_bot.set_ylim(0.0, 1.0)
    ax_bot.axis("off")
    ax_bot.text(
        0.01,
        0.93,
        "B. Chief Economist Policy Sign-Off: Four Quantitative Invariants Before Any Recommendation",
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
        "Real & Welfare Invariants (Acts I-II)",
        "Resource identity Y = C + I & Euler < 1e-12",
        "Separate transition lambda_CE from steady state",
        green,
        "#eaf5ef",
    )
    _box(
        ax_bot,
        0.540,
        0.26,
        0.435,
        0.52,
        "Nominal & Determinacy Gate (Act III)",
        "Dynamic IS & NKPC residuals < 1e-12",
        "Enforce Bullard-Mitra Phi_LR > 1 (reject passive!)",
        red,
        "#fdecec",
    )

    _arrow(ax_bot, 0.472, 0.52, 0.528, 0.52, navy)

    ax_bot.text(
        0.50,
        0.09,
        "Sign off on a policy memo only after accounting, optimality, parameter sensitivity, and determinacy all pass!",
        ha="center",
        va="center",
        fontsize=8.1,
        fontweight="bold",
        color=slate,
    )

    plt.show()
