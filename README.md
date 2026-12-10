# Computational Macroeconomics Laboratory (ZUEL · Release v4.0 · Setup & Session 1) · 计算宏观经济学实验

[![Course Website](https://img.shields.io/badge/Course%20Site-GitHub%20Pages-1f4e79)](https://ccantore.github.io/comp-macro-lab/)

Twelve 90-minute Master's workshops connecting cross-country macro data, the Solow growth model, optimizing Ramsey consumption smoothing, and the 3-equation New Keynesian model to clean Python 3 code, VS Code, local Git, and disciplined AI & agentic code verification.

- **Course Website (EN + 简体中文):** <https://ccantore.github.io/comp-macro-lab/>
- **Setup Page (with 1-click AI Setup Prompt):** <https://ccantore.github.io/comp-macro-lab/setup.html>
- **Preliminary Syllabus PDF (EN + 简体中文 · 暂定):** [`student_course/Syllabus.pdf`](student_course/Syllabus.pdf)
- **Download Bilingual Student Bundle (Setup & Session 1):** [`docs/downloads/ZUEL_Computational_Macro_Bilingual_Student.zip`](docs/downloads/ZUEL_Computational_Macro_Bilingual_Student.zip)
- **Progressive Release Status:** Currently includes **Setup & Session 1**; **Sessions 2–12** materials will be added here progressively alongside the full 12-session syllabus. Once you have set up `student_course` and `.venv`, you can add each new session using its small `Session_XX_Bundle.zip` on the course website without recreating `.venv`.
- **Extracted Student Folder:** [`student_course/`](student_course/)
- **Setup Handout PDF (upload directly to an AI chat!):** [`student_course/Student_Setup_Handout.pdf`](student_course/Student_Setup_Handout.pdf)

## Quick Start · 快速开始

> **Already passed the Pre-Course Setup Kit (`zuel_setup_kit`)?** Extract the full ZIP to a **fresh** `student_course` folder (do not merge into `zuel_setup_kit`), open `student_course` in VS Code, run **Python: Create Environment** once with `requirements.txt` (fast from cached packages), verify `00_setup_check.ipynb` passes, and delete `zuel_setup_kit`.

1. **Let an AI guide you (Recommended for beginners):** Open [`Student_Setup_Handout.pdf`](student_course/Student_Setup_Handout.pdf) or <https://ccantore.github.io/comp-macro-lab/setup.html>, upload the PDF or copy the ready-made setup prompt into **DeepSeek**, **Kimi**, **Qwen**, **ChatGPT**, **Claude**, or **Gemini**, and follow along one step at a time.
2. **Install the 3 free programs:** **Python 3 (3.11+)** from `python.org/downloads` (on Windows, check **"Add python.exe to PATH"**; on Linux, install `python3` + `python3-venv` via your package manager), **VS Code** (+ Microsoft's **Python** and **Jupyter** extensions), and **Git**.
3. **Unzip & create `.venv`:** Extract the full ZIP completely to a fresh `student_course` folder (if you cloned this repo, copy `student_course` outside the clone first), open `student_course` in VS Code via **File → Open Folder…** (click **"Yes, I trust the authors"** if asked), and run **Python: Create Environment** → **Venv** → Python 3 → check **`requirements.txt`**. *(Terminal fallback / Mainland China mirror: on Windows run `py -3 -m venv .venv` then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple`; on Mac/Linux run `python3 -m venv .venv` then `./.venv/bin/python -m pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple`.)*
4. **Run both test files:**
   - **Test 1:** Open `00_setup_check.ipynb` in VS Code, pick the `.venv` kernel, and click **Run All** (expect **`121.8994`** and a chart).
   - **Test 2:** In VS Code **Terminal → New Terminal**, run `.\.venv\Scripts\python.exe setup_check.py` (Windows) or `./.venv/bin/python setup_check.py` (Mac/Linux) and confirm **`ALL LOCAL CHECKS PASSED`**.
5. **Check local Git identity before Session 1's first commit:** Inside `student_course`, run `git rev-parse --show-toplevel` (run `git init -b main` if not yet a repository), check `git config --get user.name` and `git config --get user.email`, and set `--local` values only if blank.

## Assessment Summary · 考核方式

- **Track 1 — Attending Students (`>= 9/12` sessions in class):** Assessed continuously via step-by-step in-class exercises, checks, and concise economic interpretations.
- **Track 2 — Non-Attending Students (`< 9/12` sessions):** Assessed separately via an individual deterministic Solow project (`0.20 < s < 1`, excluding practiced `0.25` and `0.30`) and a structured 15–20 minute oral exam.
