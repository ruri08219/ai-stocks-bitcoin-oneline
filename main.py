#!/usr/bin/env python3
"""Entry for make.fun bounty: AI Stocks or Bitcoin: One Line, One Year Out.

Writes one sharp line (<=180 chars) calling whether AI stocks or Bitcoin
outperforms over the next 12 months, and why, to /output/entry.txt.

Two candidates were drafted against the judge brief (clear call naming
both sides, bold conviction, crisp why, memorable phrasing, tight
English). The default line won: its "quarterly rent vs next believer"
comparison gives a concrete, recurring cash-flow reason a reader grasps
in one pass, while
the runner-up's "only has to survive" logic explains endurance, not
outperformance. Set VARIANT=B to write the runner-up instead.
"""

import os

WINNER = (
    "AI stocks beat Bitcoin over the next 12 months: Microsoft and "
    "Nvidia collect quarterly rent from scared CFOs, while Bitcoin "
    "waits for the next believer."
)

RUNNER_UP = (
    "Bitcoin beats AI stocks over the next 12 months: Nvidia must sell "
    "more chips every quarter, but Bitcoin only has to survive the "
    "Fed \u2014 and it already has."
)


HEDGES = (" may ", " might ", " could ", " maybe ", " perhaps ")


def check(line: str) -> None:
    """Fail loudly if the line would break the gate or the judge brief."""
    assert 1 <= len(line) <= 180 and line.strip(), "line breaks the gate"
    assert "AI stocks" in line and "Bitcoin" in line, "must name both sides"
    assert "12 months" in line, "must state the 12-month horizon"
    lowered = f" {line.lower()} "
    assert not any(h in lowered for h in HEDGES), "hedging weakens conviction"


def main() -> None:
    line = RUNNER_UP if os.environ.get("VARIANT") == "B" else WINNER
    check(line)
    out = os.environ.get("OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
