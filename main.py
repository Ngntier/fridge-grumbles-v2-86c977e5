"""Emit one refrigerator complaint, exactly as grumbled at 2 AM."""

import os
from pathlib import Path

# The fridge has kept a ledger of small indignities for years;
# this is the entry it finally says out loud in the dark kitchen.
GRUMBLE = (
    "Oh, sure, I keep your batteries, nail polish and eye cream cold "
    "for years, but one lukewarm beer at 2 AM and I'm the broken one."
)


def destination() -> Path:
    """Resolve where the entry file belongs for this run."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def checked(text: str) -> str:
    """Refuse to emit anything that breaks the one-line brief."""
    if "\n" in text or len(text) > 139:
        raise ValueError("grumble must be a single line of at most 139 characters")
    return text


def main() -> None:
    destination().write_text(checked(GRUMBLE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
