# Starter release validation

Repository inspection confirmed that all 12 new module directories contain a README, lesson, example, exercises, assessment and learner submission README. Existing Week 1 practical scripts, terminology file and datasets were preserved byte-for-byte. The shared sample contains 1,200 unique transfer identifiers and 60 accounts; all transfer account references and positive amounts were checked. Chronological train/validation/test sets contain 727/233/240 rows and 54/19/19 positive synthetic labels, respectively.

## Git release checklist

For PowerShell examples and explanations of each command, see the [Git command guide](GIT_COMMANDS.md).

- [ ] Run `git status`. Save any local work before switching branches or pulling.
- [ ] Run `git fetch origin` to inspect incoming commits. On a clean local `main`, run `git pull --ff-only origin main` to sync before branching or validating a merged release.
- [ ] Make changes on a feature branch. Run the checks below and review what is staged before committing.
- [ ] Push the feature branch, not `main`. Open or update its pull request and confirm the latest commit, intended files, and required checks on GitHub.
- [ ] After merging, pull the updated `main` and run the verification again. If Git rejects a push or reports diverged history, stop and inspect rather than force-pushing or resetting.

## Local verification still required

Run from the repository root in an activated environment:

```powershell
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python tests/run_examples.py
```

The examples, generator and tests are authored but have not been execution-tested by the instructor. The smoke runner uses a temporary working directory so generated plots do not pollute the repository. If a dependency installation or example fails, record the version and traceback before making changes. Mermaid rendering and every external documentation link have not been exhaustively checked.

## Scope of this release

This is the first learner-facing version of all 13 core modules, not a comprehensive textbook or production application. The data are modest, reproducible training fixtures with a scalable generator. The Paper Trail case includes text, CSV, JSON and email records. PDF and scanned-document OCR labs, full dashboard applications, larger document corpora, deep accounting instruction and additional specialization tracks remain extensions. No personal grades or capstone answer key are published in the current curriculum.
