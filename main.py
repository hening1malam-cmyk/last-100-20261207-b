#!/usr/bin/env python3
"""Write the one-line entry for What You'd Do With Your Last $100."""

import os
from pathlib import Path

LINE = (
    "I'd buy a $64 train ticket home this Sunday and Mom's favorite "
    "$36 durian cake, then tell her I lost my job in March — she's been "
    "wiring me rent money she can't spare, and I need her to stop "
    "before I take more."
)


def validate(line: str) -> None:
    """Enforce the competition format: one line, 1-280 characters."""
    if line != line.strip():
        raise ValueError("Entry must not have leading or trailing whitespace")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"Entry must be 1-280 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line")


def main() -> None:
    validate(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
