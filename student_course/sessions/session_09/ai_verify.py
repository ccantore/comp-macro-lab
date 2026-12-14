"""Session 9 · Live AI Prompt Verification Workspace (ai_verify.py).

Workflow:
  1. Submit the Block 5 inertial Taylor-rule prompt (from student.ipynb, ai_example.pdf, or plain-text ai_example.txt)
     to your browser AI assistant (DeepSeek, Kimi, Qwen, ChatGPT, Claude, or Gemini).
  2. Replace the ENTIRE `def nk_inertial_residuals_ai(...)` function below (from `def` through `return None`,
     keeping the imports above) with your AI's implementation,
     save this file, and run Block 5 in student.ipynb to verify convex partial-adjustment
     weights (rho_i, 1 - rho_i) and the ex-ante Fisher real interest rate r_t = i_t - E_t[pi_{t+1}].
  3. Offline? Copy the clean plain-text code block from ai_example.txt (or read ai_example.pdf).
"""

import numpy as np


# --- REPLACE FROM THIS `def` LINE THROUGH `return None` (KEEP IMPORTS ABOVE) ---
def nk_inertial_residuals_ai(
    y_gap,
    inflation,
    demand_shock,
    cost_push_shock,
    rho_i=0.75,
    beta=0.96,
    sigma=1.0,
    kappa=0.25,
    phi_pi=1.50,
    phi_y=0.25,
    r_star=2.0,
    y_terminal=0.0,
    pi_terminal=0.0,
):
    """Return (i_nominal, r_real, is_residuals, nkpc_residuals) under an inertial Taylor rule."""
    # PASTE YOUR AI ASSISTANT'S IMPLEMENTATION HERE
    return None
# --- END OF FUNCTION TO REPLACE ---
