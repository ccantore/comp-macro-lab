"""Beginner-readable pure-NumPy Optimizing Ramsey sequence-space solver (v4 shared module).

Used in Sessions 6-8 (Act II), Session 12 (Final Integrated Policy Lab), and the Track 2 project.
Requires zero SciPy: solves the (steps - 1) interior Euler equations via damped Newton (np.linalg.solve).
"""

from pathlib import Path
import sys
import numpy as np

# Ensure Session 3's solow.py and Session 5's welfare.py are importable
_SESSIONS_DIR = Path(__file__).resolve().parents[1]
for _sub in ("session_05", "session_03"):
    _p = str(_SESSIONS_DIR / _sub)
    if _p not in sys.path:
        sys.path.insert(0, _p)

from solow import simulate_solow
from welfare import modified_golden_rule_capital, modified_golden_rule_saving


def ramsey_flows_and_euler(capital, tech_path, beta=0.96, sigma=1.0, delta=0.10, alpha=1.0 / 3.0):
    """Given T + 1 dated capital stocks, return (output, investment, consumption, euler_residuals).

    - capital has length T + 1 (dates 0 .. T).
    - output, investment, consumption have length T (periods 0 .. T - 1).
    - euler_residuals has length T - 1 (linking c[t] and c[t+1] via capital[1:-1] at dates 1 .. T - 1).
    """
    k_open = capital[:-1]
    k_next = capital[1:]

    output = tech_path * (k_open ** alpha)
    investment = k_next - (1.0 - delta) * k_open
    consumption = output - investment

    # Next period's marginal product MPK_{t+1} uses opening capital of period t+1: capital[1:-1]
    mpk_next = alpha * tech_path[1:] * (capital[1:-1] ** (alpha - 1.0))
    gross_return_next = 1.0 - delta + mpk_next
    euler_rhs = beta * ((consumption[1:] / consumption[:-1]) ** (-sigma)) * gross_return_next
    euler_residuals = euler_rhs - 1.0
    return output, investment, consumption, euler_residuals


def simulate_ramsey(
    k0,
    steps=80,
    beta=0.96,
    sigma=1.0,
    delta=0.10,
    alpha=1.0 / 3.0,
    A=1.0,
    productivity=None,
    k_terminal=None,
):
    """Solve the deterministic Ramsey transition path in pure NumPy over T = steps periods.

    Returns (capital, output, investment, consumption, euler_residuals).
    """
    if k0 <= 0.0:
        raise ValueError("Initial capital k0 must be strictly positive in Ramsey.")
    if steps < 4:
        raise ValueError("steps must be at least 4.")

    if productivity is None:
        tech_path = np.full(steps, float(A))
    else:
        tech_path = np.asarray(productivity, dtype=float)
        if tech_path.shape != (steps,):
            raise ValueError("productivity must have length == steps.")
        if (tech_path <= 0.0).any():
            raise ValueError("All productivity values must be positive.")

    if k_terminal is None:
        k_terminal = modified_golden_rule_capital(beta, delta, alpha, A=float(tech_path[-1]))

    # Initialize from a smooth constant-saving path so initial consumption is positive everywhere
    s_init = modified_golden_rule_saving(beta, delta, alpha)
    capital, _, _, _ = simulate_solow(
        k0=float(k0), steps=steps, s=s_init, delta=delta, alpha=alpha, productivity=tech_path
    )
    capital[-1] = float(k_terminal)
    _, _, c_init, _ = ramsey_flows_and_euler(capital, tech_path, beta, sigma, delta, alpha)
    if (c_init <= 0.0).any():
        capital = np.geomspace(float(k0), float(k_terminal), steps + 1)
        _, _, c_init, _ = ramsey_flows_and_euler(capital, tech_path, beta, sigma, delta, alpha)
        if (c_init <= 0.0).any():
            raise ValueError("k_terminal cannot be reached with positive consumption in steps periods.")

    # Damped Newton loop on the (steps - 1) interior stocks capital[1:-1]
    n_interior = steps - 1
    eps = 1e-7
    for _ in range(50):
        _, _, c_curr, res = ramsey_flows_and_euler(capital, tech_path, beta, sigma, delta, alpha)
        max_err = float(np.max(np.abs(res)))
        if max_err < 1e-12:
            break

        jacobian = np.zeros((n_interior, n_interior))
        for j in range(n_interior):
            perturbed = capital.copy()
            perturbed[j + 1] = perturbed[j + 1] + eps
            _, _, _, res_pert = ramsey_flows_and_euler(perturbed, tech_path, beta, sigma, delta, alpha)
            jacobian[:, j] = (res_pert - res) / eps

        newton_step = np.linalg.solve(jacobian, -res)

        # Backtrack step size if needed to keep all capital and consumption strictly positive
        accepted = False
        step_size = 1.0
        while step_size > 1e-8:
            candidate = capital.copy()
            candidate[1:-1] = candidate[1:-1] + step_size * newton_step
            if (candidate > 0.0).all():
                _, _, c_cand, res_cand = ramsey_flows_and_euler(candidate, tech_path, beta, sigma, delta, alpha)
                if (c_cand > 0.0).all() and np.isfinite(res_cand).all():
                    if float(np.max(np.abs(res_cand))) < max_err:
                        capital = candidate
                        accepted = True
                        break
            step_size = 0.5 * step_size
        if not accepted:
            break

    output, investment, consumption, euler_residuals = ramsey_flows_and_euler(
        capital, tech_path, beta, sigma, delta, alpha
    )
    if (
        (not np.isfinite(consumption).all())
        or (consumption <= 0.0).any()
        or (not np.isfinite(euler_residuals).all())
        or float(np.max(np.abs(euler_residuals))) >= 1e-8
    ):
        raise RuntimeError("simulate_ramsey failed to converge with positive consumption.")
    return capital, output, investment, consumption, euler_residuals
