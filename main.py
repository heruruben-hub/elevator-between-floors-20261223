#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one-line elevator excuse entry to entry.txt.

The competition asks for exactly one line of English, 160 characters or
fewer, in the elevator's own first-person voice: its excuse for stopping
between floors. This script holds that line, validates its length, and
writes it as UTF-8 with no trailing newline or explanation.
"""

import os
import sys
from pathlib import Path

ENTRY_LINE = (
    "I stopped between three and four because the man on nine jabs my "
    "Close Door button with his umbrella tip every morning, so I closed "
    "the building on him."
)

MAX_CHARACTERS = 160


def output_directory() -> Path:
    """Return the output directory named by the environment, or /output."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def main() -> int:
    length = len(ENTRY_LINE)
    if not 1 <= length <= MAX_CHARACTERS:
        print(
            f"Entry line is {length} characters; "
            f"it must be between 1 and {MAX_CHARACTERS}.",
            file=sys.stderr,
        )
        return 1
    if "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        print("Entry line must be a single line.", file=sys.stderr)
        return 1

    if len(sys.argv) > 1:
        # Optional local-testing override: write directly to argv[1].
        target = Path(sys.argv[1])
        target.parent.mkdir(parents=True, exist_ok=True)
    else:
        directory = output_directory()
        directory.mkdir(parents=True, exist_ok=True)
        target = directory / "entry.txt"
    target.write_text(ENTRY_LINE, encoding="utf-8")
    print(f"Wrote {length} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
