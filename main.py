#!/usr/bin/env python3
"""The Printer Apology (account B).

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back on /output/entry.txt when the variable is empty.
It has to be UTF-8 text, exactly one line, 1-120 characters,
not blank, with no control characters in it.

The bit: the printer says sorry and complains back in the same breath —
cheap paper, fake surprise, feelings that are jammed too.
Printer logic all the way down, punchline at the end.
"""

import os

LINE = "Sorry I jammed again. You feed me the cheapest paper, then act surprised. I have feelings. Right now they're jammed."


def fail(message: str) -> None:
    """Stop the run with a short explanation of what went wrong."""
    raise SystemExit(message)


def build_line() -> str:
    """Return the line, validated as a single in-range line."""
    line = LINE.strip()
    if not line or "\n" in line or "\r" in line:
        fail("entry must be one non-empty line")
    if any(ord(ch) < 32 for ch in line):
        fail("entry must not contain control characters")
    if not 1 <= len(line) <= 120:
        fail(f"entry is {len(line)} chars, must be 1-120")
    return line


def write_entry(line: str) -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise SystemExit("round-trip check failed: entry.txt differs")
    return written


def main() -> None:
    written = write_entry(build_line())
    print(f"{written} ({len(written)} chars)")


if __name__ == "__main__":
    main()
