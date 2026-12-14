"""Inline Matplotlib schematic for Session 4 (Saving-reform transition & Golden Rule regimes)."""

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


def show_policy_tradeoff_map():
    """Render a two-panel visual of the saving-reform transition timeline and Golden Rule regimes."""
    navy = "#1f4e79"
    amber = "#a34a00"
    green = "#1f6f43"
    red = "#a61c1c"
    slate = "#334e68"

    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10.4, 5.8), layout="constrained")

    # --- Panel A: Temporal trade-off of raising s from 0.20 to 0.30 ---
    ax_top.set_xlim(0.0, 1.0)
    ax_top.set_ylim(0.0, 1.0)
    ax_top.axis("off")
    ax_top.text(
        0.01,
        0.93,
        "A. Anatomy of a Permanent Saving Reform at Year 0 (s: 0.20 -> 0.30, alpha = 1/3, delta = 0.10)",
        fontsize=10.3,
        fontweight="bold",
        color=navy,
    )

    _box(ax_top, 0.015, 0.26, 0.205, 0.52, "1. Old Steady State", "Inherited k0 = 2.8284", "y* = 1.4142, c* = 1.1314", navy, "#edf3f8")
    _box(ax_top, 0.270, 0.26, 0.210, 0.52, "2. Impact (Year 0)", "k0 and y0 are FIXED!", "c0 drops to 0.9899 (-12.5%)", red, "#fdecec")
    _box(ax_top, 0.530, 0.26, 0.205, 0.52, "3. Sacrifice (t = 0..13)", "i[t] > delta*k[t] -> k rises", "14 years below old c*", amber, "#fdf0e6")
    _box(ax_top, 0.785, 0.26, 0.200, 0.52, "4. Crossover & Limit", "Crosses 1.1314 at t=14 (+0.1%)", "Limit: c* = 1.2124 (+7.2%)", green, "#eaf5ef")

    _arrow(ax_top, 0.228, 0.52, 0.262, 0.52, red)
    _arrow(ax_top, 0.488, 0.52, 0.522, 0.52, amber)
    _arrow(ax_top, 0.743, 0.52, 0.777, 0.52, green)

    ax_top.text(
        0.50,
        0.09,
        "Solow Blind Spot 1: No utility u(c) or discount factor beta to judge whether a +7.2% steady-state limit justifies 14 lean years!",
        ha="center",
        va="center",
        fontsize=8.4,
        fontweight="bold",
        color=slate,
    )

    # --- Panel B: Three steady-state regimes around the Golden Rule ---
    ax_bot.set_xlim(0.0, 1.0)
    ax_bot.set_ylim(0.0, 1.0)
    ax_bot.axis("off")
    ax_bot.text(
        0.01,
        0.93,
        "B. Steady-State Regimes Around the Golden Rule: c*(s) = y*(s) - delta * k*(s) Peaks at s_gold = alpha = 33.3%",
        fontsize=10.3,
        fontweight="bold",
        color=navy,
    )

    _box(
        ax_bot,
        0.015,
        0.26,
        0.285,
        0.52,
        "Under-Saving (s < alpha)",
        "MPK > delta | Italy WDI ~ 20%",
        "Higher s trades sacrifice for higher c*",
        navy,
        "#edf3f8",
    )
    _box(
        ax_bot,
        0.358,
        0.26,
        0.285,
        0.52,
        "Golden Rule Peak (s = alpha)",
        "MPK = delta | s_gold = 1/3 (33.3%)",
        "Max sustainable c* = 1.2172",
        green,
        "#eaf5ef",
    )
    _box(
        ax_bot,
        0.700,
        0.26,
        0.285,
        0.52,
        "Over-Saving Steady State (s > alpha)",
        "At k*(s): MPK < delta (China WDI ~42%)",
        "From k*(s): cut s -> 1/3 raises c always!",
        red,
        "#fdecec",
    )

    _arrow(ax_bot, 0.310, 0.52, 0.348, 0.52, green)
    _arrow(ax_bot, 0.690, 0.52, 0.652, 0.52, green)

    ax_bot.text(
        0.50,
        0.09,
        "Solow Blind Spot 2: Mechanical i[t] = s * y[t] forces investment/GDP growth volatility = 1.0x (vs. 2.3x-2.5x in Session 2 WDI data)!",
        ha="center",
        va="center",
        fontsize=8.4,
        fontweight="bold",
        color=slate,
    )

    plt.show()
