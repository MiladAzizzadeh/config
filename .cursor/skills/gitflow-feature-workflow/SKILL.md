---
name: gitflow-feature-workflow
description: >-
  Delivers features using Git Flow and Conventional Commits: bootstraps git
  if needed, branches from develop, implements with tests, runs the project's
  test suite, debugs failures, and requests approval before squash merge to
  develop. Use when implementing a feature, adding functionality, or developing
  new behavior in any project.
---

# Gitflow Feature Workflow

Deliver a feature end-to-end: branch from `develop`, implement with tests, commit with Conventional Commits, verify tests pass, then ask for approval before squash merge into `develop`.

## Hard Rules

- Never commit directly to `main` or `develop`. All work happens on `feature/*` branches.
- Never merge into `develop` without explicit user approval after tests pass.
- Never run destructive git commands (`reset --hard`, `clean -fdx`, force-push, branch deletion of unmerged work) without explicit user approval.
- During this workflow, commits at logical checkpoints are expected — not optional.
- Stage only relevant files. Avoid `git add .` / `git add -A` unless the change truly spans the whole tree.

## Quick Checklist

Copy and track progress:

```
Feature Progress:
- [ ] Detect project setup (test command, scopes)
- [ ] Ensure git repo with main + develop
- [ ] Create feature branch from develop
- [ ] Implement feature + tests
- [ ] Commit at logical checkpoints (Conventional Commits)
- [ ] Run test suite — all pass
- [ ] Report merge-ready summary and ask user for approval
- [ ] Squash merge into develop (only after approval)
- [ ] Delete feature branch
```

## Step 1: Detect Project Setup

Before branching, determine how this project runs tests and what scopes to use in commit messages.

### Test command detection

Inspect the repo root and pick the first match:

| Signal | Default test command |
|--------|---------------------|
| `package.json` with `"test"` script | `npm test`, `pnpm test`, or `yarn test` (match lockfile: `pnpm-lock.yaml` → pnpm, `yarn.lock` → yarn, else npm) |
| `Makefile` with `test` target | `make test` |
| `go.mod` | `go test ./...` |
| `Cargo.toml` | `cargo test` |
| `pyproject.toml`, `pytest.ini`, `setup.cfg`, or `requirements.txt` | Prefer `.venv/bin/pytest` if `.venv/` exists, else `pytest`. Scope to changed package/dir when possible |
| `composer.json` with test script | `composer test` |
| None found | Ask the user which command runs tests |

When scoping is possible, prefer a narrow run first (changed package or file), then full suite before requesting merge approval.

### Scope detection for commit messages

Derive scope from project structure — do not hardcode:

- Python package dir → kebab-case dir name (e.g. `todo_cli` → `todo-cli`)
- Node workspace package → `package.json` name or directory
- Go module → last segment of module path or top-level package dir
- If unclear, omit scope or use the top-level component name

For full commit rules, see [conventions.md](conventions.md). For stack examples, see [examples.md](examples.md).

## Step 2: Bootstrap Git (if needed)

If `.git` does not exist:

```bash
git init
git add <tracked files respecting .gitignore>
git commit -m "$(cat <<'EOF'
chore: initial project setup

EOF
)"
git branch -M main
git checkout -b develop
```

If repo exists but `develop` is missing, create it from `main`:

```bash
git checkout main
git checkout -b develop
```

If `main` uses legacy name `master`, treat it as production branch; prefer renaming to `main` only when the user approves.

## Step 3: Sync and Branch

```bash
git checkout develop
git pull --ff-only origin develop   # if remote exists; skip if no remote
git checkout -b feature/<kebab-case-short-name>
```

Branch naming: `feature/<kebab-case-short-name>` — short, descriptive, lowercase with hyphens.

Examples: `feature/add-user-auth`, `feature/fix-checkout-race`

## Step 4: Implement and Commit

1. Implement the feature.
2. Add or update tests covering the new behavior.
3. Commit at logical checkpoints using [Conventional Commits](conventions.md):

```bash
git add <specific files>
git commit -m "$(cat <<'EOF'
<type>(<scope>): <imperative description>

<optional body>

EOF
)"
```

Commit types during development:

| Change | Type |
|--------|------|
| New behavior | `feat` |
| Bug fix | `fix` |
| Test only | `test` |
| Refactor, no behavior change | `refactor` |
| Docs only | `docs` |
| Config/tooling | `chore` |

Keep commits small and focused. Do not squash on the feature branch — squash happens at merge time.

## Step 5: Test Loop

Run the detected test command. Example patterns:

```bash
# Python (scoped)
.venv/bin/pytest path/to/changed/package/ -v

# Node
npm test

# Go
go test ./...
```

**If tests fail:**

1. Read the failure output carefully.
2. Fix the root cause (code or test).
3. Commit the fix with `fix(scope): ...` or `test(scope): ...`.
4. Re-run tests.
5. Repeat until all tests pass.

**If stuck after 3 fix attempts with no progress**, stop and report: what fails, what you tried, and what you need from the user.

**If tests pass**, proceed to merge gate.

## Step 6: Merge Gate (User Approval Required)

Do **not** merge yet. Present a summary and ask explicitly:

```markdown
## Feature ready for merge

**Branch:** feature/<name>
**Base:** develop

### Changes
- <bullet summary of behavior added/changed>

### Commits on feature branch
- <hash> <subject>
- ...

### Tests
- Command: `<test command>`
- Result: all passed

### Proposed squash commit message
feat(<scope>): <summary of entire feature>

Approve squash merge into develop? (yes/no)
```

Wait for explicit approval. If declined, stop and keep the branch.

## Step 7: Squash Merge (after approval only)

```bash
git checkout develop
git pull --ff-only origin develop   # if remote exists
git merge --squash feature/<name>
git commit -m "$(cat <<'EOF'
feat(<scope>): <summary of entire feature>

<optional body describing key changes>

EOF
)"
git branch -d feature/<name>
git push origin develop             # only if user asks to push
```

Use `feat` for new features, `fix` if the branch only fixes bugs. The squash commit message should summarize the entire feature, not individual checkpoint commits.

## Reference Branches (not active in this workflow)

These exist in Git Flow but are out of scope unless the user explicitly requests them:

- `release/*` — prepare a release from `develop`
- `hotfix/*` — urgent fix from `main`

See [conventions.md](conventions.md) for branch model details.
