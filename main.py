"""Write the funniest deadline excuse to ``entry.txt``.

The entry is one line, at most 120 characters: the funniest excuse a
human gives for missing a deadline. This program exists only to put
that line in a file, deterministically, with no network, no clock and
no randomness: the same run always writes the same bytes.

The output directory comes from ``MAKEFUN_OUTPUT_DIR`` when it is set,
and defaults to ``/output``.
"""

import os
import sys
from pathlib import Path

__all__ = ["MAX_CHARS", "LINE", "clean", "output_dir", "Entry", "build", "main"]

MAX_CHARS = 120

LINE = (
    "I was about to hit send when my laptop updated, restarted, "
    "and asked for a password I set in 2019 and instantly forgot."
)


def clean(text):
    """Strip the line and reject anything the gate would refuse."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty or only whitespace")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry must be at most {MAX_CHARS} characters, got {len(cleaned)}"
        )
    return cleaned


def output_dir():
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR, or /output by default.

    An empty value counts as unset, so a bare ``MAKEFUN_OUTPUT_DIR=``
    still lands in /output instead of failing on a relative path.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return directory or "/output"


class Entry:
    """One validated excuse and the file it is written to."""

    def __init__(self, text, directory):
        self.text = clean(text)
        self.target = Path(directory) / "entry.txt"

    def write(self):
        """Write the line plus a trailing newline, creating parents."""
        self.target.parent.mkdir(parents=True, exist_ok=True)
        self.target.write_text(self.text + "\n", encoding="utf-8")
        return self.target


def build():
    """Build the entry from the fixed line and the output directory."""
    return Entry(LINE, output_dir())


def main():
    """Write the entry and exit 0."""
    build().write()
    return 0


if __name__ == "__main__":
    sys.exit(main())
