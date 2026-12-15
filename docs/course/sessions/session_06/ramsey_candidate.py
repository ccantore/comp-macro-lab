"""Coding-agent candidate patch extending Ramsey's Euler residual with a capital tax path tau_k_path.

Used in Session 6 Block 5 (Live Agentic Coding Demo #1 & Offline Economist-in-the-Loop Diff Audit).
Notice that BOTH bugs pass a flat steady-state test (res == 0 when k and tau_k are constant!),
yet fail on any dynamic transition path:
  - BUG 1 taxes next year's capital return using period-t tax rates instead of period-(t+1) tax rates.
  - BUG 2 evaluates next year's MPK_{t+1} at period-t opening capital instead of period-(t+1) interior capital.
Commit the unmodified file in Git before repairing BUG 1 and BUG 2.
"""

import numpy as np


def ramsey_tax_euler_ai(capital, tech_path, tau_k_path, beta=0.96, sigma=1.0, delta=0.10, alpha=1.0 / 3.0):
    """Return the (T - 1) Euler residuals with capital-income tax rate tau_k_path (rebated lump-sum)."""
    k_open = capital[:-1]
    k_next = capital[1:]

    # Lump-sum tax rebate leaves aggregate resource accounting c_t = y_t - i_t unchanged
    output = tech_path * (k_open ** alpha)
    investment = k_next - (1.0 - delta) * k_open
    consumption = output - investment

    # After-tax marginal product of capital in period t + 1 (for t = 0, 1, ..., T - 2)
    tax_slice = tau_k_path[:-1]                            # BUG 1: uses period-t tax slice instead of period-(t+1)!
    k_mpk_slice = capital[:-2]                             # BUG 2: uses period-t opening capital instead of interior k_{t+1}!
    after_tax_mpk_next = (1.0 - tax_slice) * alpha * tech_path[1:] * (k_mpk_slice ** (alpha - 1.0))

    gross_return_next = 1.0 - delta + after_tax_mpk_next
    euler_rhs = beta * ((consumption[1:] / consumption[:-1]) ** (-sigma)) * gross_return_next
    return euler_rhs - 1.0
