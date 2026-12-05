# Computational Macroeconomics Laboratory (ZUEL · Release v3 · Pre-Course Setup) · 计算宏观经济学实验

[![Course Website](https://img.shields.io/badge/Course%20Site-GitHub%20Pages-1f4e79)](https://ccantore.github.io/comp-macro-lab/)

Twelve 90-minute Master's workshops introducing Python, VS Code, local Git, and critical verification of AI coding suggestions through macroeconomic growth models, World Bank data analysis, and the Solow growth model.

**Pre-course stage:** Use the small **Pre-Course Setup Kit** below to install the required tools and pass both local setup tests while Sessions 1–12 and slides are being finalized. The full `student_course` ZIP will be published here before Session 1.

- **Course Setup Page (EN + 简体中文):** <https://ccantore.github.io/comp-macro-lab/setup.html>
- **Preliminary Syllabus PDF (EN + 简体中文 · 暂定):** [`docs/course/Syllabus.pdf`](docs/course/Syllabus.pdf)
- **Download Pre-Course Setup Kit ZIP:** [`docs/downloads/ZUEL_PreCourse_Setup_Kit.zip`](docs/downloads/ZUEL_PreCourse_Setup_Kit.zip)
- **Extracted Setup Kit Folder:** [`zuel_setup_kit/`](zuel_setup_kit/)
- **Setup Handout PDF:** [`zuel_setup_kit/Student_Setup_Handout.pdf`](zuel_setup_kit/Student_Setup_Handout.pdf)

## Quick Start · 快速开始

Follow `Student_Setup_Handout.pdf`. This page uses that same sequence. Install **Python 3.14.10**, VS Code with the Microsoft Python and Jupyter extensions, and Git. VS Code only: Google Colab and JupyterLab are not supported. Both setup tests fail on any other Python version.

1. Download `ZUEL_PreCourse_Setup_Kit.zip` and extract the **entire** archive, or clone this repository and **copy `zuel_setup_kit` out of the clone before any Git command**. A clone is a parent Git repository. `cd` into `zuel_setup_kit` and open it with VS Code **File → Open Folder…**.
2. Run **Python: Create Environment**, choose **Venv** and Python 3.14.10, and select `requirements.txt`. The environment must be this folder's `.venv`. On Linux, if `python3 -m venv` fails, run `sudo apt install python3-venv`. Install 3.14.10 with your package manager, pyenv, or uv, then run `python3.14 -m venv .venv`. Do not use `uv venv`: that environment has no pip.
3. If the packages were not installed, use this folder's `.venv` below. PyPI first. If pip says `from versions: none`, rerun without `-i`. The Tsinghua index is only a fallback. Run `pip install --no-index --find-links=wheels -r requirements.txt` only if a `wheels/` folder was handed to you. This download does not contain `wheels/`.

   Windows (PowerShell)

   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

   Windows (PowerShell — China mirror fallback)

   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
   ```

   macOS / Linux

   ```sh
   ./.venv/bin/python -m pip install -r requirements.txt
   ```

   macOS / Linux (China mirror fallback)

   ```sh
   ./.venv/bin/python -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
   ```

4. Open `00_setup_check.ipynb`, select this folder's `.venv` as the kernel, and run **Restart** then **Run All**. `Virtual environment: True` means this folder's `.venv`. You should see a graph and the year-10 value **121.8994**. The notebook does not check Git. Run `setup_check.py` with this `.venv` (Windows: `.\.venv\Scripts\python.exe setup_check.py`; macOS/Linux: `./.venv/bin/python setup_check.py`); it fails unless Python 3.14.10, this folder's `.venv`, the numerical checks, and `git --version` all succeed.
5. Copy `readiness_template.txt` to `readiness_report_completed.txt`, fill it in, and send it privately through the course channel. Do **not** run `git init` inside the temporary `zuel_setup_kit` folder.
6. When the full course ZIP (`ZUEL_Computational_Macro_Bilingual_Student.zip`) is posted before Session 1, extract it to a **fresh** `student_course` folder (do not merge into `zuel_setup_kit`), run **Python: Create Environment** once there (pip reuses cached packages), verify `00_setup_check.ipynb` passes, delete `zuel_setup_kit`, and start local Git and Session 1 inside `student_course`.

## Assessment Summary · 考核方式

- **Track 1 — Attending Students (`>= 9/12` sessions in class):** Assessed continuously via step-by-step in-class exercises, checks, and concise economic interpretations.
- **Track 2 — Non-Attending Students (`< 9/12` sessions):** Assessed separately via an individual deterministic Solow project (`0.20 < s < 1`, excluding practiced `0.25` and `0.30`) and a structured 15–20 minute oral exam.
