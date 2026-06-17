#!/usr/bin/env bash
# Expose todo_cli task operations to Cursor via MCP (stdio).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PYTHON="$ROOT/.venv/bin/python"

if [[ ! -x "$PYTHON" ]]; then
  echo "Missing virtualenv at $ROOT/.venv — run: python3 -m venv .venv && pip install -r requirements.txt" >&2
  exit 1
fi

exec "$PYTHON" -m todo_cli.mcp_server
