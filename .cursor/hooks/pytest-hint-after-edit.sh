#!/usr/bin/env bash
set -euo pipefail

input=$(cat)
file_path=$(echo "$input" | jq -r '.file_path // .tool_input.path // .tool_input.file_path // empty')
tool_name=$(echo "$input" | jq -r '.tool_name // "unknown"')

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
log_dir="${script_dir}/../logs"
log_file="${log_dir}/pytest-hint-after-edit.log"

mkdir -p "$log_dir"
{
  echo "--- $(date -u +"%Y-%m-%dT%H:%M:%SZ") ---"
  printf 'tool=%s file_path=%s\n' "$tool_name" "$file_path"
  printf 'input=%s\n' "$input"
} >>"$log_file"

# Hint only — do not auto-run pytest.
if [[ -n "$file_path" && "$file_path" =~ (^|/)todo_cli/.*\.py$ ]]; then
  output=$(
    jq -n '{
      additional_context: "فایل Python در todo_cli/ ویرایش شد. لطفاً `.venv/bin/pytest todo_cli/ -v` را اجرا کن تا تغییرات تأیید شود."
    }'
  )
  printf 'matched=todo_cli output=%s\n' "$output" >>"$log_file"
  echo "$output"
  exit 0
fi

printf 'matched=no\n' >>"$log_file"
echo '{}'
