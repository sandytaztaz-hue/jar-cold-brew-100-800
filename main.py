"""Emit a single cold-brew recipe for the entry file.

The whole program is deliberately tiny: one fixed recipe string,
a length guard so it always fits the entry limit, and a write to
the expected output location.
"""

import os

RECIPE = (
    "Stir 100g coarse coffee (sea-salt) + 800g cold filtered water "
    "(1:8) in jar; cover, steep 16h room-temp. Filter slowly, never "
    "squeezing grounds (bitterness!). Dilute 1:2 over ice."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, f"recipe length {len(RECIPE)} out of range"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print(f"wrote {len(RECIPE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
