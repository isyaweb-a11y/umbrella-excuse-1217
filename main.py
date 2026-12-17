#!/usr/bin/env python3
"""The umbrella's excuse, in its own voice, at most 280 characters.

Not the usual taxi story. This umbrella did not get lost; it quit,
mid-downpour, after years of being summoned only for emergencies,
folded inside out by the wind, and used as a general-purpose poking
stick between storms. The elevator button is the last straw it names.
"""

import os

ENTRY = (
    "I didn't vanish in the rain, I quit: you only call when it's "
    "pouring, you let the wind fold me inside out twice, and yesterday "
    "you used me to press the elevator button like a stick with a handle."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
