"""Session 7 · Live AI Prompt Verification Workspace (ai_verify.py).

Workflow:
  1. Submit the Block 5 news-shock specification prompt (from student.ipynb, ai_example.pdf, or plain-text ai_example.txt)
     to your browser AI assistant (DeepSeek, Kimi, Qwen, ChatGPT, Claude, or Gemini).
  2. Replace the ENTIRE `def simulate_announced_reform_ai(...)` function below (from `def` through `return None`,
     keeping the imports above) with your AI's implementation,
     save this file, and run Block 5 in student.ipynb to verify exact 0-based implementation
     timing (t_implement = 5), terminal boundary k*(A_new) = 4.1640, and < 1e-11 Euler precision.
  3. Offline? Copy the clean plain-text code block from ai_example.txt (or read ai_example.pdf).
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


# --- REPLACE FROM THIS `def` LINE THROUGH `return None` (KEEP IMPORTS ABOVE) ---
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
    # PASTE YOUR AI ASSISTANT'S IMPLEMENTATION HERE
    return None
# --- END OF FUNCTION TO REPLACE ---
