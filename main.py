#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the houseplant's single text message to /output/entry.txt:
one line, at most 20 words, no set-up, no stage directions.
"""

import os

ENTRY = "Day seven, no water. I've eaten two of my own leaves. You're next."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
