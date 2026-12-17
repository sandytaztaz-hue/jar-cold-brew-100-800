"""Write one short cold brew concentrate recipe to /output/entry.txt."""

import os

RECIPE = (
    "Stir 100g coarse coffee (sea-salt) + 800g cold filtered water (1:8) "
    "in jar; cover, steep 16h room-temp. Filter slowly, never squeezing "
    "grounds (bitterness!). Dilute 1:2 over ice."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
