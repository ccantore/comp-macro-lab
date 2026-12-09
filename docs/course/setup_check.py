"""Local setup check. All data are illustrative. No network calls are made."""
from pathlib import Path
import platform
import shutil
import subprocess
import sys


def run_checks():
    root = Path(__file__).resolve().parent
    output = root / "outputs"
    output.mkdir(exist_ok=True)

    print("Computational Macroeconomics: local setup check")
    print("Python:", platform.python_version())
    print("Interpreter:", sys.executable)
    print("Platform:", platform.system(), platform.machine())
    course_venv = (root / ".venv").resolve()
    in_course_venv = Path(sys.prefix).resolve() == course_venv
    print("Virtual environment (.venv):", in_course_venv)

    problems = []
    if sys.version_info < (3, 11):
        problems.append(
            f"Python 3.11 or newer is required (found {platform.python_version()}). "
            "Install the latest Python 3 from https://www.python.org/downloads/."
        )
    if not in_course_venv:
        problems.append(
            "Run setup_check.py with the .venv inside this folder "
            "(Windows: .\\.venv\\Scripts\\python.exe setup_check.py | "
            "Mac/Linux: ./.venv/bin/python setup_check.py)."
        )
    if problems:
        raise SystemExit("FAIL: " + " ".join(problems))

    try:
        import numpy as np
        import pandas as pd
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import ipykernel
    except ImportError as exc:
        raise SystemExit(
            f"FAIL: Missing package ({exc}). Install requirements into .venv:\n"
            "  Windows: .\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt\n"
            "  Mac/Linux: ./.venv/bin/python -m pip install -r requirements.txt\n"
            "  (If slow in China, add: -i https://pypi.tuna.tsinghua.edu.cn/simple)"
        ) from exc

    print("NumPy:", np.__version__)
    print("pandas:", pd.__version__)
    print("Matplotlib:", matplotlib.__version__)
    print("ipykernel:", ipykernel.__version__)

    csv_path = root / "data" / "illustrative_growth.csv"
    if not csv_path.is_file():
        raise SystemExit(
            "FAIL: Missing data/illustrative_growth.csv. "
            "Unzip the entire course .zip archive before running setup_check.py."
        )

    data = pd.read_csv(csv_path)
    expected = 100.0 * 1.02 ** 10
    observed = float(data.loc[data["year"] == 10, "gdp_index"].iloc[0])
    assert len(data) == 11, "Expected observations for years 0 to 10."
    assert np.isclose(observed, expected), "Growth benchmark does not match."
    assert np.allclose(data["gdp_index"].pct_change().dropna(), 0.02)
    assert np.isclose(np.sqrt(9), 3)
    print(f"PASS: GDP index at year 10 = {observed:.4f} (expected 121.8994)")
    print("PASS: CSV loading, arrays, and growth calculations")

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(data["year"], data["gdp_index"], color="#1f4e79", marker="o")
    ax.set(xlabel="Years", ylabel="Illustrative GDP index (year 0 = 100)",
           title="A 2% annual growth path")
    ax.grid(alpha=0.25)
    fig.tight_layout()
    figure = output / "setup_growth.png"
    fig.savefig(figure, dpi=160)
    plt.close(fig)
    print("PASS: figure saved to outputs/setup_growth.png")

    git = shutil.which("git")
    if not git:
        raise SystemExit(
            "FAIL: Git was not detected. Install Git from https://git-scm.com/downloads, "
            "restart VS Code, and rerun setup_check.py."
        )
    try:
        result = subprocess.run([git, "--version"], capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError) as exc:
        raise SystemExit(
            f"FAIL: Git was found at {git} but could not run ({exc}). "
            "Complete the Git installer (or Apple Command Line Tools prompt on Mac) and rerun setup_check.py."
        ) from exc
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        suffix = f" ({detail})" if detail else ""
        raise SystemExit(
            f"FAIL: Git was found but 'git --version' failed{suffix}. "
            "Complete the Git setup step (or paste this message to your AI helper) and rerun setup_check.py."
        )
    print("Git:", result.stdout.strip())
    print("ALL LOCAL CHECKS PASSED. Your laptop is ready for Session 1!")
    return data


if __name__ == "__main__":
    run_checks()
