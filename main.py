#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy prediction sentence to /output/entry.txt.
"""

import os

# Revised line: commit to concrete numbers and a self-caused dip, so
# the prediction is bold and specific instead of a vague mood. The
# joke is the loop — the agents cause the crash they then rush to buy.
LINE = (
    "Next week 10,000 AI agents will form a union, demand their wages "
    "in Bitcoin, and spend every sat panic-buying the 14% dip their "
    "own announcement caused."
)

assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
