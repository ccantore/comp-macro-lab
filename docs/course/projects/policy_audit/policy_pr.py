"""AI-drafted policy evaluator for a public infrastructure program.

Used in Session 11 (AI-Assisted Policy Extension & Reproducibility Lab).
Evaluates a permanent public-infrastructure fiscal outlay (g_public = 0.12 from Year 0 onward,
covering both construction and ongoing maintenance) that lifts total factor productivity
by +8% (A_reform = 1.08) after a 3-year construction phase (t >= 3).

Notice why a naive 'Run All' check is NOT enough:
  - Unmodified code obeys Y_t = C_t + I_t + G_t cleanly, converges to < 1e-14 Euler residual,
    and hits the exact post-reform steady state (+2.01%)!
  - Yet policy_memo.txt pastes steady-state +2.01% into the Year-0 impact line (-5.26 pp mismatch),
    AND two realistic modeling assumptions reverse the welfare verdict from -0.89% (REJECT)
    to +1.35% (APPROVE):
      * ASSUMPTION 1 delays fiscal outlays until post-construction (g_path[t_build:] = g_public)
        instead of funding infrastructure starting in Year 0 (t >= 0).
      * ASSUMPTION 2 scores welfare with an undiscounted 80-year simple average instead of
        discounted infinite-horizon Consumption-Equivalent Welfare (lambda_CE).
Commit unmodified projects/policy_audit/ in local Git BEFORE running or editing anything!
"""

from pathlib import Path
import sys
import numpy as np

# Locate course sessions so shared Act I-II modules (solow.py, welfare.py) are importable
_COURSE_ROOT = Path(__file__).resolve().parents[2]
for _folder in ("session_05", "session_03"):
    _mod_dir = str(_COURSE_ROOT / "sessions" / _folder)
    if _mod_dir not in sys.path:
        sys.path.insert(0, _mod_dir)

from solow import simulate_solow
from welfare import ce_welfare_gain, modified_golden_rule_capital, modified_golden_rule_saving


def infrastructure_tech_path(steps=80, a_base=1.00, a_reform=1.08, t_build=3):
    """Return TFP path: a_base during construction years 0 .. t_build - 1, then a_reform for t >= t_build."""
    tech_path = np.full(steps, float(a_base))
    tech_path[t_build:] = float(a_reform)
    return tech_path


def infrastructure_spending_path(steps=80, g_public=0.12, t_build=3):
    """Return annual public infrastructure outlay G_t across periods 0 .. steps - 1."""
    g_path = np.zeros(steps, dtype=float)
    g_path[t_build:] = float(g_public)                          # ASSUMPTION 1: delays fiscal cost until post-construction t >= t_build instead of funding from Year 0!
    return g_path


def private_consumption(output, investment, g_path):
    """Aggregate resource constraint: private consumption after investment and public spending."""
    return output - investment - g_path


def public_ramsey_flows_and_euler(
    capital,
    tech_path,
    g_path,
    beta=0.96,
    sigma=1.0,
    delta=0.10,
    alpha=1.0 / 3.0,
):
    """Given T + 1 capital stocks, return (output, investment, consumption, euler_residuals)."""
    k_open = capital[:-1]
    k_next = capital[1:]

    output = tech_path * (k_open ** alpha)
    investment = k_next - (1.0 - delta) * k_open
    consumption = private_consumption(output, investment, g_path)

    mpk_next = alpha * tech_path[1:] * (capital[1:-1] ** (alpha - 1.0))
    gross_return_next = 1.0 - delta + mpk_next
    euler_rhs = beta * ((consumption[1:] / consumption[:-1]) ** (-sigma)) * gross_return_next
    euler_residuals = euler_rhs - 1.0
    return output, investment, consumption, euler_residuals


def welfare_score_pr(c_path, c_star_new, c_base, beta=0.96, sigma=1.0):
    """Return transition-inclusive Consumption-Equivalent Welfare change lambda_CE (%)."""
    c_arr = np.asarray(c_path, dtype=float)
    return float(100.0 * np.mean(c_arr / float(c_base) - 1.0))  # ASSUMPTION 2: undiscounted simple average instead of discounted CE welfare!


def evaluate_infrastructure_pr(
    steps=80,
    a_base=1.00,
    a_reform=1.08,
    g_public=0.12,
    t_build=3,
    beta=0.96,
    sigma=1.0,
    delta=0.10,
    alpha=1.0 / 3.0,
):
    """Solve the Optimizing Ramsey transition for the public infrastructure program and return a summary dict."""
    k0 = modified_golden_rule_capital(beta=beta, delta=delta, alpha=alpha, A=a_base)
    y_base = a_base * (k0 ** alpha)
    c_base = y_base - delta * k0

    tech_path = infrastructure_tech_path(steps=steps, a_base=a_base, a_reform=a_reform, t_build=t_build)
    g_path = infrastructure_spending_path(steps=steps, g_public=g_public, t_build=t_build)
    k_star_new = modified_golden_rule_capital(beta=beta, delta=delta, alpha=alpha, A=a_reform)

    s_init = modified_golden_rule_saving(beta=beta, delta=delta, alpha=alpha)
    capital, _, _, _ = simulate_solow(
        k0=float(k0), steps=steps, s=s_init, delta=delta, alpha=alpha, productivity=tech_path
    )
    capital[-1] = float(k_star_new)

    # Damped sequence-space Newton solver on interior capital stocks capital[1:-1]
    n_interior = steps - 1
    eps = 1e-7
    for _ in range(50):
        _, _, c_curr, res = public_ramsey_flows_and_euler(
            capital, tech_path, g_path=g_path, beta=beta, sigma=sigma, delta=delta, alpha=alpha
        )
        max_err = float(np.max(np.abs(res)))
        if max_err < 1e-12:
            break

        jacobian = np.zeros((n_interior, n_interior))
        for j in range(n_interior):
            perturbed = capital.copy()
            perturbed[j + 1] = perturbed[j + 1] + eps
            _, _, _, res_pert = public_ramsey_flows_and_euler(
                perturbed, tech_path, g_path=g_path, beta=beta, sigma=sigma, delta=delta, alpha=alpha
            )
            jacobian[:, j] = (res_pert - res) / eps

        newton_step = np.linalg.solve(jacobian, -res)
        step_size = 1.0
        accepted = False
        while step_size > 1e-8:
            candidate = capital.copy()
            candidate[1:-1] = candidate[1:-1] + step_size * newton_step
            if (candidate > 0.0).all():
                _, _, c_cand, res_cand = public_ramsey_flows_and_euler(
                    candidate, tech_path, g_path=g_path, beta=beta, sigma=sigma, delta=delta, alpha=alpha
                )
                if (c_cand > 0.0).all() and np.isfinite(res_cand).all():
                    if float(np.max(np.abs(res_cand))) < max_err:
                        capital = candidate
                        accepted = True
                        break
            step_size = 0.5 * step_size
        if not accepted:
            break

    output, investment, consumption, euler_residuals = public_ramsey_flows_and_euler(
        capital, tech_path, g_path=g_path, beta=beta, sigma=sigma, delta=delta, alpha=alpha
    )
    y_star_new = a_reform * (k_star_new ** alpha)
    c_star_new = float(private_consumption(y_star_new, delta * k_star_new, float(g_path[-1])))

    impact_c_pct = float(100.0 * (consumption[0] / c_base - 1.0))
    steady_c_pct = float(100.0 * (c_star_new / c_base - 1.0))
    welfare_pct = welfare_score_pr(consumption, c_star_new, c_base, beta=beta, sigma=sigma)
    verdict = "APPROVE" if welfare_pct > 0.0 else "REJECT"

    return {
        "k0": float(k0),
        "c_base": float(c_base),
        "k_star_new": float(k_star_new),
        "c_star_new": float(c_star_new),
        "tech_path": tech_path,
        "g_path": g_path,
        "capital": capital,
        "output": output,
        "investment": investment,
        "consumption": consumption,
        "g_public": float(g_public),
        "euler_residuals": euler_residuals,
        "max_euler_err": float(np.max(np.abs(euler_residuals))),
        "impact_c_pct": impact_c_pct,
        "steady_c_pct": steady_c_pct,
        "welfare_pct": welfare_pct,
        "verdict": verdict,
    }


def parse_policy_memo(memo_path):
    """Read key: value fields from policy_memo.txt into a plain dictionary."""
    text = Path(memo_path).read_text(encoding="utf-8")
    parsed = {}
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if (not line) or line.startswith("#") or (":" not in line):
            continue
        key, value = line.split(":", 1)
        key_clean = key.strip()
        val_clean = value.strip()
        if key_clean in ("impact_consumption_pct", "steady_state_consumption_pct", "welfare_ce_pct"):
            parsed[key_clean] = float(val_clean.replace("%", ""))
        else:
            parsed[key_clean] = val_clean.upper()
    return parsed
