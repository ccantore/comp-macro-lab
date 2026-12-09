"""Beginner-readable pure-NumPy AR(1) productivity & stochastic Ramsey RBC module (v4 Session 8).

Closes the Act I-II core arc by connecting persistent AR(1) productivity shocks
to Session 2's China & Italy WDI consumption and investment volatility ratios.
"""

from pathlib import Path
import sys
import numpy as np

# Ensure Session 5's welfare.py and Session 6's ramsey.py are importable
_SESSIONS_DIR = Path(__file__).resolve().parents[1]
for _sub in ("session_06", "session_05", "session_03"):
    _p = str(_SESSIONS_DIR / _sub)
    if _p not in sys.path:
        sys.path.insert(0, _p)

from welfare import modified_golden_rule_capital
from ramsey import simulate_ramsey


def simulate_ar1_productivity(steps, rho_z=0.90, sigma_z=0.025, innovations=None, seed=2026, z0=0.0):
    """Simulate log productivity z[t+1] = rho_z * z[t] + sigma_z * eps[t+1] and level A[t] = exp(z[t]).

    Returns (z_path, productivity, eps) — each of length steps.
    """
    if steps < 2:
        raise ValueError("steps must be at least 2.")
    if rho_z < 0.0 or rho_z >= 1.0:
        raise ValueError("Persistence rho_z must lie in [0, 1).")
    if sigma_z < 0.0:
        raise ValueError("Shock scale sigma_z must be non-negative.")

    if innovations is None:
        rng = np.random.default_rng(seed)
        eps = rng.standard_normal(steps)
        eps[0] = 0.0
    else:
        eps = np.asarray(innovations, dtype=float)
        if eps.shape != (steps,):
            raise ValueError("innovations must have length == steps.")

    z_path = np.zeros(steps)
    z_path[0] = float(z0)
    for t in range(steps - 1):
        z_path[t + 1] = rho_z * z_path[t] + sigma_z * eps[t + 1]

    productivity = np.exp(z_path)
    return z_path, productivity, eps


def simulate_stochastic_ramsey(
    z_path,
    rho_z=0.90,
    horizon=60,
    k0=None,
    beta=0.96,
    sigma=1.0,
    delta=0.10,
    alpha=1.0 / 3.0,
):
    """Simulate Optimizing Ramsey under unanticipated AR(1) shocks via a rolling certainty-equivalent approximation.

    In each year t, households observe opening capital[t] and current log productivity z_path[t],
    forecast E_t[z_{t+h}] = (rho_z ** h) * z_path[t], and choose optimal (consumption[t], capital[t+1])
    before next year's surprise innovation arrives.
    """
    z_arr = np.asarray(z_path, dtype=float)
    steps = len(z_arr)
    k_ss = modified_golden_rule_capital(beta=beta, delta=delta, alpha=alpha, A=1.0)
    if k0 is None:
        k0 = k_ss

    capital = np.zeros(steps + 1)
    output = np.zeros(steps)
    investment = np.zeros(steps)
    consumption = np.zeros(steps)
    capital[0] = float(k0)

    h_grid = np.arange(horizon)
    for t in range(steps):
        forecast_A = np.exp(z_arr[t] * (rho_z ** h_grid))
        k_sub, y_sub, i_sub, c_sub, _ = simulate_ramsey(
            k0=capital[t],
            steps=horizon,
            beta=beta,
            sigma=sigma,
            delta=delta,
            alpha=alpha,
            productivity=forecast_A,
            k_terminal=k_ss,
        )
        capital[t + 1] = k_sub[1]
        output[t] = y_sub[0]
        investment[t] = i_sub[0]
        consumption[t] = c_sub[0]

    return capital, output, investment, consumption


def growth_volatility_ratios(output, consumption, investment):
    """Return (std_gdp_growth_pct, std_cons_over_gdp, std_inv_over_gdp) using sample std (ddof=1)."""
    gy = 100.0 * (output[1:] / output[:-1] - 1.0)
    gc = 100.0 * (consumption[1:] / consumption[:-1] - 1.0)
    gi = 100.0 * (investment[1:] / investment[:-1] - 1.0)

    std_y = float(np.std(gy, ddof=1))
    std_c = float(np.std(gc, ddof=1))
    std_i = float(np.std(gi, ddof=1))
    return std_y, std_c / std_y, std_i / std_y
