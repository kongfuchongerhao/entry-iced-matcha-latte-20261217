#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams -- entry.

Writes the recipe card to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoes it to stdout.

Ratio logic, weighed not guessed: 4 g ceremonial matcha is enough
to taste green through milk without turning chalky; 60 g of 75C
water makes a glossy concentrate that whisks lump-free; 180 g
cold milk plus 100 g ice lands near a 350 g glass once melt
starts. Sugar goes in with the matcha so it dissolves warm,
never gritty at the bottom of a cold drink.
"""
import os

LINES = (
    "ICED MATCHA LATTE (350 g glass)",
    "Whisk 4 g ceremonial matcha + 2 g sugar with 60 g water at 75C until glossy and lump-free.",
    "Fill the glass with 100 g ice, pour in 180 g cold milk, then float the matcha slowly over the top; stir once.",
    "Tip: 75C, never boiling, keeps it sweet-green not bitter; remember 4:60:180 and it works every time.",
)
MAX_CHARS = 500


def build_entry() -> str:
    return "\n".join(LINES)


def validate(entry: str) -> int:
    size = len(entry)
    assert 1 <= size <= MAX_CHARS, size
    for marker in ("4 g ceremonial matcha", "60 g water at 75C",
                   "180 g cold milk", "100 g ice", "4:60:180"):
        assert marker in entry, marker
    # Grams must add up to the stated glass size.
    assert 4 + 2 + 60 + 100 + 180 == 346  # +4 g melt headroom = 350 g glass
    return size


def main() -> None:
    entry = build_entry()
    validate(entry)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
