"""Inline Matplotlib schematic for Session 5 (Consumption Euler Equation & CE Welfare)."""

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
    ax.text(x + w / 2, y + h * 0.75, title, ha="center", va="center", fontsize=9.2, fontweight="bold", color=edge)
    ax.text(x + w / 2, y + h * 0.46, line1, ha="center", va="center", fontsize=8.3, color="#1c2430")
    ax.text(x + w / 2, y + h * 0.20, line2, ha="center", va="center", fontsize=8.1, fontweight="bold", color="#1c2430")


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


def show_euler_welfare_map():
    """Render a two-panel schematic of the Euler intertemporal trade-off and lambda_CE welfare."""
    navy = "#1f4e79"
    amber = "#a34a00"
    green = "#1f6f43"
    red = "#a61c1c"
    slate = "#334e68"

    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10.4, 5.8), layout="constrained")

    # --- Panel A: Consumption Euler Equation & Modified Golden Rule ---
    ax_top.set_xlim(0.0, 1.0)
    ax_top.set_ylim(0.0, 1.0)
    ax_top.axis("off")
    ax_top.text(
        0.01,
        0.93,
        "A. Optimizing Household Euler Equation: Marginal Cost Today = Discounted Marginal Benefit Tomorrow",
        fontsize=10.2,
        fontweight="bold",
        color=navy,
    )

    _box(
        ax_top,
        0.015,
        0.26,
        0.285,
        0.52,
        "1. Sacrifice Today (Year t)",
        "Save 1 extra unit of output",
        "Utility cost = u'(c[t]) = c[t]^(-sigma)",
        red,
        "#fdecec",
    )
    _box(
        ax_top,
        0.358,
        0.26,
        0.285,
        0.52,
        "2. Capital Return in Year t + 1",
        "Undepreciated k + marginal product",
        "1 + r[t+1] = 1 - delta + MPK[t+1]",
        navy,
        "#edf3f8",
    )
    _box(
        ax_top,
        0.700,
        0.26,
        0.285,
        0.52,
        "3. Discounted Payoff (beta < 1)",
        "Impatience discounts future utils",
        "Benefit = beta * c[t+1]^(-sigma) * (1+r)",
        green,
        "#eaf5ef",
    )

    _arrow(ax_top, 0.310, 0.52, 0.348, 0.52, navy)
    _arrow(ax_top, 0.652, 0.52, 0.690, 0.52, green)

    ax_top.text(
        0.50,
        0.09,
        "Modified Golden Rule (beta = 0.96, rho = 4.17%): MPK* = delta + rho = 14.17% > delta (10%) -> s_mod = 23.53% < s_gold (33.33%)!",
        ha="center",
        va="center",
        fontsize=8.35,
        fontweight="bold",
        color=slate,
    )

    # --- Panel B: Infinite-Horizon Discounted Utility & Consumption-Equivalent Welfare ---
    ax_bot.set_xlim(0.0, 1.0)
    ax_bot.set_ylim(0.0, 1.0)
    ax_bot.axis("off")
    ax_bot.text(
        0.01,
        0.93,
        "B. Consumption-Equivalent Welfare (lambda_CE): Weighing Transition Sacrifice Against Distant Steady-State Gains",
        fontsize=10.1,
        fontweight="bold",
        color=navy,
    )

    _box(
        ax_bot,
        0.015,
        0.26,
        0.285,
        0.52,
        "1. Geometric Weights (beta^t)",
        "t = 0: 1.00 | t = 14: 0.56 | t = 40: 0.20",
        "Early sacrifice gets highest weight!",
        amber,
        "#fdf0e6",
    )
    _box(
        ax_bot,
        0.358,
        0.26,
        0.285,
        0.52,
        "2. Lifetime Utility W_new",
        "Sum_{t=0}^{T-1} beta^t u(c[t])",
        "+ [beta^T / (1 - beta)] * u(c_star)",
        navy,
        "#edf3f8",
    )
    _box(
        ax_bot,
        0.700,
        0.26,
        0.285,
        0.52,
        "3. Welfare Metric lambda_CE (%)",
        "Permanent % shift in baseline c_base",
        "s: 0.20 -> 0.30 gives -0.33% welfare!",
        red,
        "#fdecec",
    )

    _arrow(ax_bot, 0.310, 0.52, 0.348, 0.52, navy)
    _arrow(ax_bot, 0.652, 0.52, 0.690, 0.52, red)

    ax_bot.text(
        0.50,
        0.09,
        "Zero-Reform Unit Test: Comparing baseline c_base against itself MUST return lambda_CE = 0.0000% (catches exponent & tail bugs)!",
        ha="center",
        va="center",
        fontsize=8.35,
        fontweight="bold",
        color=slate,
    )

    plt.show()
