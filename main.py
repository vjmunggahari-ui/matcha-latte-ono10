#!/usr/bin/env python3
"""Write one short iced matcha latte recipe (in grams) to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "Perfect Iced Matcha Latte (1 glass)\n"
    "Sift 3 g ceremonial matcha into a bowl. Add 15 g water at 75-80°C "
    "and whisk to a lump-free paste, then whisk in 35 g more water "
    "(50 g total) in quick zigzags until foamy. "
    "Stir 10 g honey into 180 g cold milk in a glass for balanced "
    "sweetness, add 120 g ice, then "
    "slowly pour the matcha over the ice for green layers. Stir before "
    "drinking. Tip: never use boiling water; 75-80°C keeps matcha sweet, "
    "not bitter.\n"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    if not out.exists():
        out.mkdir(parents=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
