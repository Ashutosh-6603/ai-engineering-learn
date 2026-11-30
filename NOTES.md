# 🐍 Python for AI: My Notes

## 📍 Progress

- **Current phase:** Phase 0: Quick Start
- **Last completed:** 0.2: Variables, types, strings, f-strings, lists, dicts, tuples, sets
- **Next up:** 0.3: Control flow, functions with type hints, `*args/**kwargs`, comprehensions
- **Today's plan:** -
- **Milestone status:** not started
- **Concepts since last review:** 2
- **Weak spots to revisit:** always check WHICH Python is running (path, not version number); use the variable that holds the cleaned/derived data (not the raw one) and let code compute values instead of typing them by hand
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

print(torch.cuda.is_available())  # True = GPU ready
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

### 0.1c — Ruff (lint + format)

**In one line:** Ruff = ESLint + Prettier in one fast tool.
**Key ideas:**

- `uv add --dev ruff` puts it under `[dependency-groups] dev` (like devDependencies).
- `ruff format` only changes how code LOOKS. It never moves or deletes lines.
- `ruff check` finds real problems (unused imports F401, unsorted imports I001). `--fix` changes code.
- My choice: on save, only format + organize imports (safe). Run `ruff check --fix` by hand.
- Some imports are on purpose with no visible use (side effects, like `import 'dotenv/config'`). Mark them `# noqa: F401`.

**Common mistakes:** Expected format-on-save to sort imports. That's a lint fix, not formatting.

### 0.1d — Jupyter notebooks

**In one line:** A notebook is a saved REPL: run code in cells, and variables stay in memory between cells.
**Key ideas:**

- Needs `ipykernel` in the venv. Pick the kernel top-right.
- Check the kernel with `import sys; print(sys.executable)`. The path must contain `.venv`.
- **Stale memory:** editing a cell without re-running it means memory still holds the OLD value.
- Before trusting results: **Restart → Run All**.

**Common mistakes:** Picked "Python 3.13.5" as the kernel, but it was the GLOBAL Python (same version as the venv!). Fixed via Python: Select Interpreter → `.venv\Scripts\python.exe`.
**Exercise I did:** `playground.ipynb`: checked the kernel path, then saw `price` stay 100 after editing a cell without running it. ✅
**Remember:**

- The path tells the truth, the version number doesn't.
- Restart → Run All before believing any result.

---

## 0.2 — Variables, types, strings, f-strings (Part A)

**In one line:** A variable is a labelled jar. Python looks inside to work out the type, so there's no `let`/`const`.
**Analogy:** A string is a row of letter beads: count them, pick one by position, or cut out a piece.
**Key ideas:**

- Basic types: `str`, `int`, `float`, `bool`. Check with `type(x)`.
- Booleans are `True` / `False` (capital letters). `true` → `NameError`.
- `/` always gives a float (`7 / 2 = 3.5`). `//` drops the decimal part (`7 // 2 = 3`).
- Names use `snake_case`, not camelCase.
- `len(text)` is a function. JS uses `text.length`.
- Indexing: `s[0]` is the first char, `s[-1]` the last. Slicing: `s[2:5]` covers indexes 2, 3, 4 (the end is left out). `s[-3:]` is the last 3 chars.
- f-strings are JS template literals: `f"Hi {name}"`. Formatting: `{x:.3f}` gives 3 decimals (it rounds). `{x:.1%}` multiplies by 100 and adds `%`.
- Text cleaning: `raw.strip().lower()` (chain methods). `.replace(old, new)` swaps text.

**Code:**

```python
raw_review = "   I LOVED this phone, the battery is AMAZING   "
clean_review = raw_review.strip().lower()   # build the clean version FROM the raw text
confidence = 0.87654
print(f"Review ({len(clean_review)} chars) | confidence: {confidence:.1%}")
# Review (42 chars) | confidence: 87.7%
```

**Common mistakes:**
- Typed a new string by hand for `clean_review` instead of making it from `raw_review`.
- Used `len(raw_review)` in the f-string. That gave 48 (the spaces at the ends count), not 42.
- Did `confidence * 100` with `:.1f` and then added `%` myself. `:.1%` does all of that.
- Left an unused variable (`value`) in the file.

**Exercise I did:** Cleaned a messy review and printed its length, first 7 chars and a formatted confidence line. ✅ (3 tries)
**Remember:**

- Derive data with code. Don't retype it or count it by hand.
- Slicing end index is left out: `s[a:b]` stops before `b`.

### 0.2b — Lists, dicts, tuples, sets (Part B)

**In one line:** list = ordered shelf, dict = labelled drawers, tuple = sealed envelope, set = bag of unique stamps.
**Key ideas:**

| Type | Looks like | JS | Use it for |
|---|---|---|---|
| list | `[1, 2, 3]` | array | a growing collection (rows, reviews) |
| dict | `{"text": "hi", "label": 1}` | object | lookups by name (dataset rows, configs, `id2label`) |
| tuple | `(32, 512)` | — | fixed things (shapes) |
| set | `{"pos", "neg"}` | `Set` | unique values, fast `in` checks |

- Lists change in place (`.append()` is like `.push()`, `lst[0] = x`). Strings and tuples are **immutable**: `word[0] = "H"` → `TypeError`. Build a new one instead: `"H" + word[1:]`.
- `"x" in my_list` is like JS `.includes()`. `"a b".split()` gives `["a", "b"]` (simple tokenizing).
- Dicts: `d["key"]` → `KeyError` if it's missing (JS just gives `undefined`). `d.get("key", default)` is the safe version. `d.text` does NOT work.
- `.keys()` gives the drawer LABELS, not the values. To get a value: `d["key"]`.
- Unpacking: `h, w, c = (224, 224, 3)` is like JS destructuring.
- Sets have no fixed order and no indexing. `len(set(labels))` tells you how many classes there are (`num_labels`).
- `{}` is an empty DICT. An empty set is `set()`.

**Code:**

```python
dataset = [{"text": "  GREAT phone ", "label": "positive"}, ...]
dataset[0]["text"].strip().lower()          # row by position, then value by key
label2id = {"negative": 0, "positive": 1}
label2id[dataset[-1]["label"]]              # one lookup inside another → 0
```

**Common mistakes:** To get the number for `"positive"`, I wrote `list(label2id.keys())[-1]`. That gives back the KEY ("positive"), not the value, and it only works if positive happens to be last. The right answer is `label2id["positive"]`.
**Exercise I did:** A 4-row mini dataset: counted rows, cleaned text, appended a row, counted unique labels with a set, mapped a label to its id, and printed a summary f-string. ✅ first try
**Remember:**

- Look things up in a dict by key. Don't dig through `.keys()`.
- Choose the type by the job: growing → list, by name → dict, fixed → tuple, unique → set.

---

## 🏁 Milestones

- **Milestone 0:** not started

## 📖 Glossary

- **venv:** a private folder of Python packages for one project, so projects don't fight over versions.
- **uv:** fast all-in-one Python tool (Python versions + venv + packages + lockfile). Like pnpm.
- **lockfile (`uv.lock`):** exact versions of every package, so every machine installs the same thing.
- **direct vs sub-dependency:** direct = I asked for it; sub = a package I asked for needs it.
- **Ruff:** Python linter + formatter (ESLint + Prettier).
- **Kernel:** the Python process that runs a notebook's cells and holds its memory.
- **Side-effect import:** an import used for what it does on load, not for a name you use later.
- **PATH:** the list of folders the terminal searches for commands. Read once when the terminal starts.
- **f-string:** a string with `f` in front, where `{}` drops in values. Like a JS template literal.
- **Slice:** a piece cut out of a string or list with `[start:end]`. The end index is left out.
- **Immutable:** can't be changed after it's made (strings, tuples). You make a new one instead.
- **`None`:** Python's `null`. "No value here."
- **Unpacking:** `a, b = (1, 2)` puts each item into its own variable. Like JS destructuring.
- **`id2label` / `label2id`:** dicts that map a class number to its name and back. Hugging Face models use them.
