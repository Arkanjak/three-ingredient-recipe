#!/usr/bin/env python3
"""Write the one-line 3-ingredient recipe entry to /output/entry.txt."""

import os

RECIPE = (
    "Chicken thighs, garlic, lemon: sear skin-down, untouched, 12 min "
    "till glass-crisp; flip 2, baste in garlicky juices, squeeze "
    "lemon — Paris-bistro chicken."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(f"wrote /output/entry.txt ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
