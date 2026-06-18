#!/usr/bin/env bash
# Run the todo_cli pytest suite from the project root.
#
# One-shot (default):
#   ./scripts/test-todo-cli.sh
#   ./scripts/test-todo-cli.sh todo_cli/tests/test_tasks.py
#
# Loop-friendly check (log failures only; brief OK/FAIL on stderr):
#   ./scripts/test-todo-cli.sh --check
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PYTEST="$ROOT/.venv/bin/pytest"
LOG_DIR="$ROOT/.cursor/logs"
LOG_FILE="$LOG_DIR/test-todo-cli.log"

ensure_venv() {
  if [[ ! -x "$PYTEST" ]]; then
    echo "Missing virtualenv at $ROOT/.venv — run: python3 -m venv .venv && pip install -r requirements.txt" >&2
    exit 1
  fi
}

log_failure() {
  local exit_code=$1
  local output=$2
  mkdir -p "$LOG_DIR"
  {
    echo "=== $(date -u +"%Y-%m-%dT%H:%M:%SZ") exit=$exit_code ==="
    echo "$output"
    echo
  } >>"$LOG_FILE"
}

run_pytest() {
  cd "$ROOT"
  if [[ $# -eq 0 ]]; then
    "$PYTEST" todo_cli/ -v
  else
    "$PYTEST" "$@"
  fi
}

check_mode() {
  ensure_venv
  set +e
  local output
  output="$(run_pytest "$@")" 2>&1
  local exit_code=$?
  set -e

  if [[ $exit_code -ne 0 ]]; then
    log_failure "$exit_code" "$output"
    echo "$(date -u +"%H:%M:%S") FAIL (logged to $LOG_FILE)" >&2
  else
    echo "$(date -u +"%H:%M:%S") OK" >&2
  fi
  exit "$exit_code"
}

if [[ "${1:-}" == "--check" ]]; then
  shift
  check_mode "$@"
fi

ensure_venv

if [[ $# -eq 0 ]]; then
  exec "$PYTEST" todo_cli/ -v
fi

exec "$PYTEST" "$@"
