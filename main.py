#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

The tree has stood in the corner for weeks holding ornaments, lights
and a star while everyone else slept. Now it is Christmas morning and
the tree gets one sentence: a specific grievance, told tired, with the
twist saved for the last words.

Running this program writes that sentence to /output/entry.txt.
"""

import os
import sys

# The complaint. The grievance is concrete and earned -- twenty-four
# nights of holding a fragile heirloom perfectly still -- and the
# repayment is the insult: a novelty singing pickle, hung right where
# the tree has to spend Christmas morning looking at it. Kept short on
# purpose; a tired tree does not ramble, it itemises.
LINE = (
    "24 nights holding Grandma's glass angel, zero drops; "
    "this morning you thanked me with a singing pickle by my face."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the competition's shape: one line, 1..200 characters."""
    if not line or not line.strip():
        raise ValueError("the line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the line is {len(line)} characters, over {MAX_CHARS}")
    if line != line.strip():
        raise ValueError("the line has leading or trailing whitespace")
    if not line.endswith("."):
        raise ValueError("the tree gets one sentence; end it with a period")


def self_test() -> None:
    """Check the validator rejects the shapes the judge would reject."""
    validate(LINE)
    for bad in ("", "two\nlines", "x" * (MAX_CHARS + 1), " padded."):
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validator accepted a bad line: {bad!r}")


def main() -> int:
    self_test()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    words = len(LINE.split())
    print(f"wrote {len(LINE)} characters ({words} words) to {OUTPUT_PATH}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
