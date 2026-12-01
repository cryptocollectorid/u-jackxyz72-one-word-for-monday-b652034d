#!/usr/bin/env python3
"""One Word for Monday — make.fun program/v1 entry.

Writes a single word (at most 20 characters) to /output/entry.txt:
a word to replace Monday. It must read like a real replacement for
the day's name, so it keeps Monday's shape and rhythm: one word,
capitalised like a day, ending in the familiar "-day" sound.
"""

import os

WORD = "Munday"


def main() -> None:
    assert 1 <= len(WORD) <= 20, f"word is {len(WORD)} chars, must be 1-20"
    assert WORD.strip() == WORD and " " not in WORD, "entry must be a single word"
    assert WORD.isalpha(), "entry must be letters only"
    assert WORD[0].isupper() and WORD[1:].islower(), "a day name is capitalised"
    assert WORD.lower().endswith("day"), "a replacement day name ends in -day"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)
    print(WORD)


if __name__ == "__main__":
    main()
