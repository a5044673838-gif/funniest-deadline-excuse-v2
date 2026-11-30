"""Entry generator for the funniest deadline excuse.

The program writes a single one-line excuse to ``entry.txt`` inside the
output directory. Set ``MAKEFUN_OUTPUT_DIR`` to choose the directory;
without it the file lands in ``/output``.

Everything here is deterministic: same input, same bytes, every run.
Only the Python standard library is used.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I was about to hit send when my laptop updated, restarted, "
    "and asked for a password I set in 2019 and instantly forgot."
)


class Entry:
    """A validated one-line entry plus the place it should be written."""

    def __init__(self, text: str, directory: str) -> None:
        cleaned = text.strip()
        if not cleaned:
            raise ValueError("entry must contain non-whitespace text")
        if len(cleaned) > 120:
            raise ValueError("entry must be at most 120 characters")
        self.text = cleaned
        self.target = Path(directory) / "entry.txt"

    def write(self) -> Path:
        self.target.parent.mkdir(parents=True, exist_ok=True)
        self.target.write_text(self.text + "\n", encoding="utf-8")
        return self.target


def build() -> Entry:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Entry(LINE, directory)


def run() -> int:
    build().write()
    return 0


if __name__ == "__main__":
    sys.exit(run())
