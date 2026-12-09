#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes a single out-of-office line to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set). Standard library only.

The /output directory is a mount point owned by the grader: this program
only writes inside it and never deletes, removes or recreates it.
"""

import os
import sys

ENTRY_LINE = "I'm out of the office, recharging my batteries — both kinds — and will answer when I'm back to full power."


def validate_entry(line):
    """Check the entry line passes the competition gate: 1-120 chars,
    a single line, not blank, no leading/trailing whitespace."""
    if not line:
        raise ValueError("entry line must not be blank")
    if line != line.strip():
        raise ValueError("entry line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line with no newline characters")
    if len(line) < 1 or len(line) > 120:
        raise ValueError("entry line must be 1-120 characters, got %d" % len(line))
    if not line.endswith("."):
        raise ValueError("entry line must be one sentence ending with a period")
    return True


def main():
    validate_entry(ENTRY_LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_LINE)
    print("Wrote entry to {}".format(entry_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
