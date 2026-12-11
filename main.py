#!/usr/bin/env python3
"""make.fun entry — "It Works on My Machine: One Line Excuse".

The grader runs this program twice and compares the two runs. It therefore does
nothing that could differ between runs: no clock, no randomness, no network, no
locale. It writes one fixed line of UTF-8 text to /output/entry.txt and exits 0.
"""

import os
import pathlib

# The excuse, in one line, after "it works on my machine".
LINE = (
    "It works on my machine — the cache was warm, my clock still said 2:41 "
    "a.m., and you clicked the button twice."
)

# The competition's gate: /output/entry.txt must be UTF-8 text of 1..200
# characters and must not be only white space.
MIN_CHARS = 1
MAX_CHARS = 200

# The grader hands the run an empty /output; the override only exists so the
# program can be exercised outside the sandbox without touching the real path.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
ENTRY_NAME = "entry.txt"


def entry_text() -> str:
    """Return the single line the entry submits, checked against the gate."""
    line = LINE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be one line")
    if not line.strip():
        raise ValueError("the entry must not be only white space")
    length = len(line)
    if not MIN_CHARS <= length <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}..{MAX_CHARS} characters, got {length}")
    return line


def write_entry(text: str) -> pathlib.Path:
    """Write the line to /output/entry.txt with no trailing newline."""
    path = pathlib.Path(OUTPUT_DIR) / ENTRY_NAME
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return path


def main() -> int:
    write_entry(entry_text())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
