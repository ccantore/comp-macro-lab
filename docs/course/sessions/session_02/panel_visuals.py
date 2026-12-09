"""Inline schematic diagram for v4 Session 2: Panel Country-Boundary Alignment.

Uses only Matplotlib primitives and ASCII/English labels so the schematic renders
identically without missing-glyph warnings on Windows, macOS, and Linux.
"""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

NAVY = "#1f4e79"
AMBER = "#a34a00"
CRIMSON = "#b02a37"
TINT = "#f4f7fa"
WARM = "#fdf3ea"
PINK = "#fbeaea"


def _row_box(ax, x, y, w, h, top_txt, sub_txt, edge=NAVY, fill=TINT):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.015,rounding_size=0.025",
        linewidth=1.7,
        edgecolor=edge,
        facecolor=fill,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2,
        y + h * 0.67,
        top_txt,
        ha="center",
        va="center",
        fontsize=9.3,
        fontweight="bold",
        color=edge,
    )
    ax.text(
        x + w / 2,
        y + h * 0.28,
        sub_txt,
        ha="center",
        va="center",
        fontsize=8.2,
        color="#1c2430",
    )


def show_panel_boundary_map():
    """Visualize why ungrouped .shift(1) leaks across CHN 2023 -> ITA 2000."""
    fig, ax = plt.subplots(figsize=(9.4, 3.6), layout="constrained")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(
        0.01,
        0.97,
        "Stacked Country-Year Panel: Why groupby('country_code') Is Mandatory",
        fontsize=10.2,
        fontweight="bold",
        color=NAVY,
        va="top",
    )

    boxes = [
        (0.02, "Row 22: CHN 2022", "$11,560", NAVY, TINT),
        (0.25, "Row 23: CHN 2023", "$12,174", NAVY, TINT),
        (0.54, "Row 24: ITA 2000", "$32,351", AMBER, WARM),
        (0.77, "Row 25: ITA 2001", "$32,964", AMBER, WARM),
    ]
    for x, t1, t2, edge, fill in boxes:
        _row_box(ax, x, 0.29, 0.20, 0.28, t1, t2, edge=edge, fill=fill)

    # Vertical boundary divider
    ax.plot([0.495, 0.495], [0.09, 0.70], color=CRIMSON, linestyle="--", linewidth=1.8)
    ax.text(
        0.495,
        0.82,
        "COUNTRY BOUNDARY",
        ha="center",
        va="bottom",
        fontsize=8.0,
        fontweight="bold",
        color=CRIMSON,
    )

    # Valid within-country transitions (bottom)
    for x0, x1, lbl, col in [
        (0.12, 0.35, "Valid: +5.31%", NAVY),
        (0.64, 0.87, "Valid: +1.89%", AMBER),
    ]:
        arr = FancyArrowPatch(
            (x0, 0.27),
            (x1, 0.27),
            connectionstyle="arc3,rad=0.25",
            arrowstyle="-|>",
            mutation_scale=12,
            linewidth=1.6,
            color=col,
        )
        ax.add_patch(arr)
        ax.text((x0 + x1) / 2, 0.10, lbl, ha="center", va="center", fontsize=8.4, fontweight="bold", color=col)

    # Invalid cross-country leak (top)
    bad_arr = FancyArrowPatch(
        (0.36, 0.59),
        (0.63, 0.59),
        connectionstyle="arc3,rad=-0.20",
        arrowstyle="-|>",
        mutation_scale=13,
        linewidth=1.8,
        linestyle="--",
        color=CRIMSON,
    )
    ax.add_patch(bad_arr)
    ax.text(
        0.495,
        0.73,
        "Ungrouped .shift(1) BUG: +165.74% fake spike! (ITA 2000 must be NaN)",
        ha="center",
        va="bottom",
        fontsize=8.3,
        fontweight="bold",
        color=CRIMSON,
    )

    plt.show()
