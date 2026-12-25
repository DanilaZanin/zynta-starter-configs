# zynta-starter-configs

OpenAI-compatible starter configs, curl/Python examples, and a weekly auto-synced pricing table for [Zynta](https://zynta.app/).

One API key covers text, image, and video endpoints over `https://zynta.app/v1`. Billing runs on a single USD balance with live RUB hints, per-key hard spend caps, Telegram alerts at 80% and 100%, auto-fallback (`X-Zynta-Fallback-Used: 1`), and $0 charged on provider errors.

## Links

- Website and console: https://zynta.app/
- Live pricing table (synced weekly): [PRICING.md](./PRICING.md)
- Machine-readable catalog: https://zynta.app/api/models/public-catalog
- Live platform status: https://zynta.app/api/public/status
- Full LLM spec: https://zynta.app/llms.txt
- Telegram bot (API keys and support): https://t.me/zyntabot
- Official channel (+50K free tokens/day): https://t.me/zynta_app

## Quick start

1. Open [zynta.app](https://zynta.app/) or [@zyntabot](https://t.me/zyntabot) and create an API key.
2. Optionally set a hard USD spend cap and model allowlist for the key.
3. Plug `https://zynta.app/v1` and your key into any tool below.

New accounts get 100K free tokens/day across 22 Free models. Subscribing to `@zynta_app` adds +50K/day (150K/day total). Any top-up of $1 or more permanently raises the base free quota to 400K/day (450K/day with `@zynta_app`).

## Included configs

| Tool | File | Notes |
| --- | --- | --- |
| Cursor | [`configs/cursor.json`](./configs/cursor.json) | Custom OpenAI Base URL and sample model IDs |
| Claude Code | [`configs/claude-code.env.example`](./configs/claude-code.env.example) | `ANTHROPIC_BASE_URL` env variables |
| Cline / Roo Code | [`configs/cline.json`](./configs/cline.json) | OpenAI-compatible provider block |
| n8n | [`configs/n8n-openai-credentials.json`](./configs/n8n-openai-credentials.json) | OpenAI credential template |

Never commit real API keys. Copy `.example` values into your local environment or secret store.

## Examples

### Python (`openai` SDK)

```bash
export ZYNTA_API_KEY="sk-zynta-your-key"
python3 examples/python_openai.py
```

See [`examples/python_openai.py`](./examples/python_openai.py).

### curl (chat completion)

```bash
export ZYNTA_API_KEY="sk-zynta-your-key"
bash examples/curl_chat.sh
```

See [`examples/curl_chat.sh`](./examples/curl_chat.sh).

### curl (image generation)

```bash
export ZYNTA_API_KEY="sk-zynta-your-key"
bash examples/curl_image.sh
```

See [`examples/curl_image.sh`](./examples/curl_image.sh).

## Sample capabilities

- **Direct USD billing:** prices per 1M tokens (or per image/clip), no internal coins or expiring credit packs.
- **Spend safety:** hard USD caps per key with Telegram notifications at 80% and 100%.
- **Resilience:** model aliases with automatic fallback (`X-Zynta-Fallback-Used: 1`) and automatic $0 refund on provider errors.
- **Media on the same key:** `POST /v1/images/generations` supports `grok-imagine-2`, `seedream-5`, `nano-banana-3`, `gpt-image-2.6-flare`, and `gpt-image-2.6-sunburst`.
- **Cloud VPS:** servers from $9/mo in 21 regions paid from the same USD wallet, with Docker, PostgreSQL 16, Chromium remote browser, n8n, and Open WebUI presets.

## Automated pricing sync

`scripts/update_pricing.py` uses only the Python standard library and refreshes `PRICING.md` from:

- `https://zynta.app/api/models/public-catalog`
- `https://zynta.app/api/public/status`

GitHub Actions (`.github/workflows/update-pricing.yml`) runs every Monday at 06:00 UTC and commits `PRICING.md` only when numbers change. You can also run it locally:

```bash
python3 scripts/update_pricing.py
```

## License

MIT. See [LICENSE](./LICENSE).
