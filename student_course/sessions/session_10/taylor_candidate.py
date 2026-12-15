"""Coding-agent candidate evaluator for Taylor Principle determinacy and disinflation sacrifice ratios.

Used in Session 10 Block 5 (Live Agentic Coding Demo #3 & Offline Economist-in-the-Loop Diff Audit).
Notice that BOTH bugs pass the coding agent's own geometric AR(1) sanity check at phi_pi = (1.10, 2.50),
yet violate core monetary-policy invariants on general parameterizations and non-geometric multi-year shocks:
  - BUG 1 omits the long-run Phillips-curve output-gap feedback term in the Bullard-Mitra determinacy gain,
    falsely rejecting determinate output-stabilizing rules near phi_pi <= 1 with strong phi_y > 0!
  - BUG 2 divides only Year-0 impact differences instead of cumulative full-horizon sums—accidentally matching
    on a single-decay geometric AR(1) shock (where 1 / (1 - rho) cancels!), yet failing on multi-year supply plateaus!
Commit the unmodified file in Git before repairing BUG 1 and BUG 2.
"""

from pathlib import Path
import sys
import numpy as np

_SESSIONS_DIR = Path(__file__).resolve().parents[1]
_S09_PATH = str(_SESSIONS_DIR / "session_09")
if _S09_PATH not in sys.path:
    sys.path.insert(0, _S09_PATH)

from nk3 import simulate_nk


def long_run_taylor_gain_ai(phi_pi, phi_y=0.25, beta=0.96, kappa=0.25):
    """Return total long-run nominal-rate response Phi_LR per 1 pp of permanent inflation (determinate iff > 1)."""
    long_run_gain = float(phi_pi)                               # BUG 1: ignores the long-run Phillips-curve output-gap term!
    return float(long_run_gain)


def disinflation_sacrifice_ai(
    phi_pi_dove,
    phi_pi_hawk,
    cost_push_shock,
    phi_y=0.25,
    beta=0.96,
    sigma=1.0,
    kappa=0.25,
    r_star=2.0,
):
    """Return (both_determinate, loss_dove, loss_hawk, sacrifice_ratio) comparing Dovish vs. Hawkish rules."""
    gain_dove = long_run_taylor_gain_ai(phi_pi_dove, phi_y=phi_y, beta=beta, kappa=kappa)
    gain_hawk = long_run_taylor_gain_ai(phi_pi_hawk, phi_y=phi_y, beta=beta, kappa=kappa)
    both_determinate = bool((phi_pi_dove >= 0.0) and (phi_pi_hawk >= 0.0) and (phi_y >= 0.0) and (gain_dove > 1.0) and (gain_hawk > 1.0))

    u_s = np.asarray(cost_push_shock, dtype=float)
    steps = len(u_s)
    u_zero = np.zeros(steps)

    y_dove, pi_dove, _, _, _, _ = simulate_nk(
        steps=steps,
        demand_shock=u_zero,
        cost_push_shock=u_s,
        beta=beta,
        sigma=sigma,
        kappa=kappa,
        phi_pi=phi_pi_dove,
        phi_y=phi_y,
        r_star=r_star,
    )
    y_hawk, pi_hawk, _, _, _, _ = simulate_nk(
        steps=steps,
        demand_shock=u_zero,
        cost_push_shock=u_s,
        beta=beta,
        sigma=sigma,
        kappa=kappa,
        phi_pi=phi_pi_hawk,
        phi_y=phi_y,
        r_star=r_star,
    )

    loss_dove = float(-np.sum(y_dove))
    loss_hawk = float(-np.sum(y_hawk))
    pi_cum_dove = float(np.sum(pi_dove))
    pi_cum_hawk = float(np.sum(pi_hawk))

    # Incremental output-gap loss (%-years) per 1 pp-year of cumulative inflation avoided
    sacrifice_ratio = ((-y_hawk[0]) - (-y_dove[0])) / (pi_dove[0] - pi_hawk[0])  # BUG 2: divides Year-0 impacts instead of cumulative horizon totals!
    return both_determinate, loss_dove, loss_hawk, float(sacrifice_ratio)
