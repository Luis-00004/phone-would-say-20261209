#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — Luis entry.

Writes one line, in the phone's own voice, to /output/entry.txt.
"""

LINE = "I know your 3 a.m. search history, your deleted texts, and your mom's number, so charge me before my battery dies and I start talking."


def main():
    import os

    # Per-part validation before writing.
    clauses = LINE.split(",")
    for clause in clauses:
        part = clause.strip()
        assert part, "empty clause in LINE"
        assert all(ord(c) < 128 for c in part), "non-ASCII character in LINE"
    assert 1 <= len(LINE) <= 200, "LINE must be 1-200 characters"
    assert "\n" not in LINE, "LINE must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

    # Self-check: re-read the output and confirm it is byte-identical to LINE.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "output does not match LINE"


if __name__ == "__main__":
    main()
