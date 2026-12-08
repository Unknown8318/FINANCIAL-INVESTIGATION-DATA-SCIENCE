# Starter release validation

Repository inspection confirmed that all 12 new module directories contain a README, lesson, example, exercises, assessment and learner submission README. Existing Week 1 practical scripts, terminology file and datasets were preserved byte-for-byte. The shared sample contains 1,200 unique transfer identifiers and 60 accounts; all transfer account references and positive amounts were checked. Chronological train/validation/test sets contain 727/233/240 rows and 54/19/19 positive synthetic labels, respectively.

## Git: sync, verify, and publish changes

Run these commands from the repository root in the VS Code PowerShell terminal. Here, `origin` is the remote that points to this repository on GitHub. Check it with `git remote -v` if you are unsure.

- [ ] **Check your branch and working files.** Run `git status`. If you have uncommitted edits, save them on the correct branch before switching branches or pulling.
- [ ] **Fetch to see what changed on GitHub.** `git fetch origin` downloads new commits and updates local references such as `origin/main`, without changing your current branch or working files. Run `git log --oneline main..origin/main` to see commits on GitHub that are not on your local `main`. Pull also fetches, so the separate fetch is for inspecting changes before applying them.
- [ ] **Pull to update local `main`.** Start from the latest shared version before creating a new branch or verifying a merged release.

  ```powershell
  git switch main
  git pull --ff-only origin main
  git log -1 --oneline
  ```

  Pull fetches and integrates changes into the **currently checked-out branch**. `--ff-only` lets Git move local `main` forward without making a merge commit. If Git reports that it cannot fast-forward, stop and inspect the local and remote history; do not reset or force-push to make the error go away.

- [ ] **Test and commit on a feature branch.** For new work, create a branch from the updated `main` (for example, `git switch -c docs/release-notes`). For an existing pull request, use its branch instead. Run the verification steps below, review the staged changes with `git diff --cached`, and commit only the intended files. Check that no secrets, private records, or generated outputs are staged.
- [ ] **Push the feature branch to GitHub.** Confirm the displayed branch is **not** `main` before running the push.

  ```powershell
  git branch --show-current
  git push -u origin HEAD
  ```

  Push uploads **commits**, not uncommitted edits. Here, `HEAD` means the current branch; `-u` links it to its GitHub branch so future updates can use `git push`. If Git rejects the push because the remote branch has newer commits, fetch and inspect the changes instead of force-pushing.
- [ ] **Verify in GitHub.** Open or update the pull request with your feature branch as the source and `main` as the destination. Check that the latest commit and intended file changes are visible and that any required checks pass before merging. A push updates the branch; it does not merge the pull request or create a GitHub Release. After an approved merge, repeat the local `main` pull above and run the release checks against the merged version.

Git reference: [fetch](https://git-scm.com/docs/git-fetch), [pull](https://git-scm.com/docs/git-pull), [push](https://git-scm.com/docs/git-push).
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
