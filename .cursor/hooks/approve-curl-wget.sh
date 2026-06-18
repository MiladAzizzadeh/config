#!/usr/bin/env bash
set -euo pipefail

input=$(cat)
command=$(echo "$input" | jq -r '.command // empty')

if echo "$command" | grep -qE '(^|[[:space:]/|;&])(curl|wget)\b'; then
  # NOTE: Cursor currently ignores permission:"ask" (known bug). Only "deny"
  # is enforced, so we block curl/wget until the user explicitly approves
  # the shell command in the Cursor UI (Agent → Auto-run → Ask every time).
  escaped_cmd=$(printf '%s' "$command" | jq -Rs .)
  jq -n \
    --argjson cmd "$escaped_cmd" \
    '{
      permission: "deny",
      user_message: ("دانلود از اینترنت (curl/wget) نیاز به تأیید صریح شما دارد.\n\nبرای اجرا، دستور زیر را در دیالوگ تأیید Cursor تأیید کنید یا آن را خودتان در ترمینال اجرا کنید:\n\n" + $cmd),
      agent_message: "Shell hook blocked curl/wget. Do not retry automatically. Tell the user the command was blocked and they must approve it in Cursor or run it manually in a terminal."
    }'
  exit 0
fi

echo '{"permission": "allow"}'
