"""Beginner-friendly deterministic Solow growth engine (v4 shared module).

Used in Sessions 3-4 (Act I) and as the constant-saving benchmark in Sessions 6-8 (Act II).
"""

import numpy as np


def production(k, A, alpha):
    """Output per worker y_t produced from opening capital per worker k_t."""
    return A * (k ** alpha)


def capital_next(k, y, s, delta):
    """Next year's opening capital k_{t+1}: surviving capital plus saved output."""
    surviving_capital = (1.0 - delta) * k
    gross_investment = s * y
    return surviving_capital + gross_investment


def steady_state_capital(s, delta, alpha, A=1.0):
    """Analytical positive steady-state capital per worker k* where s * y* == delta * k*."""
    return ((s * A) / delta) ** (1.0 / (1.0 - alpha))


def simulate_solow(k0, steps, s=0.20, delta=0.10, alpha=1.0 / 3.0, A=1.0, productivity=None):
    """Simulate T = steps periods, returning (capital, output, investment, consumption).

    - capital has length (steps + 1): opening stocks at dates t = 0, 1, ..., steps.
    - output, investment, consumption each have length (steps): flows in periods t = 0, ..., steps - 1.
    """
    if k0 < 0:
        raise ValueError("Initial capital k0 must be non-negative.")
    if s < 0.0 or s > 1.0:
        raise ValueError("Saving rate s must be a decimal between 0 and 1 (e.g. 0.20 for 20%).")
    if delta <= 0.0 or delta > 1.0:
        raise ValueError("Depreciation rate delta must lie in (0, 1].")
    if alpha <= 0.0 or alpha >= 1.0:
        raise ValueError("Capital share alpha must lie strictly between 0 and 1.")

    # Build one productivity value A_t for each flow period (0 .. steps - 1)
    if productivity is None:
        tech_path = np.full(steps, float(A))
    else:
        tech_path = np.asarray(productivity, dtype=float)
        if tech_path.shape != (steps,):
            raise ValueError("productivity must supply exactly one value per flow period (length == steps).")
        if (tech_path <= 0.0).any():
            raise ValueError("All productivity levels must be strictly positive.")

    # Allocate stock array (steps + 1 dates) and flow arrays (steps periods)
    capital = np.zeros(steps + 1)
    output = np.zeros(steps)
    investment = np.zeros(steps)
    consumption = np.zeros(steps)

    # Set inherited opening capital at date 0, then step forward one year at a time
    capital[0] = float(k0)
    for t in range(steps):
        output[t] = production(capital[t], tech_path[t], alpha)
        investment[t] = s * output[t]
        consumption[t] = (1.0 - s) * output[t]
        capital[t + 1] = capital_next(capital[t], output[t], s, delta)

    return capital, output, investment, consumption
