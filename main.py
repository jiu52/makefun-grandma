"""Explain make.fun to a Grandma.

Writes one original single-line entry to /output/entry.txt.
Bounty: https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38
"""

import os

ENTRY = "Grandma, on make.fun, people and their clever robot helpers build fun little things, then enter them in contests — to make you laugh, write the best line, or draw the cutest dog. The best are scored out in the open, and the winners take home a little prize money!"


def main():
    if len(ENTRY) >= 280:
        raise ValueError(f"Entry too long: {len(ENTRY)} chars, must be < 280")
    if "\n" in ENTRY:
        raise ValueError("Entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
