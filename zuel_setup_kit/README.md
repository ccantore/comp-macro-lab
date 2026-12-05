# Pre-Course Setup Kit · 课前环境配置包 (`zuel_setup_kit`)

## English

**What this folder is:** This is the **Pre-Course Setup Kit** for the Computational Macroeconomics Laboratory (ZUEL, Release v3). It contains only the files needed to install and test Python 3.14.10, VS Code, `.venv`, required packages, and local Git before Session 1.

**Order to follow:**
1. Extract the entire `ZUEL_PreCourse_Setup_Kit.zip` archive and open **this folder** (`zuel_setup_kit`) in VS Code via **File → Open Folder…** (if you cloned the public repository, copy `zuel_setup_kit` out of the clone first).
2. Follow **`Student_Setup_Handout.pdf`** (in this folder) or the online Environment Setup page (<https://ccantore.github.io/comp-macro-lab/setup.html>).
3. Create this folder's `.venv` with Python 3.14.10 and `requirements.txt`, run `00_setup_check.ipynb` (expect a graph and **121.8994**), run `setup_check.py` with `.venv` to check Git, and copy `readiness_template.txt` to `readiness_report_completed.txt` to send your readiness report privately. Do **not** run `git init` inside `zuel_setup_kit`.

**Sessions 1–12 are not in this kit:** Session notebooks (`sessions/`), lecture slides (`slides/`), and project files (`projects/`) are still being finalized and are **not** included here. Once the full course ZIP (`ZUEL_Computational_Macro_Bilingual_Student.zip`) is posted before Session 1, extract it to a **fresh** `student_course` folder (do not merge into `zuel_setup_kit`), run **Python: Create Environment** once there, verify `00_setup_check.ipynb`, and delete `zuel_setup_kit`.

---

## 简体中文

**本文件夹说明：** 本文件夹为计算宏观经济学实验课（中南财经政法大学，Release v3）的**课前环境配置包**（`zuel_setup_kit`），仅包含第 1 课前安装并验证 Python 3.14.10、VS Code、`.venv`、所需软件包与本地 Git 所需的文件。

**操作顺序：**
1. 解压整个 `ZUEL_PreCourse_Setup_Kit.zip` 压缩包，在 VS Code 中通过 **File → Open Folder…**（文件 → 打开文件夹）打开**整个 `zuel_setup_kit` 文件夹**（如果克隆了公开仓库，请先将 `zuel_setup_kit` 复制到克隆目录之外）。
2. 按照本文件夹中的 **`Student_Setup_Handout.pdf`** 或课程网站上的环境配置页面（<https://ccantore.github.io/comp-macro-lab/setup.html>）逐步操作。
3. 使用 Python 3.14.10 与 `requirements.txt` 在本文件夹内创建 `.venv`，运行 `00_setup_check.ipynb`（应看到图形与 **121.8994**），用同一 `.venv` 运行 `setup_check.py` 检查 Git，并将 `readiness_template.txt` 复制为 `readiness_report_completed.txt` 填写后私下反馈。**不要**在 `zuel_setup_kit` 内运行 `git init`。

**本配置包不包含第 1–12 课材料：** 全部 12 课笔记本（`sessions/`）、课堂幻灯片（`slides/`）与项目文件（`projects/`）正在最终修订中，**未包含**在本配置包内。第 1 课前完整课程压缩包（`ZUEL_Computational_Macro_Bilingual_Student.zip`）发布后，请将其解压到一个**全新的** `student_course` 文件夹（不要与 `zuel_setup_kit` 合并），在其中复用本地缓存再运行一次 **Python: Create Environment**，确认 `00_setup_check.ipynb` 通过，然后删除 `zuel_setup_kit`。
