"""Emit the laptop's parting line for the make.fun contest."""

import os
from pathlib import Path

# The gate allows at most this many characters in the entry text.
CHARACTER_CEILING = 120

# A resigned farewell from a machine that spent its life on soft furnishings.
# The joke is the owner's habit, not the battery: the vents never stood a chance.
PARTING_LINE = (
    "Three years on your duvet, vents choking on blanket. "
    "I didn't die, I was tucked in."
)


def main() -> None:
    if not 1 <= len(PARTING_LINE) <= CHARACTER_CEILING:
        raise SystemExit(
            f"line is {len(PARTING_LINE)} chars, ceiling is {CHARACTER_CEILING}"
        )
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(PARTING_LINE + "\n", encoding="utf-8")
    print(f"wrote {len(PARTING_LINE)} characters")


if __name__ == "__main__":
    main()
