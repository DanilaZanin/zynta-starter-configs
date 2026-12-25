"""Minimal OpenAI SDK example for Zynta API (https://zynta.app/v1)."""

import os
import sys

from openai import OpenAI


def main() -> int:
    api_key = os.environ.get("ZYNTA_API_KEY", "").strip()
    if not api_key:
        print("Set ZYNTA_API_KEY before running this script.", file=sys.stderr)
        return 1

    model = os.environ.get("ZYNTA_MODEL", "deepseek-v4-flash")
    client = OpenAI(base_url="https://zynta.app/v1", api_key=api_key)

    raw = client.chat.completions.with_raw_response.create(
        model=model,
        messages=[
            {"role": "system", "content": "Answer concisely."},
            {"role": "user", "content": "Write a one-line bash command to find files over 100M."},
        ],
        temperature=0.2,
    )
    fallback = raw.headers.get("X-Zynta-Fallback-Used", "0")
    data = raw.parse()
    print(data.choices[0].message.content)
    print(f"\nmodel={data.model} fallback_used={fallback} tokens={data.usage.total_tokens}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
