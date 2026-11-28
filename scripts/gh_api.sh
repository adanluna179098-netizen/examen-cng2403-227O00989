#!/usr/bin/env bash
set -euo pipefail
method="$1"
endpoint="$2"
data="${3:-}"
cred="$(printf 'protocol=https\nhost=github.com\n\n' | git credential fill)"
token="$(printf '%s\n' "$cred" | sed -n 's/^password=//p')"
args=(-sS -X "$method" -H "Authorization: Bearer $token" -H "Accept: application/vnd.github+json" -H "X-GitHub-Api-Version: 2022-11-28")
if [ -n "$data" ]; then
  if [ "${data:0:1}" = "@" ]; then
    args+=(-H "Content-Type: application/json" --data-binary "@${data:1}")
  else
    args+=(-H "Content-Type: application/json" -d "$data")
  fi
fi
curl "${args[@]}" "https://api.github.com$endpoint"
