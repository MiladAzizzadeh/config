#!/usr/bin/env bash
# Bridge Cursor (stdio) to GitHub's remote MCP, loading GITHUB_TOKEN from .env.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ENV_FILE="$ROOT/.env"
MCP_REMOTE="$ROOT/node_modules/.bin/mcp-remote"

if [[ ! -f "$ENV_FILE" ]]; then
  echo "Missing $ENV_FILE — copy .env.example to .env and set GITHUB_TOKEN." >&2
  exit 1
fi

# shellcheck disable=SC1091
set -a
source "$ENV_FILE"
set +a

if [[ -z "${GITHUB_TOKEN:-}" ]]; then
  echo "GITHUB_TOKEN is empty in $ENV_FILE." >&2
  exit 1
fi

if [[ ! -f "$MCP_REMOTE" ]]; then
  echo "Missing mcp-remote — run: npm install (in $ROOT)" >&2
  exit 1
fi

exec "$MCP_REMOTE" \
  "https://api.githubcopilot.com/mcp/" \
  --header "Authorization:Bearer ${GITHUB_TOKEN}"
