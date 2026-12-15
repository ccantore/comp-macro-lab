"""AI-suggested Solow simulator for Session 3's Economist-in-the-Loop audit.

Contains two classic macroeconomic bugs (stock-vs-flow saving base and array-slice timing).
Commit the unmodified file in Git before repairing BUG 1 and BUG 2.
"""

import numpy as np


def simulate_solow_ai(k0, steps, s=0.20, delta=0.10, alpha=1.0 / 3.0):
    """Return (capital, output) over steps transitions starting from opening capital k0."""
    capital = np.zeros(steps + 1)
    capital[0] = float(k0)

    for t in range(steps):
        k = capital[t]
        y = k ** alpha
        investment = s * k                      # BUG 1: saves fraction s of capital stock k!
        capital[t + 1] = (1.0 - delta) * k + investment

    # Compute period output for t = 0, 1, ..., steps - 1 from opening capital
    output = capital[1:] ** alpha               # BUG 2: slices end-of-year capital[1:]!
    return capital, output
