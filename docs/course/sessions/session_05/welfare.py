"""Beginner-friendly intertemporal utility, Modified Golden Rule, and CE welfare module (v4).

Used in Sessions 5-8 (Act II), Session 12 (Final Integrated Policy Lab), and the Track 2 project.
"""

import numpy as np


def period_utility(c, sigma=1.0):
    """CRRA period utility u(c): log(c) when sigma == 1, else (c^(1 - sigma) - 1) / (1 - sigma)."""
    c_arr = np.asarray(c, dtype=float)
    if (c_arr <= 0.0).any():
        raise ValueError("Consumption c must be strictly positive.")
    if sigma <= 0.0:
        raise ValueError("Risk-aversion / curvature parameter sigma must be positive.")

    if np.isclose(sigma, 1.0):
        return np.log(c_arr)
    return (c_arr ** (1.0 - sigma) - 1.0) / (1.0 - sigma)


def modified_golden_rule_capital(beta, delta, alpha, A=1.0):
    """Steady-state capital k*_mod where beta * (1 - delta + MPK) == 1."""
    if beta <= 0.0 or beta >= 1.0:
        raise ValueError("Discount factor beta must lie strictly between 0 and 1.")
    rho = 1.0 / beta - 1.0
    required_mpk = delta + rho
    return ((alpha * A) / required_mpk) ** (1.0 / (1.0 - alpha))


def modified_golden_rule_saving(beta, delta, alpha):
    """Steady-state saving share s_mod = (delta * k*_mod) / y*_mod = (alpha * delta) / (delta + rho)."""
    if beta <= 0.0 or beta >= 1.0:
        raise ValueError("Discount factor beta must lie strictly between 0 and 1.")
    rho = 1.0 / beta - 1.0
    return (alpha * delta) / (delta + rho)


def lifetime_utility(c_path, c_terminal, beta=0.96, sigma=1.0):
    """Infinite-horizon discounted utility: finite transition sum (0..T-1) plus steady-state tail (T..inf)."""
    if beta <= 0.0 or beta >= 1.0:
        raise ValueError("Discount factor beta must lie strictly between 0 and 1.")

    c_arr = np.asarray(c_path, dtype=float)
    steps = len(c_arr)
    dates = np.arange(steps)
    weights = beta ** dates

    # Sum discounted utilities over simulated years 0 .. steps - 1
    transition_utils = float(np.sum(weights * period_utility(c_arr, sigma=sigma)))

    # Add geometric steady-state tail from date T = steps to infinity: sum_{t=T}^inf beta^t = beta^T / (1 - beta)
    tail_weight = (beta ** steps) / (1.0 - beta)
    tail_utils = float(tail_weight * period_utility(c_terminal, sigma=sigma))
    return transition_utils + tail_utils


def ce_welfare_gain(c_path, c_terminal, c_base, beta=0.96, sigma=1.0):
    """Consumption-Equivalent Welfare change lambda_CE (%) relative to constant baseline consumption c_base."""
    w_new = lifetime_utility(c_path, c_terminal, beta=beta, sigma=sigma)

    # Invert lifetime utility of permanent consumption (1 + lambda_CE) * c_base
    if np.isclose(sigma, 1.0):
        gross_ratio = np.exp((1.0 - beta) * w_new) / float(c_base)
    else:
        inside = 1.0 + (1.0 - sigma) * (1.0 - beta) * w_new
        gross_ratio = (inside ** (1.0 / (1.0 - sigma))) / float(c_base)

    return float(100.0 * (gross_ratio - 1.0))
