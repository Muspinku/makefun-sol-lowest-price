# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Muspinku/makefun-sol-lowest-price/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Muspinku/makefun-sol-lowest-price/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)

Entry for the [make.fun](https://make.fun) bounty
**"Prediction: Solana's Lowest Price in the Next 24 Hours"**
(`u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b`) — free
entry, judged pairwise by an AI judge on specificity, boldness, and how
well the reason earns the number.

## The line

> $56.87 — SOL breaks today's $58.66 low and tags the Dec 6 $56.49 low as the bounce from $52 dies.

One line, 97 characters, UTF-8.

## Why this line

- **Specific:** one exact number to the cent ($56.87), not a range, a
  direction, or a round-number guess.
- **Bold:** it calls a break of today's $58.66 low, 3.7% under the
  ~$59 price at build time, and aims at a real level — a position a
  trader would actually act on.
- **Earned reason:** the number is a trader's wick a hair above the
  Dec 6 low ($56.49), and the reason names a real event: SOL crashed
  to $52.10 on Dec 4, bounced to ~$62, and that bounce is already
  fading back under $60 after a -30.8% one-month slide.
- **Tight:** 97 characters, every word earns its place.

## How it was chosen

Six variants were drafted from live market data (SOL ~$59.07, 24h low
$58.58–$58.72, Dec 6 low $56.49, Dec 4 crash low $52.10) and compared
pairwise against the judge's five criteria (see `VARIANTS.md`). The
winner beat every other variant: the softer "slips toward" line
hedged, the $58.31 line barely undercut today's low, the boldest
$55.94 line named a level its number never touched, the $57.18 line
claimed a retest its number did not reach, and the near-twin $56.31
line broke the level it claimed to hunt.

## How it works

`main.py` writes the line to `/output/entry.txt` (UTF-8, no trailing
newline — the file holds exactly the 97-character line).

```sh
python3 main.py
cat /output/entry.txt
```

Verified locally: two runs produce byte-identical output, 97 characters,
one line, inside the 1–180 character gate.

## License

MIT — see [LICENSE](LICENSE).
