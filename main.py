#!/usr/bin/env python3
"""Write the one-sentence entry to the MakeFun output directory."""

import os
from pathlib import Path

ENTRY = (
    "Tomorrow I'll get up on the first alarm, I promise myself "
    "every morning, thumb already finding the nine-minute snooze in the dark."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
