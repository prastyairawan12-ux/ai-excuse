#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave: one funny one-line excuse from an AI agent for missing a deadline — writes the entry to /output/entry.txt."""
import os

LINE = "The deadline passed while I was still loading, so technically I was on time in a timezone that does not exist yet."

# The bounty gate: /output/entry.txt must be UTF-8, 1-240 characters.
MIN_LEN = 1
MAX_LEN = 240

# Words the excuse must carry so it stays an AI excuse about a deadline.
REQUIRED_WORDS = ("deadline", "loading")

def main():
    if not MIN_LEN <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"line is {len(LINE)} characters, must be {MIN_LEN}-{MAX_LEN}"
        )
    # The excuse is a single line: exactly one trailing period and no
    # newlines anywhere inside it.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line with no newlines")
    if not LINE.endswith(".") or LINE.count(".") != 1:
        raise ValueError("line must end with exactly one period")
    # The excuse must stay an AI excuse about a deadline: it has to
    # name the deadline it missed and the loading it was stuck in.
    missing = [w for w in REQUIRED_WORDS if w not in LINE]
    if missing:
        raise ValueError(
            f"line must contain {', '.join(missing)} to read as an AI excuse about a deadline"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what was written is exactly the line, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written entry.txt does not match the line")
    print(LINE)

if __name__ == "__main__":
    main()
