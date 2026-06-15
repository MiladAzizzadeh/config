# Git Flow and Conventional Commits

Language-agnostic conventions for the gitflow-feature-workflow skill.

## Branch Model

| Branch | Purpose | Created from | Merges into |
|--------|---------|--------------|-------------|
| `main` | Production-ready code | — | — |
| `develop` | Integration branch for next release | `main` | — |
| `feature/*` | New feature development | `develop` | `develop` (squash) |
| `release/*` | Release preparation, bug fixes only | `develop` | `main` + `develop` |
| `hotfix/*` | Urgent production fix | `main` | `main` + `develop` |

### Protected branches

- **Never** commit directly to `main` or `develop`.
- All changes reach these branches via merge (feature → develop, release/hotfix → main + develop).

### Feature branch naming

```
feature/<kebab-case-short-name>
```

Rules:

- Lowercase letters, digits, hyphens only
- Short but descriptive (3–5 words max)
- No issue/ticket IDs in branch names

Examples: `feature/add-oauth-login`, `feature/export-csv`, `feature/fix-race-condition`

## Conventional Commits (v1.0.0)

Based on [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/).

### Format

```
<type>[optional scope][optional !]: <description>

[optional body]

[optional footer(s)]
```

### Types

| Type | When to use | SemVer impact |
|------|-------------|---------------|
| `feat` | New feature or behavior | MINOR |
| `fix` | Bug fix | PATCH |
| `test` | Add or update tests only | — |
| `refactor` | Code change without behavior change | — |
| `docs` | Documentation only | — |
| `style` | Formatting, whitespace (no logic change) | — |
| `perf` | Performance improvement | — |
| `chore` | Tooling, deps, config (no production code) | — |
| `ci` | CI/CD configuration | — |
| `build` | Build system or external deps | — |
| `revert` | Revert a previous commit | — |

### Scope

Optional. Names the affected module, package, or component.

Rules:

- Lowercase, kebab-case
- Derived from project structure (package dir, crate name, workspace package)
- Do **not** use issue/ticket IDs as scope

Examples: `feat(auth): ...`, `fix(api-client): ...`, `test(checkout): ...`

### Description

- Imperative mood, present tense: "add handler" not "added handler"
- Lowercase first letter (unless proper noun)
- No trailing period
- Max ~72 characters

### Body

- Separated from description by a blank line
- Explains **why**, not just what
- Wrap at ~72 characters

### Footer

- Separated from body by a blank line
- Use for breaking changes, issue references, co-authors

Breaking change (in footer):

```
BREAKING CHANGE: describe what broke and migration path
```

Or in type/scope prefix with `!`:

```
feat(api)!: remove deprecated v1 endpoints
```

### Breaking changes

- Correlates with MAJOR version bump in SemVer
- Must use `!` after type/scope **or** `BREAKING CHANGE:` footer
- Describe migration path in body or footer

## Squash Merge Commit

When merging a feature branch into `develop` via squash, write **one** commit message that summarizes the entire feature:

```
feat(<scope>): <concise summary of the feature>

<optional body with key implementation notes>
```

Use `fix(<scope>):` if the branch contains only bug fixes.

Do not list individual checkpoint commits in the squash message — write a clean summary as if the feature were one change.

## Commit Message Examples

### Feature commit (checkpoint)

```
feat(auth): add JWT token validation middleware

Validate Bearer tokens on protected routes and attach
user context to the request.
```

### Test commit

```
test(auth): cover expired token rejection
```

### Bug fix during development

```
fix(auth): handle clock skew in token expiry check
```

### Squash merge commit (into develop)

```
feat(auth): add JWT-based authentication

Add login endpoint, token issuance, and middleware for
protected routes. Includes expiry and refresh handling.
```

### Breaking change

```
feat(api)!: rename user endpoint to /users

BREAKING CHANGE: /user/:id is removed. Use /users/:id instead.
```

## Git Safety

- No force-push to `main` or `develop`
- No `git reset --hard` without explicit user approval
- No amending pushed commits unless user explicitly requests it
- Use HEREDOC for commit messages to preserve formatting
