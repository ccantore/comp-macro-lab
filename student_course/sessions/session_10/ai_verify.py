"""Session 10 · Live AI Prompt Verification Workspace (ai_verify.py).

Workflow:
  1. Submit the Block 5 monetary-policy evaluator prompt (from student.ipynb, ai_example.pdf, or plain-text ai_example.txt)
     to your browser AI assistant (DeepSeek, Kimi, Qwen, ChatGPT, Claude, or Gemini).
  2. Replace BOTH entire `def ...` functions below (from each `def` line through its
     `return None`, keeping the imports above) with your AI's implementations, save this file, and run Block 5 in student.ipynb to
     verify both the Bullard-Mitra determinacy cutoff and cumulative multi-year sacrifice ratios.
  3. Offline? Copy the clean plain-text code block from ai_example.txt (or read ai_example.pdf).
"""

from pathlib import Path
import sys
import numpy as np

_SESSIONS_DIR = Path(__file__).resolve().parents[1]
_S09_PATH = str(_SESSIONS_DIR / "session_09")
if _S09_PATH not in sys.path:
    sys.path.insert(0, _S09_PATH)

from nk3 import simulate_nk


# --- REPLACE FROM THIS `def` LINE THROUGH `return None` (KEEP IMPORTS ABOVE) ---
def long_run_taylor_gain_ai(phi_pi, phi_y=0.25, beta=0.96, kappa=0.25):
    """Return total long-run nominal-rate response Phi_LR per 1 pp of permanent inflation."""
    # PASTE YOUR AI ASSISTANT'S IMPLEMENTATION HERE
    return None
# --- END OF FUNCTION TO REPLACE ---


# --- REPLACE FROM THIS `def` LINE THROUGH `return None` (KEEP IMPORTS ABOVE) ---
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
    # PASTE YOUR AI ASSISTANT'S IMPLEMENTATION HERE
    return None
# --- END OF FUNCTION TO REPLACE ---
