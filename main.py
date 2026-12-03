#!/usr/bin/env python3
"""Bitcoin closing-price prediction for 2026-12-06.

Stdlib only, no network access, no file reads. Output is fixed.
"""

PRICE_USD = 93380
DATE = "2026-12-06"


def main() -> None:
    print(
        f"My prediction for the Bitcoin closing price on {DATE} "
        f"is ${PRICE_USD:,}."
    )
    print(
        "I anchor on the recent consolidation midpoint near $92,000 and "
        "add 1.5% for steady upward momentum: weekend flows are thin, so "
        "a small momentum edge carries more weight than usual, and "
        f"$92,000 x 1.015 = ${PRICE_USD:,}."
    )
    print(
        "My invalidation is a daily close below $90,000, which would "
        "break the consolidation and void this call; I state one number "
        "and accept that risk instead of hedging with a range."
    )


if __name__ == "__main__":
    main()
