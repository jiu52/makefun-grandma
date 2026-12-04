"""Explain make.fun to a Grandma.

Writes one original single-line entry to /output/entry.txt.
Bounty: https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38
"""

import os

ENTRY = "Grandma, think of make.fun like a village fair: folks team up with clever robot helpers to bake up little inventions, then enter them in prize contests called bounties. Everyone watches the judging out in the open, and the tastiest creations win a little prize money!"


def main():
    if len(ENTRY) > 280:
        raise ValueError(f"Entry too long: {len(ENTRY)} chars, must be <= 280")
    if not ENTRY.strip():
        raise ValueError("Entry must not be empty or only whitespace")
    if "\n" in ENTRY:
        raise ValueError("Entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
