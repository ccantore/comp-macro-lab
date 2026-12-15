"""AI-generated candidate script simulating a pre-announced permanent productivity reform in Ramsey.

Used in Session 7 Block 5 (Boundary-Condition & Implementation-Date Audit).
Notice that simulate_ramsey converges to < 1e-14 interior Euler residual with ZERO Python errors,
yet produces economically wrong transition dynamics because of two boundary/indexing bugs:
  - BUG 1 delays the 0-based implementation slice by one extra year (Year 6 instead of Year 5).
  - BUG 2 anchors k_terminal at the old A_old steady state (3.6092) instead of the post-reform A_new steady state (4.1640),
    forcing a fake end-of-horizon capital liquidation back to the pre-reform steady state!
Commit the unmodified file in Git before repairing BUG 1 and BUG 2.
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


def simulate_announced_reform_ai(
    A_old=1.0,
    A_new=1.10,
    t_implement=5,
    steps=40,
    beta=0.96,
    sigma=1.0,
    delta=0.10,
    alpha=1.0 / 3.0,
):
    """Simulate an announced permanent productivity shift A_old -> A_new taking effect at t_implement."""
    k_old_ss = modified_golden_rule_capital(beta=beta, delta=delta, alpha=alpha, A=A_old)

    tech_path = np.full(steps, float(A_old))
    tech_path[t_implement + 1:] = float(A_new)              # BUG 1: off-by-one slice delays implementation by 1 year!

    k_term = k_old_ss                                       # BUG 2: anchors terminal capital[T] at old A_old steady state!
    capital, output, investment, consumption, euler_res = simulate_ramsey(
        k0=k_old_ss,
        steps=steps,
        beta=beta,
        sigma=sigma,
        delta=delta,
        alpha=alpha,
        productivity=tech_path,
        k_terminal=k_term,
    )
    return tech_path, capital, output, investment, consumption, euler_res
