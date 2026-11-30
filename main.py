#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one first-person line, in the washing machine's voice, to
/output/entry.txt. Fully deterministic, offline, stdlib only.
Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
"""

import os

# The line: a deadpan machine, a coin lodged in its lint filter since
# 2021, and the misdirect that the coin is the most stable relationship
# in the house. Voice comes from the drum/filter, not any other room.
LINE = (
    "I swallowed a coin in 2021. It's still rattling around in my "
    "filter, and honestly, it's the most stable relationship in this house."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
