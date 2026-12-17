#!/usr/bin/env python3
"""Iced matcha latte recipe, kept under 900 characters.

Writes the recipe to /output/entry.txt, or to the file named
by --output when one is supplied.
"""

import argparse
import os
import sys
from pathlib import Path

# Grams do the measuring here; spoons vary too much for matcha.
RECIPE = """\
Iced Matcha Latte, Weighed (one 350 ml glass)
Matcha, ceremonial grade: 4 g
Water at 75 C: 60 g
Cold whole milk: 180 g
Honey: 12 g
Fine sea salt: 0.2 g
Ice cubes: 120 g

Sift the matcha into a wide bowl. Pour on the warm water --
boiling water scorches it bitter -- and whisk briskly in a W
pattern for 20 to 30 seconds, until glossy fine foam covers
the surface. Whisk in honey and salt while warm; both
dissolve cleanly, and salt lifts sweetness without tasting
salty.

Fill the glass with ice, add cold milk, then trickle matcha
over the back of a spoon just above the milk. That slow pour
keeps the green layer floating. Stir before drinking.

Ratio trick: whisk 1 part matcha to 15 parts water, then
combine concentrate and milk at 1 to 3, so the last sip
still tastes like matcha, not sweet green milk.\
"""
MAX_LENGTH = 900
DEFAULT_TARGET = "/output/entry.txt"


def problems(recipe: str) -> list[str]:
    """Collect every formatting complaint instead of stopping early."""
    found: list[str] = []
    if not recipe:
        found.append("recipe is empty")
    if recipe != recipe.strip():
        found.append("recipe starts or ends with whitespace")
    if "\r" in recipe or "\t" in recipe:
        found.append("recipe contains a carriage return or tab")
    for number, row in enumerate(recipe.split("\n"), start=1):
        if row != row.rstrip():
            found.append(f"line {number} ends with stray spaces")
    if "\n\n\n" in recipe:
        found.append("recipe has more than one blank line in a row")
    if " g" not in recipe:
        found.append("recipe should give its amounts in grams")
    if len(recipe) > MAX_LENGTH:
        found.append(
            f"recipe is {len(recipe)} characters; the cap is {MAX_LENGTH}"
        )
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the iced matcha latte recipe to a file."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_TARGET,
        help="output path (default: %(default)s)",
    )
    args = parser.parse_args(argv)

    complaints = problems(RECIPE)
    if complaints:
        for complaint in complaints:
            print(f"invalid recipe: {complaint}", file=sys.stderr)
        return 1

    destination = Path(args.output)
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(RECIPE + "\n", encoding="utf-8")
        os.chmod(destination, 0o644)
    except OSError as err:
        print(f"cannot write {destination}: {err}", file=sys.stderr)
        return 1

    print(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
