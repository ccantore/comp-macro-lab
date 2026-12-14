"""Session 4 · Live AI Prompt Verification Workspace (ai_verify.py).

Workflow:
  1. Submit the Block 5 Solow policy prompt (from student.ipynb, ai_example.pdf, or plain-text ai_example.txt) to your
     browser AI assistant (DeepSeek, Kimi, Qwen, ChatGPT, Claude, or Gemini).
  2. Replace the ENTIRE `def evaluate_reform_ai(...)` function below (from `def` through `return None`,
     keeping the imports above) with your AI's implementation,
     save this file, and run Block 5 in student.ipynb to verify it matches our exact
     class Year-0 sacrifice (-0.1414), transition path, and Golden Rule grid peak (1/3).
  3. Offline? Copy the clean plain-text code block from ai_example.txt (or read ai_example.pdf).
"""

from pathlib import Path
import sys
import numpy as np

# Make Session 3's solow.py importable directly inside this file
_SESSION_03 = str(Path(__file__).resolve().parents[1] / "session_03")
if _SESSION_03 not in sys.path:
    sys.path.insert(0, _SESSION_03)

from solow import simulate_solow, steady_state_capital


# --- REPLACE FROM THIS `def` LINE THROUGH `return None` (KEEP IMPORTS ABOVE) ---
def evaluate_reform_ai(s_old, s_new, s_grid, steps=40, delta=0.10, alpha=1.0 / 3.0):
    """Return (impact_dc, best_s, c_new) for a saving reform from s_old to s_new."""
    # PASTE YOUR AI ASSISTANT'S IMPLEMENTATION HERE
    return None
# --- END OF FUNCTION TO REPLACE ---
