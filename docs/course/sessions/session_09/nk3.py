"""Beginner-readable pure-NumPy 3-equation New Keynesian sequence-space solver (v4 shared module).

Used in Sessions 9-10 (Act III) and Session 12 (Final Integrated Policy Lab).
All output gaps, inflation rates, and interest rates are measured in annual percentage points (% / pp).
Requires zero SciPy: solves the 2 * steps forward-looking IS and Phillips Curve system via np.linalg.solve.
"""

import numpy as np


def taylor_principle_holds(phi_pi=1.50, phi_y=0.25, beta=0.96, sigma=1.0, kappa=0.25):
    """Return True when the Taylor rule uniquely anchors forward-looking expectations (determinacy).

    Checks both the Bullard-Mitra (2002) algebraic condition and that both eigenvalues
    of the 2x2 forward transition matrix lie strictly outside the unit circle.
    """
    if phi_pi < 0.0 or phi_y < 0.0:
        return False
    margin = kappa * (phi_pi - 1.0) + (1.0 - beta) * phi_y
    if margin <= 1e-10:
        return False

    a0 = np.array([[1.0 + phi_y / sigma, phi_pi / sigma], [-kappa, 1.0]])
    a1 = np.array([[1.0, 1.0 / sigma], [0.0, beta]])
    forward_matrix = np.linalg.solve(a1, a0)
    eig_moduli = np.abs(np.linalg.eigvals(forward_matrix))
    return bool((eig_moduli > 1.0 + 1e-9).all())


def nk_rates_and_residuals(
    y_gap,
    inflation,
    demand_shock,
    cost_push_shock,
    beta=0.96,
    sigma=1.0,
    kappa=0.25,
    phi_pi=1.50,
    phi_y=0.25,
    r_star=2.0,
    y_terminal=0.0,
    pi_terminal=0.0,
):
    """Given T dated output-gap and inflation values (% / pp), return rates and equation residuals.

    Returns (i_nominal, r_real, is_residuals, nkpc_residuals), each of length T.
    """
    steps = len(y_gap)

    # One-step-ahead expectations E_t[y_{t+1}] and E_t[pi_{t+1}], anchored at date T
    y_next = np.zeros(steps)
    y_next[:-1] = y_gap[1:]
    y_next[-1] = float(y_terminal)

    pi_next = np.zeros(steps)
    pi_next[:-1] = inflation[1:]
    pi_next[-1] = float(pi_terminal)

    # Central bank Taylor rule and ex-ante Fisher real interest rate r_t = i_t - E_t[pi_{t+1}]
    i_nominal = r_star + phi_pi * inflation + phi_y * y_gap
    r_real = i_nominal - pi_next

    # Dynamic IS and forward-looking New Keynesian Phillips Curve residuals (0.0 in equilibrium)
    is_rhs = y_next - (1.0 / sigma) * (r_real - r_star) + demand_shock
    nkpc_rhs = beta * pi_next + kappa * y_gap + cost_push_shock

    is_residuals = y_gap - is_rhs
    nkpc_residuals = inflation - nkpc_rhs
    return i_nominal, r_real, is_residuals, nkpc_residuals


def simulate_nk(
    steps=40,
    demand_shock=None,
    cost_push_shock=None,
    beta=0.96,
    sigma=1.0,
    kappa=0.25,
    phi_pi=1.50,
    phi_y=0.25,
    r_star=2.0,
    y_terminal=0.0,
    pi_terminal=0.0,
    check_determinacy=True,
):
    """Solve the 3-equation New Keynesian sequence-space path in pure NumPy over T = steps periods.

    Returns (y_gap, inflation, i_nominal, r_real, is_residuals, nkpc_residuals).
    """
    if steps < 4:
        raise ValueError("steps must be at least 4.")
    if beta <= 0.0 or beta >= 1.0:
        raise ValueError("Discount factor beta must lie strictly in (0, 1).")
    if sigma <= 0.0 or kappa <= 0.0:
        raise ValueError("Curvature sigma and Phillips slope kappa must be strictly positive.")

    if check_determinacy and not taylor_principle_holds(
        phi_pi=phi_pi, phi_y=phi_y, beta=beta, sigma=sigma, kappa=kappa
    ):
        raise ValueError(
            "Taylor Principle violated: expectations are not uniquely anchored under (phi_pi, phi_y)."
        )

    if demand_shock is None:
        u_d = np.zeros(steps)
    else:
        u_d = np.asarray(demand_shock, dtype=float)
        if u_d.shape != (steps,):
            raise ValueError("demand_shock must have length == steps.")

    if cost_push_shock is None:
        u_s = np.zeros(steps)
    else:
        u_s = np.asarray(cost_push_shock, dtype=float)
        if u_s.shape != (steps,):
            raise ValueError("cost_push_shock must have length == steps.")

    # Evaluate baseline residuals at zero gaps/inflation, then build the exact 2T x 2T linear matrix
    zero_vec = np.zeros(steps)
    _, _, is0, nkpc0 = nk_rates_and_residuals(
        zero_vec,
        zero_vec,
        u_d,
        u_s,
        beta=beta,
        sigma=sigma,
        kappa=kappa,
        phi_pi=phi_pi,
        phi_y=phi_y,
        r_star=r_star,
        y_terminal=y_terminal,
        pi_terminal=pi_terminal,
    )
    res0 = np.concatenate([is0, nkpc0])
    jacobian = np.zeros((2 * steps, 2 * steps))

    for j in range(steps):
        unit = np.zeros(steps)
        unit[j] = 1.0

        _, _, is_y, nkpc_y = nk_rates_and_residuals(
            unit,
            zero_vec,
            u_d,
            u_s,
            beta=beta,
            sigma=sigma,
            kappa=kappa,
            phi_pi=phi_pi,
            phi_y=phi_y,
            r_star=r_star,
            y_terminal=y_terminal,
            pi_terminal=pi_terminal,
        )
        jacobian[:steps, j] = is_y - is0
        jacobian[steps:, j] = nkpc_y - nkpc0

        _, _, is_p, nkpc_p = nk_rates_and_residuals(
            zero_vec,
            unit,
            u_d,
            u_s,
            beta=beta,
            sigma=sigma,
            kappa=kappa,
            phi_pi=phi_pi,
            phi_y=phi_y,
            r_star=r_star,
            y_terminal=y_terminal,
            pi_terminal=pi_terminal,
        )
        jacobian[:steps, steps + j] = is_p - is0
        jacobian[steps:, steps + j] = nkpc_p - nkpc0

    solution = np.linalg.solve(jacobian, -res0)
    y_gap = solution[:steps]
    inflation = solution[steps:]

    i_nominal, r_real, is_residuals, nkpc_residuals = nk_rates_and_residuals(
        y_gap,
        inflation,
        u_d,
        u_s,
        beta=beta,
        sigma=sigma,
        kappa=kappa,
        phi_pi=phi_pi,
        phi_y=phi_y,
        r_star=r_star,
        y_terminal=y_terminal,
        pi_terminal=pi_terminal,
    )
    max_err = max(float(np.max(np.abs(is_residuals))), float(np.max(np.abs(nkpc_residuals))))
    if (not np.isfinite(max_err)) or max_err >= 1e-10:
        raise RuntimeError("simulate_nk failed to satisfy Dynamic IS and NKPC residuals.")
    return y_gap, inflation, i_nominal, r_real, is_residuals, nkpc_residuals
