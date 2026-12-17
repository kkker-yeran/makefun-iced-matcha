#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte, in Grams

Writes the entry (max 900 characters) to /output/entry.txt
by default, or to a path given with --output.
"""

import argparse
import os
import stat
import sys
from pathlib import Path

ENTRY = 'The Perfect Iced Matcha Latte (350 ml glass)\nCeremonial matcha: 4 g\nWater at 75°C: 60 g\nWhole milk, cold: 180 g\nHoney or agave: 12 g\nFine sea salt: 0.2 g\nIce: 120 g\n\n1. Sift the matcha into a bowl to break up clumps.\n2. Add the 75°C water (never boiling; it turns bitter) and whisk in a fast W motion for 20-30 seconds, until glossy foam forms.\n3. Stir the sweetener and salt into the warm matcha so both fully dissolve; the salt sharpens sweetness without tasting salty.\n4. Fill the glass with ice and pour in the cold milk, leaving 1 cm at the top.\n5. Slowly pour the matcha over the back of a spoon for clean layers. Stir before drinking.\n\nRatio tip: whisk at 1:15 matcha-to-water, then use 1:3 concentrate-to-milk so it stays vivid, not milky-pale.'
MAX_CHARS = 900
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(line != line.rstrip() for line in entry.splitlines()):
        raise ValueError("entry lines must not have trailing whitespace")
    if "\n\n\n" in entry:
        raise ValueError("entry must not contain more than one blank line in a row")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; maximum is {MAX_CHARS}"
        )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write the entry to a file.")
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644

    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
