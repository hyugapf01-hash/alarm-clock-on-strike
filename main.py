#!/usr/bin/env python3
"""Alarm clock on strike: one-sentence excuse entry for make.fun.

Writes the excuse to /output/entry.txt (UTF-8, 1-280 chars, one line)
when /output exists, and always prints it.
"""
import os

LINE = (
    "I didn't ring because after years of you slapping snooze at 6:30 "
    "and cursing me at 7:42, I decided your real alarm was panic "
    "and it could clock in today."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 280, f"entry must be 1-280 chars, got {len(line)}"
    assert "\n" not in line, "entry must be one line"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    print(line)


if __name__ == "__main__":
    main()
