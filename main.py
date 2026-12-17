#!/usr/bin/env python3
"""Write one funny excuse for being late to work.

The grader expects a single UTF-8 line in entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR, falling back to
/output when that variable is not set. Nothing is written into
the repository itself, which may be mounted read-only.
"""

import os
from pathlib import Path

# The em dash is why the file is written explicitly as UTF-8 below.
EXCUSE = (
    "Sorry I'm late — my alarm clock and I are in couples "
    "therapy, and today it chose silence."
)


def output_path() -> Path:
    """Resolve where entry.txt belongs without touching the repo."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def check_excuse(text: str) -> str:
    """Guard the one-line gate: 1-140 chars, never only whitespace."""
    if not 1 <= len(text) <= 140 or not text.strip():
        raise ValueError("excuse must be one non-blank line of 1-140 chars")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must not contain a line break")
    return text


def main() -> None:
    """Validate the line, then write it plus one trailing newline."""
    line = check_excuse(EXCUSE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # newline="" keeps the single "\n" byte-identical on every run.
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
