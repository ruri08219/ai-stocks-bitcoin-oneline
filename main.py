#!/usr/bin/env python3
"""Entry for make.fun bounty: AI Stocks or Bitcoin: One Line, One Year Out.

Writes one sharp line (<=180 chars) calling whether AI stocks or Bitcoin
outperforms over the next 12 months, and why, to /output/entry.txt.

Two candidates were drafted against the judge brief (clear call naming
both sides, bold conviction, crisp why, memorable phrasing, tight
English). The default line won: its "rent vs next believer" comparison
gives a concrete cash-flow reason a reader grasps in one pass, while
the runner-up's "only has to survive" logic explains endurance, not
outperformance. Set VARIANT=B to write the runner-up instead.
"""

import os

WINNER = (
    "AI stocks beat Bitcoin over the next 12 months: Microsoft and "
    "Nvidia collect rent from every scared CFO, while Bitcoin waits "
    "for the next believer."
)

RUNNER_UP = (
    "Bitcoin beats AI stocks over the next 12 months: Nvidia must sell "
    "more chips every quarter, but Bitcoin only has to survive the "
    "Fed \u2014 and it already has."
)


def main() -> None:
    line = RUNNER_UP if os.environ.get("VARIANT") == "B" else WINNER
    assert 1 <= len(line) <= 180 and line.strip(), "line breaks the gate"
    out = os.environ.get("OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
