# TaskFlow — Module 01 Lab Reference Solution

This folder contains the completed solution for the Module 01 lab.  
**Instructor use only — do not distribute to students before they attempt the lab.**

## What's here

| File | Purpose |
|---|---|
| `app/text_utils.py` | `slugify_title`, `normalize_priority`, `clean_title` (Tasks 3 & "Your Turn") |
| `app/task_runner.py` | Refactored starter — reads `DATABASE_URL` from env (Task 5) |
| `app/__init__.py` | Marks `app/` as a Python package |
| `tests/__init__.py` | Marks `tests/` as a Python package |
| `.env.example` | Template — safe to commit |
| `.gitignore` | Ignores `.env`, `.venv/`, `__pycache__/` |
| `requirements.txt` | Pinned `python-dotenv` |

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and set a real DATABASE_URL if needed
```

## Run

```bash
# text utilities demo
python app/text_utils.py

# refactored task runner (requires DATABASE_URL in .env)
python app/task_runner.py
```

## Expected output — text_utils.py

```
ship-the-release
medium
Deploy
ValueError caught: Task title cannot be empty
```

## Key decisions explained

- **`slugify_title`** uses `.split()` (not `.replace()`) so any amount of whitespace collapses correctly.
- **`normalize_priority`** uses a set membership check — O(1) and easy to extend.
- **`clean_title`** raises `ValueError` on empty input — the caller decides how to handle it.
- **`task_runner.py`** reads `DATABASE_URL` from `os.environ` and raises `RuntimeError` if missing — fail fast, no silent defaults.
