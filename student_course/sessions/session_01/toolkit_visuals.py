"""Inline schematic diagrams for the v4 notebook-only Session 1 lab.

Uses only Matplotlib primitives and ASCII/English labels so figures render
identically without missing-glyph warnings across Windows, macOS, and Linux.
"""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

NAVY = "#1f4e79"
AMBER = "#a34a00"
TINT = "#f4f7fa"
WARM = "#fdf3ea"
MUTED = "#4a5568"


def _box(ax, x, y, w, h, title, lines, edge=NAVY, fill=TINT):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.02,rounding_size=0.03",
        linewidth=1.8,
        edgecolor=edge,
        facecolor=fill,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2,
        y + h - 0.09,
        title,
        ha="center",
        va="top",
        fontsize=10,
        fontweight="bold",
        color=edge,
    )
    ax.text(
        x + w / 2,
        y + h / 2 - 0.05,
        "\n".join(lines),
        ha="center",
        va="center",
        fontsize=8.6,
        color="#1c2430",
        linespacing=1.35,
    )


def _arrow(ax, x0, y0, x1, y1, label="", color=NAVY, bidirectional=False):
    style = "<|-|>" if bidirectional else "-|>"
    arr = FancyArrowPatch(
        (x0, y0),
        (x1, y1),
        arrowstyle=style,
        mutation_scale=13,
        linewidth=1.6,
        color=color,
    )
    ax.add_patch(arr)
    if label:
        ax.text(
            (x0 + x1) / 2,
            (y0 + y1) / 2 + 0.045,
            label,
            ha="center",
            va="bottom",
            fontsize=8.2,
            fontweight="bold",
            color=color,
        )


def show_toolkit_map():
    """Render the 3-pillar lab architecture and local Git snapshot flow."""
    fig, (ax_top, ax_bot) = plt.subplots(
        2, 1, figsize=(9.2, 4.6), layout="constrained"
    )

    for ax in (ax_top, ax_bot):
        ax.set_xlim(-0.02, 1.02)
        ax.set_ylim(0, 0.46)
        ax.axis("off")

    ax_top.text(
        0.01,
        0.43,
        "A. Your Three-Tool Lab Environment (100% Local After Setup)",
        fontsize=10,
        fontweight="bold",
        color=NAVY,
        va="top",
    )
    _box(
        ax_top,
        0.01,
        0.04,
        0.245,
        0.31,
        "1. VS Code Workspace",
        ["Open student_course/ folder", "Notebooks, .py files & Terminal"],
        edge=NAVY,
        fill=TINT,
    )
    _box(
        ax_top,
        0.3775,
        0.04,
        0.245,
        0.31,
        "2. Python 3.11+ (.venv)",
        ["numpy, pandas, matplotlib", "Formulas, plots & assert checks"],
        edge=AMBER,
        fill=WARM,
    )
    _box(
        ax_top,
        0.745,
        0.04,
        0.245,
        0.31,
        "3. Local Git (.git/)",
        ["Offline lab logbook on laptop", "No GitHub sign-in required"],
        edge=NAVY,
        fill=TINT,
    )
    _arrow(ax_top, 0.27, 0.195, 0.3625, 0.195, "Kernel", color=NAVY, bidirectional=True)
    _arrow(ax_top, 0.6375, 0.195, 0.73, 0.195, "Files", color=AMBER, bidirectional=True)

    ax_bot.text(
        0.01,
        0.43,
        "B. How Every Local Git Checkpoint Works",
        fontsize=10,
        fontweight="bold",
        color=NAVY,
        va="top",
    )
    _box(
        ax_bot,
        0.01,
        0.04,
        0.245,
        0.31,
        "Working Folder",
        ["Edit & save notebook (Ctrl+S)", "git status --short"],
        edge=NAVY,
        fill=TINT,
    )
    _box(
        ax_bot,
        0.3775,
        0.04,
        0.245,
        0.31,
        "Staging Area",
        ["Select intended file only", "git diff --cached --stat"],
        edge=AMBER,
        fill=WARM,
    )
    _box(
        ax_bot,
        0.745,
        0.04,
        0.245,
        0.31,
        "Commit History",
        ["Permanent offline snapshot", "git log -1 --oneline"],
        edge=NAVY,
        fill=TINT,
    )
    _arrow(ax_bot, 0.27, 0.195, 0.3625, 0.195, "git add", color=AMBER)
    _arrow(ax_bot, 0.6375, 0.195, 0.73, 0.195, "git commit", color=NAVY)

    plt.show()
