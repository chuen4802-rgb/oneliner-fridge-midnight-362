#!/usr/bin/env python3
"""Write the one-line entry for The Fridge at Midnight."""

import os
from pathlib import Path

# Final line: exact-moment setup, then a rule-of-three escalation from a
# literal soup skin to a union with demands -- the absurd turn is the payoff,
# with no diet-vow, snack-raid, or sad-light cliche.
ENTRY = (
    "I opened the fridge at midnight and yesterday's soup had developed "
    "a skin, a union, and several reasonable demands."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
