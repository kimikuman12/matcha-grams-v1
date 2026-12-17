#!/usr/bin/env python3
"""MATCHA GRAMS — Paste-First Whisk, Then Slow Layer Over Ice: 4g Matcha, 60g Water, 180g Milk, 10g Agave, 2 Steps

Zero-dependency, deterministic entry for the make.fun program/v1 harness.
Writes one short iced matcha latte recipe (in grams) to /output/entry.txt.
The gate requires UTF-8 text of 1 to 500 characters.
"""

import os
import sys

# Recipe constants (grams). Water:matcha is 60:4 = 15:1, strong enough
# that 180g of milk and melting ice do not wash the matcha out.
MATCHA_G = 4
WATER_G = 60
PASTE_WATER_G = 20
MILK_G = 180
AGAVE_G = 10
ICE_G = 120
WATER_TEMP_C = 75
WHISK_SECONDS = 20


def build_recipe() -> str:
    lines = [
        "Iced Matcha Latte (1 glass)",
        f"{MATCHA_G}g ceremonial matcha",
        f"{WATER_G}g water at {WATER_TEMP_C}°C (1:{WATER_G // MATCHA_G} matcha:water)",
        f"{MILK_G}g cold whole milk",
        f"{AGAVE_G}g agave syrup",
        f"{ICE_G}g ice",
        (
            f"1. Sift matcha into a bowl. Whisk with {PASTE_WATER_G}g water "
            f"to a smooth paste, add the rest, whisk in quick zigzags "
            f"{WHISK_SECONDS} seconds until frothy, no clumps."
        ),
        (
            "2. Stir agave into milk. Fill glass with ice, pour in milk, "
            "then matcha slowly over ice for clean layers. Stir before drinking."
        ),
        (
            f"Tip: {WATER_TEMP_C}°C water, never boiling, keeps matcha "
            "sweet and vivid, not bitter."
        ),
    ]
    return "\n".join(lines)


def main() -> int:
    recipe = build_recipe()
    if not 1 <= len(recipe) <= 500:
        raise ValueError(f"recipe is {len(recipe)} chars; gate allows 1-500")

    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(recipe)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
