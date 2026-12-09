"""AI-generated candidate AR(1) productivity generator with impact-damping and log-vs-level bugs.

Used in Session 8 Block 5 (AR(1) Persistence & Log-vs-Level Audit).
Notice that at zero shocks (steady state), this function returns exact A == 1.0 with zero errors,
yet violates two fundamental macroeconomic invariants on nonzero shocks:
  - BUG 1 multiplies persistence rho_z onto today's innovation sigma_z * eps[t+1], artificially shrinking
    initial shock impact whenever rho_z < 1 (confounding persistence rho_z with shock scale sigma_z!).
  - BUG 2 linearizes level productivity as 1 + z instead of exact exponential level TFP, breaking ln(A_t) == z_t and
    producing economically impossible NEGATIVE productivity A_t < 0 under severe downturns!
Commit the unmodified file in Git before repairing BUG 1 and BUG 2.
"""

import numpy as np


def ar1_productivity_ai(steps, rho_z=0.90, sigma_z=0.025, innovations=None, seed=2026, z0=0.0):
    """Return (z_path, productivity) for an AR(1) log-productivity process over steps periods."""
    if innovations is None:
        rng = np.random.default_rng(seed)
        eps = rng.standard_normal(steps)
        eps[0] = 0.0
    else:
        eps = np.asarray(innovations, dtype=float)

    z_path = np.zeros(steps)
    z_path[0] = float(z0)
    for t in range(steps - 1):
        z_path[t + 1] = rho_z * (z_path[t] + sigma_z * eps[t + 1])  # BUG 1: multiplies persistence rho_z onto today's new shock!

    productivity = 1.0 + z_path                                     # BUG 2: linearizes 1 + z instead of exact exponential TFP!
    return z_path, productivity
