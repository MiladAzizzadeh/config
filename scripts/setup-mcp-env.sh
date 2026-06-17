#!/usr/bin/env bash
# Deprecated: GitHub MCP now reads GITHUB_TOKEN from project .env via scripts/github-mcp.sh.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ENV_FILE="$ROOT/.env"

echo "This script is no longer required." >&2
echo "GitHub MCP loads GITHUB_TOKEN from $ENV_FILE automatically." >&2

if [[ ! -f "$ENV_FILE" ]]; then
  echo "Copy .env.example to .env and set GITHUB_TOKEN, then restart Cursor." >&2
  exit 1
fi

echo "OK: $ENV_FILE exists. Restart Cursor if GitHub MCP still shows an error." >&2
