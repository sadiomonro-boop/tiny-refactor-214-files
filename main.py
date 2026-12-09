#!/usr/bin/env python3
"""Entry for make.fun: Small Refactor, 214 Files, One Line.

Run this and it writes a single commit-message line to /output/entry.txt.
The line is fixed text, chosen ahead of time, so every run produces the
exact same bytes. Nothing is fetched, nothing is read from the network,
and nothing about the machine can change the result.
"""

import os

# The line itself. Deadpan understatement up front, an absurd diff size
# in the middle, and a cheerful sign-off that admits nothing at the end.
# 61 characters, inside the 1-140 gate, one line, no trailing newline.
LINE = "small refactor: 214 files, +9,418 -9,203, nothing to see here"

LIMIT = 140
TARGET = "/output/entry.txt"


def check(line: str) -> str:
    """Return the line after proving it fits the competition gate."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty or only whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry line is {len(text)} chars, over the {LIMIT} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry line must stay on a single line")
    return text


def run() -> int:
    """Validate the line, write it out byte for byte, return its length."""
    text = check(LINE)
    folder = os.path.dirname(TARGET)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No newline at the end: the gate counts characters, and the
    # tie-break rewards fewer bytes, so the file holds exactly the line.
    with open(TARGET, "w", encoding="utf-8") as out:
        out.write(text)
    # Read it back: a write that silently lost a byte would pass the
    # gate check above and still fail grading, so confirm it here.
    with open(TARGET, "r", encoding="utf-8") as back:
        if back.read() != text:
            raise IOError(f"wrote {TARGET} but it does not match the line")
    return len(text.encode("utf-8"))


if __name__ == "__main__":
    written = run()
    print(f"wrote {written} bytes to {TARGET}")
