"""Inline Matplotlib schematic for Session 8 (AR(1) persistence vs. scale & WDI volatility matching)."""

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


def show_ar1_rbc_map():
    """Render a two-panel schematic of AR(1) productivity shocks and WDI moment matching."""
    navy = "#1f4e79"
    amber = "#a34a00"
    green = "#1f6f43"
    red = "#a61c1c"
    slate = "#334e68"

    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10.4, 5.8), layout="constrained")

    # --- Panel A: AR(1) Log-Productivity Engine (Scale sigma_z vs. Persistence rho_z vs. Level exp(z)) ---
    ax_top.set_xlim(0.0, 1.0)
    ax_top.set_ylim(0.0, 1.0)
    ax_top.axis("off")
    ax_top.text(
        0.01,
        0.93,
        "A. Persistent AR(1) Productivity Engine: z[t+1] = rho_z * z[t] + sigma_z * eps[t+1],  A[t] = exp(z[t])",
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
        "1. Shock Scale (sigma_z)",
        "Scales new innovation sigma_z * eps",
        "Sets initial impact jump at shock date",
        navy,
        "#edf3f8",
    )
    _box(
        ax_top,
        0.358,
        0.26,
        0.285,
        0.52,
        "2. Persistence (rho_z in [0, 1))",
        "Governs decay E_t[z_{t+h}] = rho_z^h z_t",
        "Higher rho_z -> bigger C wealth effect!",
        amber,
        "#fdf0e6",
    )
    _box(
        ax_top,
        0.700,
        0.26,
        0.285,
        0.52,
        "3. Exact Level (A[t] = exp(z[t]))",
        "z[t] = 0 -> steady state A[t] = 1.00",
        "Strictly positive A[t] > 0 for ALL shocks",
        green,
        "#eaf5ef",
    )

    _arrow(ax_top, 0.310, 0.52, 0.348, 0.52, amber)
    _arrow(ax_top, 0.652, 0.52, 0.690, 0.52, green)

    ax_top.text(
        0.50,
        0.09,
        "Notation Guard: rho_z is AR(1) shock persistence (0.50 vs. 0.90) — distinct from household discount rate rho = 1/beta - 1 = 4.17%!",
        ha="center",
        va="center",
        fontsize=8.2,
        fontweight="bold",
        color=slate,
    )

    # --- Panel B: Closing the Act I-II Loop (Matching Session 2's WDI Volatility Ratios) ---
    ax_bot.set_xlim(0.0, 1.0)
    ax_bot.set_ylim(0.0, 1.0)
    ax_bot.axis("off")
    ax_bot.text(
        0.01,
        0.93,
        "B. Core Course Milestone: Confronting Simulated Models with Session 2 China & Italy WDI Data",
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
        "Constant-Saving Solow (s = 23.53% Fixed)",
        "Mechanical i[t] = s * y[t] misses investment surge",
        "Simulated Ratios: C/Y = 1.00x | I/Y = 1.00x",
        red,
        "#fdecec",
    )
    _box(
        ax_bot,
        0.540,
        0.26,
        0.435,
        0.52,
        "Stochastic Ramsey RBC (rho_z = 0.90, sigma_z = 2.5%)",
        "Rolling forecasts smooth C and channel booms to I",
        "Model I/Y = 2.67x vs. WDI: China 2.32x, Italy 2.54x!",
        green,
        "#eaf5ef",
    )

    _arrow(ax_bot, 0.472, 0.52, 0.528, 0.52, green)

    ax_bot.text(
        0.50,
        0.09,
        "Full Act I-II Arc Complete: Toolkit & WDI Data (S01-S02) -> Solow Engine (S03-S04) -> Optimizing Ramsey & RBC Moments (S05-S08)!",
        ha="center",
        va="center",
        fontsize=8.2,
        fontweight="bold",
        color=slate,
    )

    plt.show()
