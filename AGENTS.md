# Agent Instructions

Follow these steps for every coding task in this repository.

## 1. Read applicable rules first

Before editing or implementing code, use the **Read** tool on matching files in `.cursor/rules/`:

| Path | Rule |
|------|------|
| `todo_cli/**` | [todo-cli-python-standards.mdc](.cursor/rules/todo-cli-python-standards.mdc) — English docstrings |
| Other `**/*.py` | [python-standards.mdc](.cursor/rules/python-standards.mdc) — Persian docstrings |

The [mandatory-rule-workflow.mdc](.cursor/rules/mandatory-rule-workflow.mdc) rule always applies and requires this step.

When both rules could apply, `todo_cli` standards override docstring language.

## 2. Implement with tests

- Add or update pytest tests for new or changed behavior.
- Use type hints on all parameters and return values.
- Match existing code style and conventions in the target directory.

## 3. Verify before finishing

Run tests from the project root:

```bash
# todo_cli changes
.venv/bin/pytest todo_cli/ -v

# all Python tests
.venv/bin/pytest -v
```

Complete the checklist at the bottom of each applicable rule before marking work done.

## 4. Git workflow

For features, follow the gitflow skill at `.cursor/skills/gitflow-feature-workflow/SKILL.md`:

- Branch from `develop` as `feature/<name>`
- Conventional Commits
- Ask for approval before squash merge into `develop`

### Subagents during gitflow (todo_cli)

When the gitflow skill runs on this repo and the feature touches `todo_cli/`:

| Step | Subagent | When |
|------|----------|------|
| Test loop | `pytest-fixer` | `.venv/bin/pytest todo_cli/` fails — delegate fixes; do not hand-debug unless the subagent cannot resolve |
| Pre-merge review | `todo-reviewer` | After tests pass — `readonly=true`; fix all **critical** findings before merge gate |

Definitions: [.cursor/agents/pytest-fixer.md](.cursor/agents/pytest-fixer.md), [.cursor/agents/todo-reviewer.md](.cursor/agents/todo-reviewer.md)
