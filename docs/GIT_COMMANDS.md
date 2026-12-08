# Git commands for this GitHub repo

Run these commands in VS Code's PowerShell terminal from the repository folder. Git manages your local files and commit history; GitHub hosts the shared copy. `origin` is the usual name for your GitHub remote, and `main` is the repo's default branch.

## Command reference

| Command | What it does | When to use it |
| --- | --- | --- |
| `git status` | Shows your current branch and any staged, unstaged, or untracked files. | Start here before switching, pulling, or committing. |
| `git remote -v` | Lists remote names and URLs. | Verify `origin` points to the right GitHub repo. |
| `git fetch origin` | Downloads commits and updates references such as `origin/main` without changing your branch or working files. | See what changed on GitHub before applying anything. |
| `git log --oneline main..origin/main` | Lists commits on the fetched GitHub `main` that your local `main` does not have. | Preview incoming commits after a fetch. |
| `git switch main` | Checks out your local default branch. | Switch to `main` before syncing it. Save any local edits first. |
| `git pull --ff-only origin main` | Fetches GitHub's `main` and updates the **currently checked-out branch** only if Git can move it forward without a merge commit. | Run on local `main` to get changes merged on GitHub. Stop if Git reports divergence. |
| `git switch -c docs/example-update` | Creates a new branch from your current commit and switches to it. | Start a new change after updating `main`. Use a descriptive branch name. |
| `git diff` / `git diff --cached` | Shows unstaged changes / shows staged changes. | Review what you edited and what will go into the commit. |
| `git add -- docs/GIT_COMMANDS.md` | Stages that file for a commit. | Stage only the paths you intended to change. Substitute your file's path. |
| `git commit -m "Update Git guide"` | Records the staged changes locally. | Save a meaningful snapshot before publishing. |
| `git push -u origin HEAD` | Publishes commits on the current local branch and sets its corresponding GitHub branch as its upstream. | First push of a **feature branch**. Confirm the branch is not `main` or detached. |
| `git push` | Pushes new commits on a branch already linked to its corresponding GitHub branch. | Update an existing pull request after committing more changes. |
| `git log -1 --oneline` | Shows your branch's latest commit and short ID. | Compare your local commit with the one shown on GitHub. |

## Three common workflows

### Just see what's new on GitHub

```powershell
git fetch origin
git log --oneline main..origin/main
```

Fetch updates your local view of GitHub. It doesn't update the files you have open.

### Get a merged pull request into your local files

First run `git status`. If you have uncommitted changes, stop and save them on the correct branch. If your working tree is clean:

```powershell
git switch main
git pull --ff-only origin main
git log -1 --oneline
```

If the pull request is still open, pulling `main` won't download its proposed changes into your working files.

### Publish your own change for review

Start with a clean, up-to-date `main`. Create a new branch, edit your files, and run the relevant checks. Then stage and review the exact files you want to publish:

```powershell
git switch -c docs/example-update
# Make and test your edits before running the commands below.
git add -- docs/GIT_COMMANDS.md
git diff --cached
git commit -m "Update Git guide"
git branch --show-current
```

If the last command shows your feature branch, publish it with `git push -u origin HEAD`. Open a pull request on GitHub from that branch into `main`. A push publishes commits; a pull request proposes merging them. Neither a push nor an open pull request changes `main`.

If a push is rejected or a pull can't fast-forward, stop, fetch, and inspect the branch history. Don't use `--force` or a hard reset just to get past an error. Before every push, check for secrets, private records, and generated outputs in the staged diff.

See the [release checklist](RELEASE_CHECKLIST.md) for verification steps. Official Git reference: [fetch](https://git-scm.com/docs/git-fetch), [pull](https://git-scm.com/docs/git-pull), [push](https://git-scm.com/docs/git-push).
