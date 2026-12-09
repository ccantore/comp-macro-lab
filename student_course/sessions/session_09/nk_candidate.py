"""Coding-agent candidate patch extending nk3.py with Taylor-rule interest-rate smoothing rho_i.

Used in Session 9 Block 5 (Live Agentic Coding Demo #2 & Offline Economist-in-the-Loop Diff Audit).
Notice that BOTH bugs pass a zero-shock steady-state check (res == 0 when y_gap == 0 and inflation == 0!),
yet violate core monetary-economics invariants on dynamic paths:
  - BUG 1 adds the full current target rate on top of the lagged interest-rate gap instead of weighting
    lagged and target rates by rho_i and (1 - rho_i), inflating the long-run Taylor response by 1 / (1 - rho_i)!
  - BUG 2 subtracts current-period inflation instead of expected next-period inflation in the Fisher real
    interest rate entering the Dynamic IS curve!
Commit the unmodified file in Git before repairing BUG 1 and BUG 2.
"""

import numpy as np


def nk_inertial_residuals_ai(
    y_gap,
    inflation,
    demand_shock,
    cost_push_shock,
    rho_i=0.75,
    beta=0.96,
    sigma=1.0,
    kappa=0.25,
    phi_pi=1.50,
    phi_y=0.25,
    r_star=2.0,
    y_terminal=0.0,
    pi_terminal=0.0,
):
    """Return (i_nominal, r_real, is_residuals, nkpc_residuals) under an inertial Taylor rule."""
    steps = len(y_gap)

    y_next = np.zeros(steps)
    y_next[:-1] = y_gap[1:]
    y_next[-1] = float(y_terminal)

    pi_next = np.zeros(steps)
    pi_next[:-1] = inflation[1:]
    pi_next[-1] = float(pi_terminal)

    # Target policy rate i*_t and inertial smoothing starting from i_{-1} = r_star
    i_target = r_star + phi_pi * inflation + phi_y * y_gap
    i_nominal = np.zeros(steps)
    prev_i = float(r_star)
    for t in range(steps):
        i_nominal[t] = rho_i * (prev_i - r_star) + i_target[t]  # BUG 1: adds full target rate instead of partial-adjustment weights!
        prev_i = i_nominal[t]

    # Fisher real interest rate entering household intertemporal saving in Dynamic IS
    r_real = i_nominal - inflation                              # BUG 2: subtracts period-t inflation instead of expected period-(t+1) inflation!

    is_rhs = y_next - (1.0 / sigma) * (r_real - r_star) + demand_shock
    nkpc_rhs = beta * pi_next + kappa * y_gap + cost_push_shock

    is_residuals = y_gap - is_rhs
    nkpc_residuals = inflation - nkpc_rhs
    return i_nominal, r_real, is_residuals, nkpc_residuals
