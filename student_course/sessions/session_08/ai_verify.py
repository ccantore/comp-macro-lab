"""Session 8 · Live AI Prompt Verification Workspace (ai_verify.py).

Workflow:
  1. Submit the Block 5 AR(1) specification prompt (from student.ipynb, ai_example.pdf, or plain-text ai_example.txt)
     to your browser AI assistant (DeepSeek, Kimi, Qwen, ChatGPT, Claude, or Gemini).
  2. Replace the ENTIRE `def ar1_productivity_ai(...)` function below (from `def` through `return None`,
     keeping the imports above) with your AI's implementation,
     save this file, and run Block 5 in student.ipynb to verify exact shock-impact vs.
     persistence separation and strictly positive exponential TFP A_t = exp(z_t).
  3. Offline? Copy the clean plain-text code block from ai_example.txt (or read ai_example.pdf).
"""

import numpy as np


# --- REPLACE FROM THIS `def` LINE THROUGH `return None` (KEEP IMPORTS ABOVE) ---
def ar1_productivity_ai(steps, rho_z=0.90, sigma_z=0.025, innovations=None, seed=2026, z0=0.0):
    """Simulate AR(1) log productivity z_{t+1} = rho_z * z_t + sigma_z * eps_{t+1} and A_t = exp(z_t)."""
    # PASTE YOUR AI ASSISTANT'S IMPLEMENTATION HERE
    return None
# --- END OF FUNCTION TO REPLACE ---
