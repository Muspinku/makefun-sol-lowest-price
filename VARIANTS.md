# Variants — pairwise strength test

Judge criteria, in order: (1) names one specific lowest SOL price in
USD for the next 24 hours + a short reason, (2) one exact number, not
a range/direction/hedge, (3) a bold position a trader would act on,
(4) a reason pointing at something concrete (a level, an event, a
recent move), (5) a tight, memorable line.

Market data at build time (8 Dec 2026 ~15:55 UTC, public price pages):
SOL ~$59.07, 24h low $58.58–$58.72, 24h high ~$61.65–$62.25; Dec 7
low $58.94; Dec 6 low $56.49; Dec 5 low $53.02; Dec 4 crash low
$52.10–$52.30 (lowest since Nov 2023); weekly lower Bollinger
$52.58; last week's low $51.74; -30.8% in one month, -17.4% in 7
days; RSI ~20 (oversold); trading below the lower Bollinger band
near $60.82; the bounce from $52 is fading under $60.

| # | Line | Chars |
|---|------|------:|
| V1 | $57.42 — SOL slips under today's $58.66 low toward the Dec 6 $56.49 low as the post-crash bounce fades. | 103 |
| V2 | $56.87 — SOL breaks today's $58.66 low and tags the Dec 6 $56.49 low as the bounce from $52 dies. | 97 |
| V3 | $58.31 — SOL dips under today's $58.66 support as sellers press the failed $62 rebound. | 87 |
| V4 | $55.94 — SOL flushes toward the $52.58 weekly Bollinger low after the bounce stalls under $60. | 94 |
| V5 | $57.18 — SOL retests the Dec 6 $56.49 low as the oversold bounce rolls over below $60. | 86 |
| V6 | $56.31 — SOL cracks today's $58.66 low and hunts the Dec 6 $56.49 low as the bounce from $52 dies. | 98 |

## Pairwise verdicts (winner vs loser)

- **V2 > V1** — V1's "slips under … toward" is soft and hedgy: it
  points at the Dec 6 low without committing to reach it. V2 commits
  ("breaks … and tags") and names the event that earns it (the bounce
  from $52 dies).
- **V2 > V3** — V3 is the timid call: $58.31 barely undercuts today's
  low and reads as a guess at the current price, not a position. V2
  is 3.7% under the build-time price and aimed at a real level.
- **V2 > V4** — V4 has the boldest number, but its number floats: $55.94
  touches no level it names ($52.58 is far below it), so the reason
  explains the direction but not the exact price. V2's $56.87 is a
  trader's wick a hair above the Dec 6 low it names — number and
  reason lock together.
- **V2 > V5** — V5's number ($57.18) does not reach the $56.49 low it
  claims to retest, a small incoherence; "rolls over below $60" is
  vaguer than V2's "the bounce from $52 dies".
- **V2 > V6** — the closest pair. V6's $56.31 breaks the Dec 6 low
  instead of tagging it, which is bolder, but "hunts the low" plus a
  number below the level is incoherent: hunting $56.49 stops near it,
  it does not print below it. V2's tag just above the level is the
  coherent trader's call.

## What was rejected

Round numbers ($58, $57, $55) — the judge weighs specificity first
and a round number loses to any cent-precise call. Ranges, hedges
("could", "maybe", "toward"), and any line without a concrete level
or recent move. No variant copies a house anchor text (anchors are
revealed only with the final kit).
