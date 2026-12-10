#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt: one line, at most 200 characters.

The line stakes a concrete, falsifiable claim (an AI agent buying Bitcoin
with its own wallet, no human confirming) and names the open question it
raises (who authorised the trade) rather than hyping a price target.
"""

import os

# One line, plainly about Bitcoin and AI agents in 2027: a specific event
# the end of 2027 could prove right or wrong, honestly hedged with
# "at least one" instead of a sweeping guarantee.
LINE = (
    "By December 2027, at least one AI agent will buy Bitcoin with its "
    "own wallet, no human clicking confirm \u2014 and no one will be "
    "able to say who authorised it."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
