"""Inline Matplotlib schematic for Session 9 (3-equation New Keynesian transmission & shock trade-offs)."""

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


def show_nk_transmission_map():
    """Render a two-panel schematic of the 3-equation NK feedback loop and demand vs. cost-push shocks."""
    navy = "#1f4e79"
    amber = "#a34a00"
    green = "#1f6f43"
    red = "#a61c1c"
    slate = "#334e68"

    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10.5, 5.8), layout="constrained")

    # --- Panel A: 3-Equation New Keynesian Feedback Loop ---
    ax_top.set_xlim(0.0, 1.0)
    ax_top.set_ylim(0.0, 1.0)
    ax_top.axis("off")
    ax_top.text(
        0.01,
        0.93,
        "A. The 3-Equation New Keynesian Monetary Transmission Loop (Sequence Space: Dates 0 .. T - 1)",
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
        "1. Dynamic IS (Households)",
        "y_hat[t] = E_t[y_hat[t+1]] - (r[t]-r*)/sigma + u_d[t]",
        "Fisher real rate: r[t] = i[t] - E_t[pi[t+1]]",
        navy,
        "#edf3f8",
    )
    _box(
        ax_top,
        0.358,
        0.26,
        0.285,
        0.52,
        "2. Phillips Curve (Sticky Prices)",
        "pi[t] = beta * E_t[pi[t+1]] + kappa * y_hat[t] + u_s[t]",
        "Hot output gap or cost spike lifts pi[t]",
        amber,
        "#fdf0e6",
    )
    _box(
        ax_top,
        0.700,
        0.26,
        0.285,
        0.52,
        "3. Taylor Rule (Central Bank)",
        "i[t] = r* + phi_pi * pi[t] + phi_y * y_hat[t]",
        "phi_pi > 1 lifts r[t] > r* to cool demand!",
        green,
        "#eaf5ef",
    )

    _arrow(ax_top, 0.310, 0.52, 0.348, 0.52, amber)
    _arrow(ax_top, 0.652, 0.52, 0.690, 0.52, green)

    ax_top.text(
        0.50,
        0.09,
        "Both y_hat[t] and pi[t] are forward-looking jump variables! Terminal anchor at t = T: (y_hat[T], pi[T]) = (0, 0).",
        ha="center",
        va="center",
        fontsize=8.2,
        fontweight="bold",
        color=slate,
    )

    # --- Panel B: Demand Stabilization vs. Cost-Push Stagflation ---
    ax_bot.set_xlim(0.0, 1.0)
    ax_bot.set_ylim(0.0, 1.0)
    ax_bot.axis("off")
    ax_bot.text(
        0.01,
        0.93,
        "B. Why Shock Origin Matters: Divine Coincidence (Demand) vs. Policy Dilemma (Cost-Push)",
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
        "Positive Demand Shock (u_d[t] > 0, u_s[t] = 0)",
        "Output gap y_hat > 0 and inflation pi > 0 co-move",
        "Hiking r[t] > r* cools BOTH gaps simultaneously!",
        green,
        "#eaf5ef",
    )
    _box(
        ax_bot,
        0.540,
        0.26,
        0.435,
        0.52,
        "Adverse Cost-Push Shock (u_s[t] > 0, u_d[t] = 0)",
        "Supply cost pushes pi > 0; Taylor hike forces y_hat < 0",
        "Stagflation dilemma: curbing inflation costs output!",
        red,
        "#fdecec",
    )

    _arrow(ax_bot, 0.472, 0.52, 0.528, 0.52, red)

    ax_bot.text(
        0.50,
        0.09,
        "Central-bank diagnostic: positive co-movement (y_hat, pi same sign) = Demand | opposite signs (pi > 0, y_hat < 0) = Supply / Cost-Push!",
        ha="center",
        va="center",
        fontsize=8.15,
        fontweight="bold",
        color=slate,
    )

    plt.show()
