#!/usr/bin/env python3
"""Fetch live Zynta public pricing and regenerate PRICING.md (stdlib only)."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path

CATALOG_URL = "https://zynta.app/api/models/public-catalog"
STATUS_URL = "https://zynta.app/api/public/status"
DEFAULT_OUT = Path(__file__).resolve().parent.parent / "PRICING.md"


def fetch_json(url: str, timeout: int = 20) -> dict:
    """Fetch JSON via urllib with curl fallback (handles macOS Python SSL gaps)."""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "zynta-starter-configs-pricing-sync/1.0",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, OSError):
        proc = subprocess.run(
            ["curl", "-fsS", "--max-time", str(timeout + 5), url],
            capture_output=True,
            text=True,
            check=True,
        )
        return json.loads(proc.stdout)


def fmt_usd(raw: object, decimals: int = 2) -> str:
    try:
        val = Decimal(str(raw))
    except (InvalidOperation, ValueError):
        return "-"
    if val == 0:
        return "$0.00"
    if decimals == 3 or (val < Decimal("0.10") and decimals == 2):
        text = f"{val:.3f}".rstrip("0")
        if text.endswith("."):
            text += "00"
        elif len(text.split(".")[1]) == 1:
            text += "0"
        return f"${text}"
    return f"${val:.{decimals}f}"


def fmt_rub(raw_usd: object, fx_rate: Decimal) -> str:
    try:
        rub = Decimal(str(raw_usd)) * fx_rate
    except (InvalidOperation, ValueError):
        return "-"
    if rub == 0:
        return "0 ₽"
    if rub < Decimal("10"):
        return f"~{rub:.2f} ₽"
    return f"~{rub:.0f} ₽"


def fmt_ctx(tokens: object) -> str:
    if not isinstance(tokens, int) or tokens <= 0:
        return "-"
    if tokens >= 1_000_000:
        m = tokens / 1_000_000
        return f"{int(m)}M" if m.is_integer() else f"{m:.1f}M"
    return f"{round(tokens / 1000)}K"


def clean_cell(val: object) -> str:
    text = str(val or "").replace("\u2014", "-").replace("|", "\\|").strip()
    return text


def render_markdown(catalog: dict, status: dict) -> str:
    fx_raw = catalog.get("usd_rub_rate", 0)
    try:
        fx = Decimal(str(fx_raw))
    except (InvalidOperation, ValueError):
        fx = Decimal("0")

    models = catalog.get("models") or []
    paid = [m for m in models if m.get("group") != "free"]
    free = [m for m in models if m.get("group") == "free"]

    paid.sort(
        key=lambda m: (
            Decimal(str(m.get("input_per_1m_usd") or "999")),
            str(m.get("vendor") or ""),
            str(m.get("id") or ""),
        )
    )
    free.sort(key=lambda m: (str(m.get("vendor") or ""), str(m.get("id") or "")))

    media_models = status.get("media_models") or []
    images = [m for m in media_models if m.get("category") == "image"]
    videos = [m for m in media_models if m.get("category") == "video"]

    updated_raw = status.get("updated_at") or datetime.now(timezone.utc).isoformat()
    updated_date = str(updated_raw)[:10]

    lines: list[str] = [
        "# Zynta live pricing",
        "",
        f"Snapshot date: `{updated_date}` (FX reference: `1 USD = {fx:.2f} RUB` from `/api/models/public-catalog`).",
        "",
        f"- Active models total: **{status.get('active_models_total', len(models))}** "
        f"({status.get('active_paid_models', len(paid))} paid, "
        f"{status.get('active_free_models', len(free))} free)",
        f"- Public text catalog entries: **{len(models)}** ({len(paid)} paid, {len(free)} free)",
        f"- Zero charge on error: **{'yes' if status.get('zero_charge_on_error') else 'check status'}**",
        f"- Operational status: **{clean_cell(status.get('overall_status', 'unknown'))}**",
        "",
        "Generated automatically by [`scripts/update_pricing.py`](./scripts/update_pricing.py) every Monday at 06:00 UTC.",
        "Live endpoints: [catalog JSON](https://zynta.app/api/models/public-catalog) and [status JSON](https://zynta.app/api/public/status).",
        "",
        "## Paid text models (USD per 1M tokens)",
        "",
        "| Model ID | Vendor | Context | Input / 1M | Output / 1M | Approx RUB (in / out) |",
        "| --- | --- | --- | --- | --- | --- |",
    ]

    for m in paid:
        in_usd = m.get("input_per_1m_usd")
        out_usd = m.get("output_per_1m_usd")
        rub_pair = f"{fmt_rub(in_usd, fx)} / {fmt_rub(out_usd, fx)}" if fx > 0 else "-"
        lines.append(
            f"| `{clean_cell(m.get('id'))}` | {clean_cell(m.get('vendor'))} "
            f"| {fmt_ctx(m.get('context_tokens'))} "
            f"| {fmt_usd(in_usd)} | {fmt_usd(out_usd)} | {rub_pair} |"
        )

    lines.extend(
        [
            "",
            "## Free text models ($0.00)",
            "",
            "Daily free quota: **100K tokens/day** on signup, **+50K/day** for subscribing to "
            "[@zynta_app](https://t.me/zynta_app) (150K/day total). Any top-up of $1 or more "
            "raises the base quota to **400K/day** permanently (**450K/day** with `@zynta_app`).",
            "",
            "| Model ID | Vendor | Context | Price |",
            "| --- | --- | --- | --- |",
        ]
    )

    for m in free:
        lines.append(
            f"| `{clean_cell(m.get('id'))}` | {clean_cell(m.get('vendor'))} "
            f"| {fmt_ctx(m.get('context_tokens'))} | $0.00 |"
        )

    if images:
        lines.extend(
            [
                "",
                "## Image generation (`POST /v1/images/generations`)",
                "",
                "| Model ID | Vendor | Price / image | Images / $1 | Approx RUB |",
                "| --- | --- | --- | --- | --- |",
            ]
        )
        for m in images:
            per_dollar = m.get("per_dollar")
            per_dollar_str = str(per_dollar) if per_dollar is not None else "-"
            rub_str = fmt_rub(m.get("price_usd"), fx) if fx > 0 else "-"
            lines.append(
                f"| `{clean_cell(m.get('id'))}` | {clean_cell(m.get('vendor'))} "
                f"| {fmt_usd(m.get('price_usd'), decimals=3)} | {per_dollar_str} | {rub_str} |"
            )

    if videos:
        lines.extend(
            [
                "",
                "## Video generation",
                "",
                "| Model ID | Price / 5s clip | Approx RUB |",
                "| --- | --- | --- |",
            ]
        )
        for m in videos:
            rub_str = fmt_rub(m.get("price_usd"), fx) if fx > 0 else "-"
            lines.append(
                f"| `{clean_cell(m.get('id'))}` | {fmt_usd(m.get('price_usd'), decimals=3)} | {rub_str} |"
            )

    lines.extend(
        [
            "",
            "## Payments and Cloud VPS",
            "",
            "- Card / SBP (RUB converted at live rate), Telegram Stars, @CryptoBot (3% fee).",
            "- Direct crypto: **0% Zynta fee** and **+5% bonus** (up to $100 bonus per payment).",
            "- Minimum top-up: from $1.50. Balances do not expire.",
            "- Cloud VPS: from **$9/mo** across 21 regions from the same USD wallet.",
            "",
        ]
    )

    content = "\n".join(lines)
    if "\u2014" in content:
        raise ValueError("Em dash detected in generated PRICING.md")
    return content


def main() -> int:
    parser = argparse.ArgumentParser(description="Regenerate PRICING.md from Zynta public API.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output markdown path.")
    parser.add_argument("--catalog-file", type=Path, default=None, help="Optional local catalog JSON.")
    parser.add_argument("--status-file", type=Path, default=None, help="Optional local status JSON.")
    args = parser.parse_args()

    catalog = (
        json.loads(args.catalog_file.read_text(encoding="utf-8"))
        if args.catalog_file
        else fetch_json(CATALOG_URL)
    )
    status = (
        json.loads(args.status_file.read_text(encoding="utf-8"))
        if args.status_file
        else fetch_json(STATUS_URL)
    )

    md = render_markdown(catalog, status)
    args.out.write_text(md, encoding="utf-8")
    print(f"Wrote {args.out} ({len(md)} bytes, {len(catalog.get('models') or [])} text models)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
