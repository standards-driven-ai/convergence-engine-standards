# convergence-engine-standards

The official standards shared between convergence engines, as versioned standard modules an engine selects and pins. What it holds and how it is laid out: `README.md`.

This repository is built on the convergence engine kernel, pinned at one commit in `pyproject.toml`.

## First Step in Every Session

1. Work in a git worktree on its own branch, never in the main checkout: `git worktree add .claude/worktrees/<name> -b <branch>`.
2. Run `task install` there if `.venv/` is missing.
3. Read `README.md`, then only the guidelines and standard modules the task needs. A Decision says why a standard is shaped as it is; open one only to understand or change that standard.

## Working Agreements

- **Ratified Decisions govern.** Each standard is governed by the Decisions that back it.
- **Plan first.** Agree the plan with the maintainer before editing.
- **No personal data**, and no group's own content: that stays in the group's workspace.
- **Placement.** A module goes where `guideline:classification-and-placement` puts it; a Decision about one module lives in that module's `decisions/`, one about standards as a whole in `decisions/` here (`guideline:modules` § Where a Decision Lives).
- **Records are created by the tools.** `task record -- new decision --slug … --title …` mints the UUID, fills the template and lists the record in its index. Never type or invent a UUID.
- **Reference, don't restate.** Every fact has one home; cite it as `kind:slug` rather than copying it.
- **Commit as you go**, on the branch. The pre-commit hook runs lint (`task pre-commit`). A pull request is the review gate.
- **Review battery.** Once the requested work is done, run the `review-battery` skill before the pull request opens (the kernel's `guideline:review-battery` § When the Battery Runs). `.engine-review.yaml` selects the guardrails.
- **Push** each branch to `origin` once its checks pass, and open a pull request (a draft while work continues). Never merge: the maintainer merges.
- **A change another repository owns** (the kernel, an engine) is made in that repository, on its own branch and pull request (the kernel's `guideline:repository-routing`).

## Navigation

| Need | Go to |
| --- | --- |
| What this repository holds; the module list | `README.md` |
| How modules are held, classified, placed and cited | `guidelines/` |
| The standard modules | `standard-modules/` |
| Why it is shaped this way | `decisions/registry.md` |
| Domains and ecosystems | `registries/` |
| Open items | `backlog/` |
| Lint and review configuration | `.engine-lint.yaml`, `.engine-review.yaml` |
| Tasks | `Taskfile.yml` (`task --list`) |
