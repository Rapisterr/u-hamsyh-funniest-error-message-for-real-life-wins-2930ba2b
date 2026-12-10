#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — entry 1.

Writes the winning single-sentence error message to /output/entry.txt.
One sentence, 16 words, 113 characters, with a realistic deadpan code.
"""

import os

LINE = "ERR_ROOM_PURPOSE_MISSING: You entered the room with purpose, but the purpose has expired and cannot be recovered."


def main():
    # Gate guard: the sealed scorer needs 1-180 chars, one sentence, <=25 words.
    assert 1 <= len(LINE) <= 180, "line outside 1-180 chars"
    assert len(LINE.split()) <= 25, "line over 25 words"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
