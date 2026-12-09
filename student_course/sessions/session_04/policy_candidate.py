"""AI-suggested Solow saving-reform evaluator for Session 4's Economist-in-the-Loop audit.

Contains two classic macroeconomic policy bugs:
  - BUG 1 teleports initial capital k0 straight to the post-reform steady state (erasing Year-0 sacrifice).
  - BUG 2 maximizes steady-state gross output y*(s) instead of steady-state consumption c*(s).
Commit the unmodified file in Git before repairing BUG 1 and BUG 2.
"""

from pathlib import Path
import sys
import numpy as np

# Ensure shared solow.py from Session 3 is importable even if run standalone
_S03_DIR = str(Path(__file__).resolve().parents[1] / "session_03")
if _S03_DIR not in sys.path:
    sys.path.insert(0, _S03_DIR)

from solow import simulate_solow, steady_state_capital


def evaluate_reform_ai(s_old, s_new, s_grid, steps=40, delta=0.10, alpha=1.0 / 3.0):
    """Return (impact_dc, best_s, c_new) for a permanent saving reform s_old -> s_new."""
    # Baseline economy stays at the old steady state
    k_old_star = steady_state_capital(s_old, delta, alpha)
    _, _, _, c_old = simulate_solow(k0=k_old_star, steps=steps, s=s_old, delta=delta, alpha=alpha)

    # Simulate the post-reform transition path starting at Year 0
    k0_reform = steady_state_capital(s_new, delta, alpha)  # BUG 1: starts at post-reform s_new steady state!
    _, _, _, c_new = simulate_solow(k0=k0_reform, steps=steps, s=s_new, delta=delta, alpha=alpha)
    impact_dc = float(c_new[0] - c_old[0])

    # Find the Golden Rule saving rate across s_grid
    k_star_grid = steady_state_capital(s_grid, delta, alpha)
    c_star_grid = k_star_grid ** alpha                     # BUG 2: evaluates gross output k_star_grid ** alpha!
    best_index = int(np.argmax(c_star_grid))
    best_s = float(s_grid[best_index])

    return impact_dc, best_s, c_new
