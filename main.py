"""Write this entry's one-line wallet Yelp review to the output file.

The competition gate accepts a single UTF-8 line of 1 to 199
characters at /output/entry.txt. This program is deterministic:
it always writes the same reviewed line, using only the standard
library and no network, randomness, or clock.
"""

import os
from pathlib import Path


LINE = (
    "★☆☆☆☆ 1 star: I've been sat on through $75 of 2am frog crypto "
    "and 11 months of a $19.99 language app (0 lessons, fluent in "
    "'later'), then he asks ME where it went. Sir, I was there."
)


def output_path() -> Path:
    """Return the entry file path inside the configured output dir."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    # Guard the gate's 1-to-199-character rule before writing, so a
    # future edit to LINE can never silently produce an invalid entry.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert LINE.strip() == LINE and "\n" not in LINE, "must be one line"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
