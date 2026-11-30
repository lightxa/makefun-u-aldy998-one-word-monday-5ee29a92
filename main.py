#!/usr/bin/env python3
"""One Word Monday: a single word that sums up the entrant's Monday.

The word is "reboot": after a weekend powered down, Monday is the
moment the system switches back on. It lands the Monday feeling at
once, it is not the first obvious Monday word, and it carries a
little wit instead of a flat label.
"""

import os
import sys

WORD = "reboot"


def validate(word: str) -> None:
    """Enforce the sealed gate: 1 to 16 chars, one word, not blank."""
    if not 1 <= len(word) <= 16:
        raise ValueError("entry must be 1 to 16 characters")
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> int:
    validate(WORD)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
