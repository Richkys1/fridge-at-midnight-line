#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Everyone knows the real ritual isn't eating. It's opening the door,
staring at the same three things that were there ten minutes ago,
closing it, and then -- for reasons nobody can defend in daylight --
opening it again, as if the shelves might have reconsidered. That
hopeful, slightly embarrassing re-check is the joke I wanted, so the
line compares it to the other late-night re-check we all pretend we
don't do.

Standard library only; the grader installs nothing extra.
"""

import os
import sys

LINE = (
    "Opening the fridge at midnight is like texting my ex: I know "
    "there's nothing good in there, but I still check in case "
    "something changed since 11:47."
)


def check_line(line):
    """Hold the line to the gate: one sentence, 1 to 280 characters."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, gate is 1-280")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-empty line")
    return line


def main():
    check_line(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {dest}: {len(LINE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
