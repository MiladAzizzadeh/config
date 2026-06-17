#!/usr/bin/env bash
set -euo pipefail

input=$(cat)

server=$(
  echo "$input" | jq -r '
    .server
    // .metadata.server
    // .url
    // .command
    // "unknown"
  '
)
tool_name=$(echo "$input" | jq -r '.tool_name // "unknown"')

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
log_dir="${script_dir}/../logs"
log_file="${log_dir}/mcp-tools.log"

mkdir -p "$log_dir"
printf '%s server=%s tool=%s\n' "$(date -u +"%Y-%m-%dT%H:%M:%SZ")" "$server" "$tool_name" >>"$log_file"

echo '{"permission": "allow"}'
