"""Write the funniest deadline excuse to /output/entry.txt.

The line is a fixed, deterministic string: no randomness, no network,
no wall clock. The output directory comes from MAKEFUN_OUTPUT_DIR
when set, otherwise /output.
"""

import os

LINE = (
    "I was about to hit send when my laptop updated, restarted, "
    "and asked for a password I set in 2019 and instantly forgot."
)


def main() -> None:
    # The gate requires 1-120 characters of UTF-8 text, not only whitespace.
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise ValueError(f"line is {len(LINE)} chars, must be 1-120")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
