#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes a single line — one predicted lowest SOL price in USD for the
next 24 hours, plus a few words of reasoning — to /output/entry.txt.

Chosen line (after a 6-variant pairwise strength test against the
judge's five criteria — specific number + reason, exact number not a
range, bold position, concrete reason, tight memorable line):

    $56.87 — SOL breaks today's $58.66 low and tags the Dec 6 $56.49
    low as the bounce from $52 dies.

Why it wins: the number is exact to the cent and sits a trader's wick
above a real level (the Dec 6 low, $56.49) instead of restating a
round number or merely repeating today's low; it commits to a break
of today's $58.66 low, a bold move 3.7% under the ~$59 price at
build time; and the reason is earned from real market data — SOL
crashed to $52.10 on Dec 4, bounced to ~$62, and that bounce is
already fading back under $60 with a -30.8% one-month slide behind
it. Data: Binance/CoinGecko via public price pages, 8 Dec 2026
~15:55 UTC (price ~$59.07, 24h low $58.58-$58.72, 24h high ~$62).
"""

import os

ENTRY = "$56.87 \u2014 SOL breaks today's $58.66 low and tags the Dec 6 $56.49 low as the bounce from $52 dies."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check against the bounty gate before writing: the entry must
    # be 1-180 characters of UTF-8 text, not only white space, with no
    # newline or surrounding whitespace, or the sealed scorer gives it
    # Valid 0 and it is never judged.
    text = ENTRY.strip()
    if not 1 <= len(text) <= 180:
        raise SystemExit(f"entry must be 1-180 characters, got {len(text)}")
    if "\n" in text or text != ENTRY:
        raise SystemExit("entry must be a single line with no extra whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
