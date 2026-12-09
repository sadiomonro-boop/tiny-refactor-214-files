#!/usr/bin/env python3
"""One-line commit-message entry for make.fun.

Writes the winning line to /output/entry.txt. The line is a fixed,
hand-picked string: no input is read, no network is touched, and the
output is byte-identical on every run.
"""

import os

# The winning line, picked by a 7-candidate round-robin judged on the
# published brief (on-subject, funny on one read, mines the small-vs-214
# gap, sounds like a real commit subject, economical). 61 characters.
CHOSEN = "small refactor: 214 files, +9,418 -9,203, nothing to see here"

MAX_LEN = 140
OUT_PATH = "/output/entry.txt"


def entry_line() -> str:
    """Return the single commit-message line, validated against the gate.

    The gate wants UTF-8 text of 1 to 140 characters that is not only
    whitespace, on one line. The check below enforces each part so a
    bad line fails loudly here instead of silently at grading time.
    """
    line = CHOSEN.strip()
    if not line:
        raise ValueError("entry line is empty or only whitespace")
    if len(line) > MAX_LEN:
        raise ValueError(f"entry line is {len(line)} chars, over {MAX_LEN}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line


def main() -> None:
    line = entry_line()
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts characters and the ranking
    # tie-break favours fewer bytes, so the file holds exactly the line.
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
