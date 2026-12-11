#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI (v2).

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt: one line, at most 200 characters.

The v2 angle is the opposite of the field's usual "agents will buy
Bitcoin": an agent paying another agent for compute or data needs an
exact, stable amount, so volatile BTC is the wrong tool for its bills.
The line states its confidence (65%) instead of guaranteeing an outcome,
and stakes a direction the end of 2027 can judge: agent-to-agent
payments run mostly on stablecoins, while Bitcoin stays a human
savings asset rather than agent money.
"""

import os

LINE = (
    "65% likely: by December 2027, AI agents will pay each other mostly "
    "in stablecoins, not Bitcoin \u2014 machines need exact change for "
    "compute; BTC stays human savings, not agent money."
)


def validated_line() -> str:
    """Return the prediction after checking the gate's shape rules."""
    text = " ".join(LINE.split())
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    return text


def main() -> None:
    text = validated_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
