# 🐍 Python for AI: My Notes

## 📍 Progress

- **Current phase:** Phase 0: Quick Start
- **Last completed:** - (0.1 pip/venv/Colab part passed the quick check)
- **Next up:** mid-concept 0.1: `uv` part done. Remaining: Ruff in VS Code, then Jupyter. Then 0.2.
- **Today's plan:** -
- **Milestone status:** not started
- **Concepts since last review:** 0
- **Weak spots to revisit:** remember to ACTIVATE the venv before `pip install`
- **Total study time:** 0h
- **My use case:** <not decided yet>

---

## 0.1 — Setup: Python, venv, pip, Colab

**In one line:** A venv is a private box of packages for one project, like `node_modules`.
**Analogy:** Each project gets its own toolbox, so upgrading a hammer in one box doesn't break another project.
**Key ideas:**

- A venv keeps **packages** separate. The **Python version** is fixed when you create it (it uses whichever Python ran `python -m venv`).
- Always activate the venv before installing, or packages go into global Python (like `npm install -g`).
- No NVIDIA GPU? Use Google Colab (Runtime → Change runtime type → T4 GPU, free).

**Code:**

```bash
python -m venv .venv               # create
source .venv/Scripts/activate      # activate (Git Bash); PowerShell: .venv\Scripts\activate
pip install -r requirements.txt    # install into the venv
pip --version                      # path should contain .venv -> venv is active
```

```python
import torch
print(torch.cuda.is_available())   # True = GPU ready
```

**Common mistakes:** Forgot the "create + activate venv" steps before `pip install -r requirements.txt`. Didn't know the GPU check command.
**Exercise I did:** Activated my .venv and checked `python --version` (3.13.5) and `pip --version`. ✅
**Remember:**

- Create → activate → install. Always in that order.
- `pip --version` shows which environment you're actually in.

### 0.1b — `uv` (the modern way)

**In one line:** `uv` is Python's `pnpm`: it manages Python, the venv and packages, with a lockfile.
**Key ideas:**

| Node | uv |
|---|---|
| `package.json` | `pyproject.toml` (only MY direct deps, loose versions like `>=3.1`) |
| `package-lock.json` | `uv.lock` (every package incl. sub-deps, exact versions. Commit it!) |
| `.nvmrc` | `.python-version` |
| `npm install axios` | `uv add requests` |
| `npm ci` | `uv sync` (make .venv match the lockfile exactly) |
| `node script.js` | `uv run script.py` (no activate needed) |

- `pip freeze` dumps EVERYTHING installed with `==` pins. That's like copying `node_modules` into `package.json`. Don't put that in `pyproject.toml`.
- `uv tree` (like `npm ls`) shows who pulls in which sub-dependency.
- Moved this repo from pip to uv: `uv init` → `uv add -r requirements.txt` → cleaned the list down to 5 direct deps → `uv sync`.

**Common mistakes:**
- Git Bash said `uv: command not found` right after install. The terminal (and VS Code) only read PATH at startup, so restart VS Code.
- Kept `ipython` and `pillow` as direct deps (they're sub-deps of `ipykernel` / `matplotlib`). Kept `==` pins at first.
- Thought a teammate should run `uv add -r requirements.txt`. Wrong: that re-adds the messy pins. A teammate runs `uv sync`.

**Remember:**

- `uv add` = I want a NEW package. `uv sync` = give me what's already listed.
- `pyproject.toml` = what I want, `uv.lock` = exactly what I got.

---

## 🏁 Milestones

- **Milestone 0:** not started

## 📖 Glossary

- **venv:** a private folder of Python packages for one project, so projects don't fight over versions.
- **uv:** fast all-in-one Python tool (Python versions + venv + packages + lockfile). Like pnpm.
- **lockfile (`uv.lock`):** exact versions of every package, so every machine installs the same thing.
- **direct vs sub-dependency:** direct = I asked for it; sub = a package I asked for needs it.
- **PATH:** the list of folders the terminal searches for commands. Read once when the terminal starts.
