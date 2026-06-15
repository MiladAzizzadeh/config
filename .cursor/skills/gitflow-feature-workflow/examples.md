# Workflow Examples

Generic examples for different stacks. Adapt paths and scopes to the actual project.

## Python / pytest

**Feature:** Add priority field to tasks.

```bash
# 1. Branch
git checkout develop
git checkout -b feature/add-task-priority

# 2. Checkpoint commits during development
git add src/tasks/models.py src/tasks/service.py
git commit -m "$(cat <<'EOF'
feat(tasks): add priority field to task model

EOF
)"

git add tests/test_tasks.py
git commit -m "$(cat <<'EOF'
test(tasks): cover priority sorting in list_tasks

EOF
)"

# 3. Run tests (detected: pytest with venv)
.venv/bin/pytest tests/ -v

# 4. After user approval — squash merge
git checkout develop
git merge --squash feature/add-task-priority
git commit -m "$(cat <<'EOF'
feat(tasks): add task priority with sorting support

Add priority field to task model and sort by priority in list_tasks.

EOF
)"
git branch -d feature/add-task-priority
```

## Node / npm

**Feature:** Add rate limiting middleware.

```bash
git checkout develop
git checkout -b feature/add-rate-limiting

git add src/middleware/rateLimit.ts
git commit -m "$(cat <<'EOF'
feat(api): add rate limiting middleware

EOF
)"

git add src/middleware/rateLimit.test.ts
git commit -m "$(cat <<'EOF'
test(api): cover rate limit exceeded response

EOF
)"

npm test

git checkout develop
git merge --squash feature/add-rate-limiting
git commit -m "$(cat <<'EOF'
feat(api): add rate limiting middleware

Reject requests exceeding 100 req/min per IP with 429 response.

EOF
)"
git branch -d feature/add-rate-limiting
```

## Go

**Feature:** Add health check endpoint.

```bash
git checkout develop
git checkout -b feature/add-health-endpoint

git add internal/handlers/health.go
git commit -m "$(cat <<'EOF'
feat(server): add /health endpoint

EOF
)"

git add internal/handlers/health_test.go
git commit -m "$(cat <<'EOF'
test(server): cover health endpoint status codes

EOF
)"

go test ./...

git checkout develop
git merge --squash feature/add-health-endpoint
git commit -m "$(cat <<'EOF'
feat(server): add health check endpoint

Returns 200 OK with service status JSON.

EOF
)"
git branch -d feature/add-health-endpoint
```

## Debug Loop Example

When tests fail:

```
Attempt 1:
  .venv/bin/pytest tests/test_tasks.py -v
  → FAILED test_list_tasks_sorts_by_priority — AssertionError: order wrong

  Fix: sort key used string comparison instead of numeric
  git commit -m "fix(tasks): compare priority as integer in sort"

Attempt 2:
  .venv/bin/pytest tests/test_tasks.py -v
  → 3 passed

  Proceed to merge gate.
```

After 3 failed fix attempts with no progress, stop and ask the user for guidance.

## Merge Gate Example

```markdown
## Feature ready for merge

**Branch:** feature/add-task-priority
**Base:** develop

### Changes
- Added `priority` field (1–5) to task model
- `list_tasks` sorts by priority descending

### Commits on feature branch
- a1b2c3d feat(tasks): add priority field to task model
- e4f5g6h test(tasks): cover priority sorting in list_tasks

### Tests
- Command: `.venv/bin/pytest tests/ -v`
- Result: all passed (12 tests)

### Proposed squash commit message
feat(tasks): add task priority with sorting support

Approve squash merge into develop? (yes/no)
```
