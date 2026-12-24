#!/usr/bin/env bash
set -euo pipefail
: "${AIM_API_KEY:?Set AIM_API_KEY first}"

curl --fail-with-body https://app.aimarketplace.cloud/v1/chat/completions \
  -H "Authorization: Bearer $AIM_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"deepseek-v4.1-flash","messages":[{"role":"user","content":"Hello!"}]}'
