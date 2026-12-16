#!/usr/bin/env python3
"""Write the Midnight Miso Butter Noodles recipe to entry.txt.

Deterministic: the same fixed text is written on every run, with no
trailing newline, to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt
when the variable is unset), with file mode 0644.
"""

import os
import stat
import sys
from pathlib import Path

ENTRY = """Midnight Miso Butter Noodles

Ingredients:
- 1 pack instant noodles
- 1 tablespoon butter
- 1 teaspoon miso paste

Boil the noodles until just tender, reserving a splash of the hot cooking water. Drain, return the noodles to the warm pot, and add the butter, miso, and reserved water. Toss vigorously until the butter melts and the miso forms a glossy sauce that coats every strand. Eat straight from the pot while it is steaming, salty, and rich enough to make 2 a.m. feel like a deliberate choice."""


def validate(text: str) -> None:
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry must be 1-600 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    ingredient_lines = [
        line for line in text.splitlines() if line.startswith("- ")
    ]
    if len(ingredient_lines) != 3:
        raise ValueError(
            f"entry must list exactly 3 ingredients, got {len(ingredient_lines)}"
        )


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    fd = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
