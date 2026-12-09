#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short, concrete plan for making $1,000 in the first week
with an AI agent to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Deterministic: stdlib only, no clock, no network, no randomness.
"""

import os

ENTRY = (
    "Day 1: your AI agent finds 200 local dentists and plumbers on Google Maps "
    "with no online booking, then writes each a two-line email offering a $250 "
    "AI receptionist page that answers calls and books appointments. Cost to "
    "start: $0 - free agent, free email, free hosting. Days 2-3: the agent "
    "sends all 200 emails and follows up once. Expect 8-12 replies, 5 calls, "
    "2-3 buyers. Day 4: the agent builds each page in under an hour from a "
    "template you approve, so nothing ships without your say-so. Day 5: "
    "invoice each buyer $250 by card link or bank transfer; 4 buyers x $250 "
    "= $1,000, and the money lands the same day, minus about 3% card fees "
    "(about $30). If only 2 buy, the agent emails 200 more businesses on day "
    "5 and closes 2 more by day 7 - the second batch costs nothing but time. "
    "First action today: tell your agent, 'Find 200 local dentists with no "
    "booking page and draft the email.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
