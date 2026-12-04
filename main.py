#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes one deterministic SOL/USD price call for tomorrow
(target: 5 Dec 2026, bounty close 13:40 UTC / 20:40 WIB)
to /output/entry.txt. Python 3 stdlib only, no network access.

Research snapshot (4 Dec 2026, ~16:50 WIB / 09:50 UTC):
  * SOL ~$66.73 (Finnhub/Binance SOL/USDT, 2026-12-04 09:49:32 UTC).
  * 4 Dec range so far: open $68.77, high $69.90, low $66.59
    (CoinGlass, data 2026-12-04 16:13 UTC+8: $66.85).
  * 3 Dec: open $70.56, high $71.53, low $62.35, close $68.76 —
    a violent intraday flush (~13% top-to-bottom) followed by a
    sharp V-recovery, i.e. weak longs washed out, dip bought.
  * 2 Dec close $70.55; 1 Dec close $72.49; 7-day range
    $64.45–$73.65, 7-day midpoint ~$69.05; 30-day return ~-28%.
  * Drivers: oversold bounce after the Dec 3 flush, buyers
    defending the $65 zone, relief flow targeting the Dec 4
    high; no fresh catalyst — a technical mean-reversion call,
    capped below the $71.53 Dec 3 high.

Call logic: SOL consolidates near $67 after reclaiming $65,
so the relief bounce extends toward the $69.90 Dec 4 high /
$69.05 7-day midpoint by tomorrow's close. Invalidation is
the Dec 3 flush low $62.35 — a break below it means the
bounce failed and sellers are in control again.

Entry text (2 sentences, within the 1–300 character gate).
"""

import os

ENTRY = (
    "SOL closes tomorrow near $69.50: the Dec 3 flush to $62.35 washed out "
    "weak longs, buyers are defending $65, and the relief bounce targets "
    "the $69.90 Dec 4 high and the $69.05 7-day midpoint. "
    "Invalidated if SOL breaks below $62.35, the Dec 3 low."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check (kit RULES.txt): UTF-8 text, 1-300 chars, 1-2 sentences.
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= 300, f"entry length {len(ENTRY)} outside 1-300"
    assert ENTRY.count(". ") == 1 and ENTRY.endswith("."), \
        "entry must be exactly two sentences"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
