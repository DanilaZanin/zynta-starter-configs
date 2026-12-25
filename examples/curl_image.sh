#!/usr/bin/env bash
set -euo pipefail

: "${ZYNTA_API_KEY:?Set ZYNTA_API_KEY before running}"
MODEL="${ZYNTA_IMAGE_MODEL:-grok-imagine-2}"

curl -fsS https://zynta.app/v1/images/generations \
  -H "Authorization: Bearer ${ZYNTA_API_KEY}" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"${MODEL}\",
    \"prompt\": \"Minimal dark-mode developer desk, amber rim lighting, matte aluminum laptop, photo\",
    \"size\": \"1024x1024\"
  }"
