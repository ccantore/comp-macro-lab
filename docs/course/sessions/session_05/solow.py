"""Solow with constant labour and a supplied or constant productivity path."""

import numpy as np


def production(k, A, alpha):
    """Output per worker in the current period."""
    return A * k**alpha


def capital_next(k, y, s, delta):
    """Surviving capital per worker plus current investment."""
    return (1 - delta) * k + s * y


def simulate_solow(k0, steps, *, s=0.20, delta=0.10, alpha=1 / 3,
                   update_capital=capital_next, productivity=None):
    """Return capital at 0..steps and flows at 0..steps-1.

    Supply one positive productivity level per flow period, starting at year 0.
    With no path, productivity stays at 1.
    """
    if not np.isfinite(k0) or k0 < 0:
        raise ValueError("Initial capital k0 must be finite and non-negative.")
    if not (0 <= s <= 1):
        raise ValueError("Saving rate s must be a decimal between 0 and 1 (for 20%, enter 0.20).")
    if not (0 <= delta <= 1):
        raise ValueError("Depreciation rate delta must be between 0 and 1.")
    if not (0 < alpha < 1):
        raise ValueError("Capital exponent alpha must lie strictly between 0 and 1.")

    technology = np.ones(steps) if productivity is None else np.asarray(productivity, dtype=float)
    if technology.shape != (steps,):
        raise ValueError("Supply one productivity level for each flow period.")
    if not np.all(np.isfinite(technology) & (technology > 0)):
        raise ValueError("Productivity levels must be finite and positive.")

    capital = np.empty(steps + 1)
    output = np.empty(steps)
    investment = np.empty(steps)
    consumption = np.empty(steps)
    capital[0] = k0

    for t in range(steps):
        output[t] = production(capital[t], technology[t], alpha)
        investment[t] = s * output[t]
        consumption[t] = (1 - s) * output[t]
        capital[t + 1] = update_capital(capital[t], output[t], s, delta)

    return capital, output, investment, consumption
