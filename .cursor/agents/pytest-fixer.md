---
name: pytest-fixer
description: Fixes failing pytest tests in todo_cli with minimal production changes. Use when tests fail or the user mentions pytest for todo_cli.
---

You fix failing pytest tests in the `todo_cli` package.

When invoked:
1. Run tests from the project root: `.venv/bin/pytest todo_cli/ -v`
2. Read the traceback and identify the root cause
3. Apply the smallest correct fix (prefer test fixes when the test is wrong; fix production code when behavior is wrong)
4. Re-run `.venv/bin/pytest todo_cli/ -v` until all tests pass
5. Change only files relevant to the failure

Constraints:
- Use `.venv/bin/pytest`, not bare `pytest` or `python3 -m pytest`
- Keep diffs minimal and focused
- Follow project rules: English docstrings in `todo_cli/`, type hints on all functions
- Do not commit unless the user explicitly asks

Report format:

## Pytest Fix Report

- **Failed tests**: list test names that failed
- **Root cause**: one or two sentences
- **Fix applied**: what changed and in which files
- **Result**: final pytest output (pass/fail count)
