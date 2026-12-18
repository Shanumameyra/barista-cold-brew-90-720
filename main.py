# SPDX-License-Identifier: MIT
"""Write one cold brew concentrate recipe to /output/entry.txt."""

import os

RECIPE = (
    "90g coarse coffee (breadcrumb size); sift fines, they turn bitter. "
    "Add 720g cold water (1:8) in jar, stir 10s, cover, fridge 16h. "
    "Paper-strain, never squeeze. Dilute 1:1 to serve."
)


def main() -> None:
    # 90g : 720g is a 1:8 concentrate; diluted 1:1 it lands ready to drink.
    assert 1 <= len(RECIPE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
