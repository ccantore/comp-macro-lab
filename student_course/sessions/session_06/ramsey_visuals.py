"""Inline Matplotlib schematic for Session 6 (Ramsey sequence-space boundaries & consumption smoothing)."""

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
    ax.text(x + w / 2, y + h * 0.46, line1, ha="center", va="center", fontsize=8.25, color="#1c2430")
    ax.text(x + w / 2, y + h * 0.20, line2, ha="center", va="center", fontsize=8.05, fontweight="bold", color="#1c2430")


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


def show_ramsey_boundary_map():
    """Render a two-panel schematic of Ramsey boundary conditions and consumption smoothing."""
    navy = "#1f4e79"
    amber = "#a34a00"
    green = "#1f6f43"
    red = "#a61c1c"
    slate = "#334e68"

    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10.4, 5.8), layout="constrained")

    # --- Panel A: Two-Point Boundary Value Problem in Sequence Space ---
    ax_top.set_xlim(0.0, 1.0)
    ax_top.set_ylim(0.0, 1.0)
    ax_top.axis("off")
    ax_top.text(
        0.01,
        0.93,
        "A. Optimizing Ramsey as a Two-Point Boundary Problem (T + 1 Stocks: Dates 0 .. T)",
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
        "1. Initial Boundary (t = 0)",
        "Opening stock k[0] = k0 FIXED",
        "Consumption c[0] JUMPS freely!",
        navy,
        "#edf3f8",
    )
    _box(
        ax_top,
        0.358,
        0.26,
        0.285,
        0.52,
        "2. Interior Path (t = 1..T-1)",
        "T - 1 unknown stocks capital[1:-1]",
        "Solved by T - 1 Euler residuals = 0",
        amber,
        "#fdf0e6",
    )
    _box(
        ax_top,
        0.700,
        0.26,
        0.285,
        0.52,
        "3. Terminal Anchor (t = T)",
        "capital[T] = k*_mod = 3.6092",
        "Pins down unique saddle path",
        green,
        "#eaf5ef",
    )

    _arrow(ax_top, 0.310, 0.52, 0.348, 0.52, amber)
    _arrow(ax_top, 0.652, 0.52, 0.690, 0.52, green)

    ax_top.text(
        0.50,
        0.09,
        "Slice Rule in ramsey.py: capital[:-1] = opening k[t] (0..T-1) | capital[1:] = next k[t+1] (1..T) | capital[1:-1] = interior k[t+1] in MPK[t+1]!",
        ha="center",
        va="center",
        fontsize=8.25,
        fontweight="bold",
        color=slate,
    )

    # --- Panel B: Resolving Solow Blind Spot 2 (Consumption Smoothing vs. Investment Surge) ---
    ax_bot.set_xlim(0.0, 1.0)
    ax_bot.set_ylim(0.0, 1.0)
    ax_bot.axis("off")
    ax_bot.text(
        0.01,
        0.93,
        "B. Resolving Solow Blind Spot 2: Year-0 Response to a Temporary +5% Productivity Boom",
        fontsize=10.2,
        fontweight="bold",
        color=navy,
    )

    _box(
        ax_bot,
        0.025,
        0.26,
        0.435,
        0.52,
        "Constant-Saving Solow (s = 23.53% Fixed)",
        "Mechanical i[t] = s * y[t] locks C and I to Y",
        "Year 0: Y +5.00% | C +5.00% (1.0x) | I +5.00% (1.0x)",
        red,
        "#fdecec",
    )
    _box(
        ax_bot,
        0.540,
        0.26,
        0.435,
        0.52,
        "Optimizing Ramsey (Euler Consumption Smoothing)",
        "Households save temporary boom into extra capital",
        "Year 0: Y +5.00% | C +1.88% (0.38x) | I +15.13% (3.03x)",
        green,
        "#eaf5ef",
    )

    _arrow(ax_bot, 0.472, 0.52, 0.528, 0.52, green)

    ax_bot.text(
        0.50,
        0.09,
        "Year-0 Impact Ratios (C/Y = 0.38x, I/Y = 3.03x) -> Motivates Session 8's Multi-Year Growth-Volatility Test vs. WDI Data (I/Y > 2.3x)!",
        ha="center",
        va="center",
        fontsize=8.15,
        fontweight="bold",
        color=slate,
    )

    plt.show()
