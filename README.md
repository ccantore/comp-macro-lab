# Computational Macroeconomics Laboratory (ZUEL · Release v3.1) · 计算宏观经济学实验

[![Course Website](https://img.shields.io/badge/Course%20Site-GitHub%20Pages-1f4e79)](https://ccantore.github.io/comp-macro-lab/)

Twelve 90-minute Master's workshops introducing Python, VS Code, local Git, and critical verification of AI coding suggestions through macroeconomic growth models, World Bank data analysis, and the Solow growth model.

- **Course Website (EN + 简体中文):** <https://ccantore.github.io/comp-macro-lab/>
- **Preliminary Syllabus PDF (EN + 简体中文 · 暂定):** [`student_course/Syllabus.pdf`](student_course/Syllabus.pdf)
- **Download Complete Bilingual Student Bundle (PDFs, Slides, Notebooks):** [`docs/downloads/ZUEL_Computational_Macro_Bilingual_Student.zip`](docs/downloads/ZUEL_Computational_Macro_Bilingual_Student.zip)
- **Extracted Student Folder:** [`student_course/`](student_course/)
- **Setup Handout PDF:** [`student_course/Student_Setup_Handout.pdf`](student_course/Student_Setup_Handout.pdf)

## Quick Start · 快速开始

Follow `Student_Setup_Handout.pdf`. This page uses that same sequence. Install **Python 3.14.10**, VS Code with the Microsoft Python and Jupyter extensions, and Git. VS Code only: Google Colab and JupyterLab are not supported. Both setup tests fail on any other Python version.

> **Already passed the Pre-Course Setup Kit (`zuel_setup_kit`)?** Extract the full ZIP to a **fresh** `student_course` folder (do not merge into `zuel_setup_kit`), open `student_course` in VS Code, run **Python: Create Environment** once with `requirements.txt` (pip reuses cached packages so this finishes quickly), verify `00_setup_check.ipynb` passes there, and delete `zuel_setup_kit`.

1. Download the full ZIP and extract the **entire** archive to a fresh `student_course` folder, or clone this repository and **copy `student_course` out of the clone before any Git command**. A clone is a parent Git repository. `cd` into that `student_course` folder and open it with VS Code **File → Open Folder…**.
2. Run **Python: Create Environment**, choose **Venv** and Python 3.14.10, and select `requirements.txt`. The environment must be this folder's `.venv`. On Linux, if `python3 -m venv` fails, run `sudo apt install python3-venv`. Install 3.14.10 with your package manager, pyenv, or uv, then run `python3.14 -m venv .venv`. Do not use `uv venv`: that environment has no pip.
3. If the packages were not installed, use the course `.venv` below. PyPI first. If pip says `from versions: none`, rerun without `-i`. The Tsinghua index is only a fallback. Run `pip install --no-index --find-links=wheels -r requirements.txt` only if a `wheels/` folder was handed to you. This download does not contain `wheels/`.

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

4. Open `00_setup_check.ipynb`, select this folder's `.venv` as the kernel, and run **Restart** then **Run All**. `Virtual environment: True` means that `.venv`. The year-10 value is **121.8994**. The notebook does not check Git. Run `setup_check.py` with that `.venv` (Windows: `.\.venv\Scripts\python.exe setup_check.py`; macOS/Linux: `./.venv/bin/python setup_check.py`); it fails unless Python 3.14.10, this folder's `.venv`, the numerical checks, and `git --version` all succeed. Then follow Sessions 1–12.
5. In the `student_course` folder, run `git rev-parse --show-toplevel` before `git init`.
   - If Git says **not a git repository**, run `git init -b main`. Session 1 then starts at `git status --short`.
   - If Git prints this course folder, it is already a repository. Do not run `git init` again.
   - If Git prints a parent folder, stop and copy `student_course` out before continuing.
6. Run `git config --get user.name` and `git config --get user.email`. Set a local value only when that command prints nothing. These two lines are examples; do not overwrite a value that is already set. Installing the packages needs internet. The later notebooks do not.

   ```sh
   git config --local user.name "Example Student"
   git config --local user.email "student@example.com"
   ```

## Assessment Summary · 考核方式

- **Track 1 — Attending Students (`>= 9/12` sessions in class):** Assessed continuously via step-by-step in-class exercises, checks, and concise economic interpretations.
- **Track 2 — Non-Attending Students (`< 9/12` sessions):** Assessed separately via an individual deterministic Solow project (`0.20 < s < 1`, excluding practiced `0.25` and `0.30`) and a structured 15–20 minute oral exam.
