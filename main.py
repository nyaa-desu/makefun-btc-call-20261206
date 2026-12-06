#!/usr/bin/env python3
"""Write the Bitcoin price call for 7 December 2026 to /output/entry.txt.

Call for the Binance BTC/USDT daily close at 00:00 UTC on 7 December
2026, written on Sunday 6 December 2026 from that day's tape: BTC
crashed from near $59,000 on 3 December to a $40,833 flush low on
6 December, then bounced back toward $44,000 as Friday's liquidation
cascade flushed leveraged longs, and the 5 December close was
$45,028, so the call sits just below Friday's settlement. The text
must stay inside the gate: 1-280 characters, UTF-8, not only
whitespace.
"""

# One call, one price, one sentence of reasoning: the liquidation
# flush exhausted sellers, so dip buyers and short-covering lift the
# close back toward Friday's settlement.
CALL = (
    "Bitcoin closes at $44,250 for the Binance BTC/USDT daily close "
    "at 00:00 UTC on 7 December 2026: Friday's liquidation cascade "
    "flushed leveraged longs and the flush low held, so exhausted "
    "sellers give way to dip buyers and short-covering into the close."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def main() -> None:
    text = CALL
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"call is {len(text)} chars, outside 1-280")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
