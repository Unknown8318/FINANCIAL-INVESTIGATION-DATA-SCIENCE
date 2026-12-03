# Getting started

Use Windows PowerShell in VS Code or a terminal. Existing Python 3.10 works for standard-library lessons and the bounded dependency set below; Python 3.10 is legacy and no longer security-supported, so prefer a supported Python 3.11/3.12 interpreter for a new environment. Do not delete an existing environment or change local files without checking status.

```powershell
python --version
git status
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If using an existing external virtual environment, activate it instead of creating another. On macOS/Linux: `python3 -m venv .venv` and `source .venv/bin/activate`. Run scripts from repository root. Dependencies are bounded for compatibility but not a verified lockfile; test installation in your environment. Week 1–2, 10–12 offline examples primarily use the standard library; later analytical modules require the packages below.

```powershell
python -m unittest discover -s tests -v
```

Keep raw data intact. Use `git status`, `git fetch origin`, and `git pull --ff-only origin main` only when safe. If tracked changes or diverged commits exist, stop and preserve work. Never force push or reset to synchronize.