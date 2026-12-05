#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one short text to /output/entry.txt: exactly one exact Bitcoin
price in USD for the Binance BTC/USDT daily close on 7 December 2026,
plus one sentence of concrete reasoning naming the level, catalyst and
flow behind that number.

Research (6 Dec 2026, ~04:05 WIB; Binance BTC/USDT daily candles):
  2026-12-03  O 58935  H 59641  L 50855  C 52858   (lost $50k, first time since 2024)
  2026-12-04  O 52853  H 53628  L 41501  C 45500   (NFP miss: -6k jobs vs +80-90k expected)
  2026-12-05  O 45503  H 45900  L 40843  C 43372   (swing low $40,832, daily RSI 12.24)
  Now: ~$43,372, 24h range $40,843-$48,775.

Named, checkable levels behind the call:
  - $40,832  recent swing low / support tested 5 Dec (Binance low $40,843)
  - $41,666  Friday's flash-crash low; reclaim = first sign sellers tire
  - $43,800-$43,900  immediate rejection zone (recovery stalled there 5 Dec)
  - $45,150-$45,620  moving-average resistance above it
  - $46,555  daily pivot; $48,000 long-term-holder break-even
  - $40,000  psychological floor, Glassnode cost-basis cluster, ~3,600 BTC
    of Deribit puts pay off below it
Catalysts: US NFP shock (payrolls -6,000, Sep+Oct revised down 78,000),
US quantum-encryption warning, Standard Chartered cutting its year-end
target to $60,000 on 4 Dec, and a Fed rate hike widely expected on
9 December — traders de-risk into that meeting.

Call logic: daily RSI 12.24 is deep oversold, so the bounce off the
$40,832 low has room to run, but the first real supply sits at the
$43,800-$43,900 rejection zone and, with the Fed hike two days away,
buyers will not chase through it. The close lands just inside the
bottom of that zone: $43,847.
"""

import re
import sys
from pathlib import Path

# The call: one exact price (to the dollar, non-round, inside the named
# rejection zone) and one sentence of reasoning that derives it.
PRICE_USD = 43847
ENTRY_TEXT = (
    "$43,847 \u2014 Bitcoin's bounce off the $40,832 swing low, daily RSI "
    "at 12, stalls inside the $43,800\u2013$43,900 rejection zone as "
    "traders de-risk ahead of the Fed's expected 9 December hike."
)


def validate(text: str) -> None:
    """The gate: UTF-8, 1-240 chars, exactly one exact price call."""
    if not (1 <= len(text) <= 240):
        raise ValueError(f"entry is {len(text)} chars, must be 1-240")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    prices = re.findall(r"\$\d[\d,]*", text)
    # The call price plus the levels it is derived from: swing low and
    # the two edges of the rejection zone.
    if len(prices) != 4:
        raise ValueError(f"expected 4 $-figures (call + 3 levels), got {prices}")
    call = prices[0]
    if call != f"${PRICE_USD:,}":
        raise ValueError(f"call price {call} != ${PRICE_USD:,}")
    # No hedge words, no range as the call, no second guess.
    if re.search(r"\b(roughly|around|about|maybe|~)\b", text, re.I):
        raise ValueError("hedge word found in entry")
    if text.count(".") > 1:  # one sentence of reasoning, one terminator
        raise ValueError("entry must be a single sentence of reasoning")


def main() -> int:
    validate(ENTRY_TEXT)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY_TEXT, encoding="utf-8")
    print(ENTRY_TEXT)
    print(f"[{len(ENTRY_TEXT)} chars]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
