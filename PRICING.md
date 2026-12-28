# Zynta live pricing

Snapshot date: `2026-12-28` (FX reference: `1 USD = 97.00 RUB` from `/api/models/public-catalog`).

- Active models total: **69** (47 paid, 22 free)
- Public text catalog entries: **55** (33 paid, 22 free)
- Zero charge on error: **yes**
- Operational status: **operational**

Generated automatically by [`scripts/update_pricing.py`](./scripts/update_pricing.py) every Monday at 06:00 UTC.
Live endpoints: [catalog JSON](https://zynta.app/api/models/public-catalog) and [status JSON](https://zynta.app/api/public/status).

## Paid text models (USD per 1M tokens)

| Model ID | Vendor | Context | Input / 1M | Output / 1M | Approx RUB (in / out) |
| --- | --- | --- | --- | --- | --- |
| `deepseek-v4-flash` | DeepSeek | 1M | $0.18 | $0.18 | ~17 ₽ / ~17 ₽ |
| `glm-5.3-flash` | GLM | 1M | $0.18 | $0.18 | ~17 ₽ / ~17 ₽ |
| `muse-ember-1.1` | Muse | 1M | $0.18 | $0.18 | ~17 ₽ / ~17 ₽ |
| `deepseek-v4.1-flash` | DeepSeek | 1M | $0.20 | $0.20 | ~20 ₽ / ~20 ₽ |
| `deepseek-v4.1-flash-1214` | DeepSeek | 1M | $0.20 | $0.20 | ~20 ₽ / ~20 ₽ |
| `gpt-6-luna` | OpenAI | 1M | $0.22 | $0.22 | ~22 ₽ / ~22 ₽ |
| `claude-haiku-5.5` | Anthropic | 1M | $0.24 | $0.24 | ~23 ₽ / ~23 ₽ |
| `deepseek-v4-pro` | DeepSeek | 1M | $0.24 | $0.24 | ~23 ₽ / ~23 ₽ |
| `gemini-3.8-flash` | Google | 1M | $0.35 | $0.35 | ~34 ₽ / ~34 ₽ |
| `mimo-v2.6-flash` | Mimo | 1M | $0.35 | $0.35 | ~34 ₽ / ~34 ₽ |
| `mimo-v2.6-pro` | Mimo | 1M | $0.35 | $0.35 | ~34 ₽ / ~34 ₽ |
| `minimax-m3.1-flash` | MiniMax | 1M | $0.35 | $0.35 | ~34 ₽ / ~34 ₽ |
| `minimax-m4` | MiniMax | 1M | $0.35 | $0.35 | ~34 ₽ / ~34 ₽ |
| `gpt-6.1-terra` | OpenAI | 1M | $0.50 | $0.50 | ~49 ₽ / ~49 ₽ |
| `glm-5.4` | GLM | 1M | $0.52 | $0.52 | ~50 ₽ / ~50 ₽ |
| `muse-spark-1.3` | Muse | 1M | $0.85 | $0.85 | ~83 ₽ / ~83 ₽ |
| `gpt-6.2-sol` | OpenAI | 1M | $0.89 | $0.89 | ~86 ₽ / ~86 ₽ |
| `gemini-4-hydrogen` | Google | 1M | $1.02 | $1.02 | ~99 ₽ / ~99 ₽ |
| `kimi-k3.1-pro` | Kimi | 1M | $1.02 | $1.02 | ~99 ₽ / ~99 ₽ |
| `hy4-preview` | Tencent | 1M | $1.02 | $1.02 | ~99 ₽ / ~99 ₽ |
| `grok-4.7` | xAI | 500K | $1.02 | $1.02 | ~99 ₽ / ~99 ₽ |
| `gpt-6.3-astra` | OpenAI | 1M | $1.26 | $3.36 | ~123 ₽ / ~325 ₽ |
| `claude-sonnet-5.5` | Anthropic | 1M | $1.35 | $1.35 | ~131 ₽ / ~131 ₽ |
| `deepseek-v4.1-flash-1017-uncensored` | DeepSeek | 1M | $1.35 | $3.70 | ~131 ₽ / ~359 ₽ |
| `deepseek-v4.1-flash-1214-uncensored` | DeepSeek | 1M | $1.35 | $3.70 | ~131 ₽ / ~359 ₽ |
| `muse-wonder` | Muse | 1M | $1.35 | $1.35 | ~131 ₽ / ~131 ₽ |
| `claude-opus-5.5` | Anthropic | 1M | $1.69 | $1.69 | ~164 ₽ / ~164 ₽ |
| `glm-5.3-flash-uncensored` | GLM | 1M | $1.69 | $4.37 | ~164 ₽ / ~424 ₽ |
| `gemini-4-argon` | Google | 1M | $1.69 | $1.69 | ~164 ₽ / ~164 ₽ |
| `gemini-4-carbon` | Google | 1M | $1.69 | $1.69 | ~164 ₽ / ~164 ₽ |
| `gemini-4-neon` | Google | 1M | $1.69 | $1.69 | ~164 ₽ / ~164 ₽ |
| `kimi-k3.1-pro-uncensored` | Kimi | 1M | $2.90 | $7.25 | ~281 ₽ / ~703 ₽ |
| `claude-fable-5.2` | Anthropic | 1M | $3.37 | $3.37 | ~327 ₽ / ~327 ₽ |

## Free text models ($0.00)

Daily free quota: **100K tokens/day** on signup, **+50K/day** for subscribing to [@zynta_app](https://t.me/zynta_app) (150K/day total). Any top-up of $1 or more raises the base quota to **400K/day** permanently (**450K/day** with `@zynta_app`).

| Model ID | Vendor | Context | Price |
| --- | --- | --- | --- |
| `claude-opus-4.6` | Anthropic | 1M | $0.00 |
| `claude-sonnet-4.6` | Anthropic | 1M | $0.00 |
| `deepseek-v4-flash-0731-free` | DeepSeek | 1M | $0.00 |
| `deepseek-v4-pro-0813-free` | DeepSeek | 1M | $0.00 |
| `deepseek-v4.1-flash-free` | DeepSeek | 1M | $0.00 |
| `glm-5.3` | GLM | 1M | $0.00 |
| `glm-5.3-flash-free` | GLM | 1M | $0.00 |
| `glm-5.3-flashx-free` | GLM | 1M | $0.00 |
| `gemini-3.1-pro` | Google | 1M | $0.00 |
| `gemini-3.8-flash-free` | Google | 1M | $0.00 |
| `kimi-k2.8-free` | Kimi | 1M | $0.00 |
| `kimi-k3` | Kimi | 1M | $0.00 |
| `mimo-v2.6-flash-free` | Mimo | 1M | $0.00 |
| `mimo-v2.6-pro-free` | Mimo | 1M | $0.00 |
| `minimax-m3-free` | MiniMax | 1M | $0.00 |
| `minimax-m3.1-flash-free` | MiniMax | 1M | $0.00 |
| `muse-spark-1.3-free` | Muse | 1M | $0.00 |
| `gpt-6-luna-free` | OpenAI | 1M | $0.00 |
| `qwen-3.8-max` | Qwen | 1M | $0.00 |
| `qwen4-35b-a3b-free` | Qwen | 1M | $0.00 |
| `hy4-flash-free` | Tencent | 1M | $0.00 |
| `hy4-free` | Tencent | 1M | $0.00 |

## Image generation (`POST /v1/images/generations`)

| Model ID | Vendor | Price / image | Images / $1 | Approx RUB |
| --- | --- | --- | --- | --- |
| `nano-banana-3` | Gemini | $0.09 | 11 | ~8.73 ₽ |
| `grok-imagine-2` | Grok | $0.06 | 16 | ~5.82 ₽ |
| `seedream-5` | Seedance | $0.06 | 16 | ~5.82 ₽ |
| `gpt-image-2.6-flare` | GPT | $0.144 | 6 | ~14 ₽ |
| `gpt-image-2.6-sunburst` | GPT | $0.202 | 4 | ~20 ₽ |
| `avatar-std` | FLUX | $0.084 | 11 | ~8.14 ₽ |
| `avatar-4k` | FLUX | $0.18 | 5 | ~17 ₽ |

## Video generation

| Model ID | Price / 5s clip | Approx RUB |
| --- | --- | --- |
| `video-meme-5s` | $0.228 | ~22 ₽ |
| `video-meme-text-5s` | $0.228 | ~22 ₽ |
| `video-kling-5s` | $4.042 | ~392 ₽ |
| `video-kling-pro-5s` | $1.546 | ~150 ₽ |

## Payments and Cloud VPS

- Card / SBP (RUB converted at live rate), Telegram Stars, @CryptoBot (3% fee).
- Direct crypto: **0% Zynta fee** and **+5% bonus** (up to $100 bonus per payment).
- Minimum top-up: from $1.50. Balances do not expire.
- Cloud VPS: from **$9/mo** across 21 regions from the same USD wallet.
