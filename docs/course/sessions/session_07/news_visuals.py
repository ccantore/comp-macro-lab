"""Inline Matplotlib schematic for Session 7 (Expectations, announced news shocks, and terminal boundaries)."""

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
    ax.text(x + w / 2, y + h * 0.46, line1, ha="center", va="center", fontsize=8.2, color="#1c2430")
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


def show_news_timeline_map():
    """Render a two-panel schematic of a pre-announced Year-5 productivity reform."""
    navy = "#1f4e79"
    amber = "#a34a00"
    green = "#1f6f43"
    red = "#a61c1c"
    slate = "#334e68"

    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10.4, 5.8), layout="constrained")

    # --- Panel A: Three-Stage Timeline of an Announced Reform (t = 0 -> t = 5 -> t = T) ---
    ax_top.set_xlim(0.0, 1.0)
    ax_top.set_ylim(0.0, 1.0)
    ax_top.axis("off")
    ax_top.text(
        0.01,
        0.93,
        "A. Timeline of a Pre-Announced +10% Productivity Reform (Announced at t = 0, Implemented at t = 5)",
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
        "1. Announcement Window (t = 0..4)",
        "A[t] = 1.00 unchanged yet!",
        "Future +10% A known at t = 0",
        navy,
        "#edf3f8",
    )
    _box(
        ax_top,
        0.358,
        0.26,
        0.285,
        0.52,
        "2. Implementation Date (t = 5)",
        "tech_news[5:] = 1.10 takes effect",
        "MPK jumps up -> investment surges",
        amber,
        "#fdf0e6",
    )
    _box(
        ax_top,
        0.700,
        0.26,
        0.285,
        0.52,
        "3. New Steady-State Anchor (t = T)",
        "k*_new = 1.10^1.5 * k*_old = 4.1640",
        "k*, y*, c*, i* all rise +15.37%!",
        green,
        "#eaf5ef",
    )

    _arrow(ax_top, 0.310, 0.52, 0.348, 0.52, amber)
    _arrow(ax_top, 0.652, 0.52, 0.690, 0.52, green)

    ax_top.text(
        0.50,
        0.09,
        "Boundary Rule: A permanent shift to A_new = 1.10 moves terminal k_T from k*(1.00) = 3.6092 to k*(1.10) = 4.1640!",
        ha="center",
        va="center",
        fontsize=8.25,
        fontweight="bold",
        color=slate,
    )

    # --- Panel B: Backward-Looking Solow vs. Forward-Looking Ramsey During t = 0..4 ---
    ax_bot.set_xlim(0.0, 1.0)
    ax_bot.set_ylim(0.0, 1.0)
    ax_bot.axis("off")
    ax_bot.text(
        0.01,
        0.93,
        "B. Anticipation Window (Years 0..4, Before A Moves): Backward-Looking Solow vs. Forward-Looking Ramsey",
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
        "Solow or Unanticipated Surprise (Years 0..4)",
        "Rule i[t] = s * y[t] ignores future news",
        "Year 0: Y +0.00% | C +0.00% | I +0.00%",
        red,
        "#fdecec",
    )
    _box(
        ax_bot,
        0.540,
        0.26,
        0.435,
        0.52,
        "Announced Ramsey News Shock (Years 0..4)",
        "Wealth effect raises C[0]; fixed Y[0] cuts I[0]",
        "Year 0: Y +0.00% | C +1.91% | I -6.22% (then +22.4% at t=5!)",
        green,
        "#eaf5ef",
    )

    _arrow(ax_bot, 0.472, 0.52, 0.528, 0.52, green)

    ax_bot.text(
        0.50,
        0.09,
        "Key Macro Insight: Forward-looking expectations move consumption and investment TODAY — five years before technology changes!",
        ha="center",
        va="center",
        fontsize=8.3,
        fontweight="bold",
        color=slate,
    )

    plt.show()
