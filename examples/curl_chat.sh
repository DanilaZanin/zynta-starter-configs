#!/usr/bin/env bash
set -euo pipefail

: "${ZYNTA_API_KEY:?Set ZYNTA_API_KEY before running}"
MODEL="${ZYNTA_MODEL:-deepseek-v4-flash}"

curl -fsS -D - https://zynta.app/v1/chat/completions \
  -H "Authorization: Bearer ${ZYNTA_API_KEY}" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"${MODEL}\",
    \"messages\": [
      {\"role\": \"user\", \"content\": \"Explain HTTP 429 retry headers in two sentences.\"}
    ],
    \"temperature\": 0.2
  }"
