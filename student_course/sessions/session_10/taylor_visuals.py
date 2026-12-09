"""Inline Matplotlib schematic for Session 10 (Hawkish vs. Dovish rules, policy frontier, and Taylor Principle)."""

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
    ax.text(x + w / 2, y + h * 0.46, line1, ha="center", va="center", fontsize=8.15, color="#1c2430")
    ax.text(x + w / 2, y + h * 0.20, line2, ha="center", va="center", fontsize=8.0, fontweight="bold", color="#1c2430")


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


def show_taylor_principle_map():
    """Render a two-panel schematic of Hawkish vs. Dovish stabilization and the Taylor Principle boundary."""
    navy = "#1f4e79"
    amber = "#a34a00"
    green = "#1f6f43"
    red = "#a61c1c"
    slate = "#334e68"

    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10.5, 5.8), layout="constrained")

    # --- Panel A: Moving Along the Cost-Push Policy Frontier (Dovish vs. Baseline vs. Hawkish) ---
    ax_top.set_xlim(0.0, 1.0)
    ax_top.set_ylim(0.0, 1.0)
    ax_top.axis("off")
    ax_top.text(
        0.01,
        0.93,
        "A. Cost-Push Stabilization Frontier: Choosing Inflation Weight phi_pi (Given Determinate Policy)",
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
        "1. Dovish Rule (phi_pi = 1.10)",
        "Mild real tightening r[t] > r*",
        "Smaller recession, higher inflation",
        amber,
        "#fdf0e6",
    )
    _box(
        ax_top,
        0.358,
        0.26,
        0.285,
        0.52,
        "2. Baseline Taylor (phi_pi = 1.50)",
        "Balanced real tightening r[t] > r*",
        "Intermediate output & inflation gaps",
        navy,
        "#edf3f8",
    )
    _box(
        ax_top,
        0.700,
        0.26,
        0.285,
        0.52,
        "3. Hawkish Rule (phi_pi = 2.50)",
        "Strong credibility anchors E_t[pi[t+1]]",
        "Low inflation, deeper output loss",
        green,
        "#eaf5ef",
    )

    _arrow(ax_top, 0.310, 0.52, 0.348, 0.52, navy)
    _arrow(ax_top, 0.652, 0.52, 0.690, 0.52, green)

    ax_top.text(
        0.50,
        0.09,
        "Disinflation Sacrifice Ratio = Extra Cumulative Output Loss (%-years) / Cumulative Inflation Avoided (pp-years)!",
        ha="center",
        va="center",
        fontsize=8.2,
        fontweight="bold",
        color=slate,
    )

    # --- Panel B: Active vs. Passive Monetary Policy (The Taylor Principle Cutoff) ---
    ax_bot.set_xlim(0.0, 1.0)
    ax_bot.set_ylim(0.0, 1.0)
    ax_bot.axis("off")
    ax_bot.text(
        0.01,
        0.93,
        "B. The Taylor Principle Boundary: Anchored Expectations vs. Self-Fulfilling Sunspot Inflation",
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
        "Active Policy: Phi_LR = phi_pi + (1-beta)/kappa * phi_y > 1",
        "Higher expected pi lifts nominal i MORE than 1-for-1",
        "Real rate r[t] > r* rises -> extinguishes rumors!",
        green,
        "#eaf5ef",
    )
    _box(
        ax_bot,
        0.540,
        0.26,
        0.435,
        0.52,
        "Passive Policy: Phi_LR <= 1 (e.g., phi_pi = 0.80)",
        "Nominal rate lags inflation -> real rate r[t] < r* FALLS!",
        "Falling r[t] fuels demand -> self-fulfilling sunspots!",
        red,
        "#fdecec",
    )

    _arrow(ax_bot, 0.472, 0.52, 0.528, 0.52, red)

    ax_bot.text(
        0.50,
        0.09,
        "Bullard-Mitra Cutoff (beta = 0.96, kappa = 0.25): phi_pi > 1 - 0.16 * phi_y (= 0.96 at phi_y = 0.25; = 1.00 at phi_y = 0)!",
        ha="center",
        va="center",
        fontsize=8.15,
        fontweight="bold",
        color=slate,
    )

    plt.show()
