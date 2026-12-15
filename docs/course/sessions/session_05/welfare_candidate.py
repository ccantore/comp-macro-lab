"""AI-suggested log-utility Consumption-Equivalent Welfare function for Session 5's audit.

Generated from a vague prompt without explicit date-indexing or boundary-tail specifications:
  - BUG 1 discounts Year 0 by beta**1 instead of beta**0 = 1 (1-based vs. 0-based dates).
  - BUG 2 omits the post-horizon steady-state geometric tail from date T onward.
Commit the unmodified file in Git before repairing BUG 1 and BUG 2.
"""

import numpy as np


def ce_welfare_ai(c_path, c_terminal, c_base, beta=0.96):
    """Return log-utility Consumption-Equivalent Welfare change (%) vs. constant c_base."""
    c_arr = np.asarray(c_path, dtype=float)
    steps = len(c_arr)

    # Discount each simulated period t and add the post-horizon steady-state tail
    exponents = np.arange(1, steps + 1)                    # BUG 1: starts exponents at 1 instead of Year 0!
    weights = beta ** exponents
    finite_sum = float(np.sum(weights * np.log(c_arr)))

    tail = 0.0                                             # BUG 2: omits the post-horizon steady-state geometric tail!
    w_new = finite_sum + tail

    # Convert lifetime log utility W_new into permanent % change relative to c_base
    gross_ratio = np.exp((1.0 - beta) * w_new) / float(c_base)
    return float(100.0 * (gross_ratio - 1.0))
