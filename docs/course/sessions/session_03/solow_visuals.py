"""Inline Matplotlib schematic for Session 3 (Solow stock-flow engine & array timing)."""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


def _box(ax, x, y, w, h, title, subtitle, edge, face):
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.015,rounding_size=0.025",
        linewidth=1.8,
        edgecolor=edge,
        facecolor=face,
    )
    ax.add_patch(patch)
    ax.text(x + w / 2, y + h * 0.64, title, ha="center", va="center", fontsize=9.6, fontweight="bold", color=edge)
    ax.text(x + w / 2, y + h * 0.28, subtitle, ha="center", va="center", fontsize=8.4, color="#1c2430")


def _arrow(ax, x0, y0, x1, y1, color="#1f4e79", rad=0.0, style="-"):
    arr = FancyArrowPatch(
        (x0, y0),
        (x1, y1),
        arrowstyle="-|>",
        mutation_scale=13,
        linewidth=1.7,
        linestyle=style,
        color=color,
        connectionstyle=f"arc3,rad={rad}",
    )
    ax.add_patch(arr)


def show_solow_engine_map():
    """Render a two-part visual of the 1-period Solow update and T vs. T+1 array alignment."""
    navy = "#1f4e79"
    amber = "#a34a00"
    green = "#1f6f43"
    red = "#a61c1c"
    slate = "#4a5568"

    fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(10.2, 5.7), layout="constrained")

    # --- Panel A: Within-year stock-to-flow engine ---
    ax_top.set_xlim(0.0, 1.0)
    ax_top.set_ylim(0.0, 1.04)
    ax_top.axis("off")
    ax_top.text(
        0.01,
        0.98,
        "A. Within-Year Solow Engine (Year-0 Benchmark: k0 = 0.125, s = 0.20, delta = 0.10, alpha = 1/3)",
        fontsize=10.5,
        fontweight="bold",
        color=navy,
    )

    _box(ax_top, 0.02, 0.22, 0.20, 0.40, "Opening Stock k[t]", "Year 0: k0 = 0.1250", navy, "#edf3f8")
    _box(ax_top, 0.28, 0.22, 0.21, 0.40, "Output Flow y[t]", "A * k[t]^alpha = 0.5000", navy, "#edf3f8")
    _box(ax_top, 0.55, 0.43, 0.20, 0.27, "Investment i[t]", "s * y[t] = 0.1000", amber, "#fdf0e6")
    _box(ax_top, 0.55, 0.05, 0.20, 0.27, "Consumption c[t]", "(1 - s) * y[t] = 0.4000", green, "#eaf5ef")
    _box(ax_top, 0.80, 0.22, 0.18, 0.40, "Next Stock k[t+1]", "0.1125 + 0.1000 = 0.2125", navy, "#edf3f8")

    _arrow(ax_top, 0.225, 0.42, 0.275, 0.42, navy)
    _arrow(ax_top, 0.495, 0.48, 0.545, 0.56, amber)
    _arrow(ax_top, 0.495, 0.35, 0.545, 0.19, green)
    _arrow(ax_top, 0.755, 0.56, 0.795, 0.47, amber)

    # Undepreciated capital carry-over arc cleanly above the Investment box
    _arrow(ax_top, 0.12, 0.64, 0.89, 0.64, slate, rad=-0.13, style="--")
    ax_top.text(
        0.50,
        0.91,
        "Surviving capital: (1 - delta) * k[t] = 0.90 * 0.1250 = 0.1125",
        ha="center",
        va="center",
        fontsize=8.6,
        fontweight="bold",
        color=slate,
    )

    # --- Panel B: Array lengths (T + 1 opening stocks vs. T period flows) ---
    ax_bot.set_xlim(0.0, 1.0)
    ax_bot.set_ylim(0.0, 1.0)
    ax_bot.axis("off")
    ax_bot.text(
        0.01,
        0.91,
        "B. Array Alignment Rule: steps = T Flow Periods Require T + 1 Capital Stock Dates",
        fontsize=10.5,
        fontweight="bold",
        color=navy,
    )

    ax_bot.text(0.01, 0.63, "capital (T + 1):", fontsize=9.3, fontweight="bold", color=navy, va="center")
    ax_bot.text(0.01, 0.24, "flows y, i, c (T):", fontsize=9.3, fontweight="bold", color=amber, va="center")

    stock_labels = [("k[0]", "date 0"), ("k[1]", "date 1"), ("...", "dates 2..T-2"), ("k[T-1]", "date T-1"), ("k[T]", "terminal T")]
    flow_labels = [("y[0], i[0], c[0]", "period 0"), ("y[1], i[1], c[1]", "period 1"), ("...", "periods 2..T-2"), ("y[T-1]", "period T-1")]

    xs = [0.18, 0.34, 0.50, 0.66, 0.83]
    for idx, ((st, ss), x) in enumerate(zip(stock_labels, xs)):
        is_terminal = idx == 4
        edge_c = red if is_terminal else navy
        face_c = "#fdecec" if is_terminal else "#edf3f8"
        _box(ax_bot, x, 0.49, 0.135, 0.28, st, ss, edge_c, face_c)

    for (ft, fs), x in zip(flow_labels, xs[:4]):
        _box(ax_bot, x, 0.10, 0.135, 0.26, ft, fs, amber, "#fdf0e6")
        _arrow(ax_bot, x + 0.067, 0.48, x + 0.067, 0.37, green)

    ax_bot.text(
        0.48,
        0.82,
        "Opening slice capital[:-1] (dates 0 .. T-1) produces period flows y[0 .. T-1]",
        ha="center",
        va="center",
        fontsize=8.5,
        fontweight="bold",
        color=green,
    )
    ax_bot.text(
        0.895,
        0.23,
        "No flow[T]!\nUsing capital[1:]\nshifts dates by +1",
        ha="center",
        va="center",
        fontsize=8.1,
        fontweight="bold",
        color=red,
    )

    plt.show()
