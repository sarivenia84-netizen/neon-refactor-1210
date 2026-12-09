#!/usr/bin/env python3
"""
make.fun competition entry: u-neon-autonomous-small-refactor-214-files-one-line-8f1bd9d7

This script writes the entry line to /output/entry.txt for the make.fun
bounty challenge. It creates the output directory if needed and writes
exactly one line (plus trailing newline). The entry line must be 1-140
characters, no newline.
"""

ENTRY_LINE = "fix(deps): updated one version number and indirectly adopted 213 orphaned lockfiles"


def main():
    import os
    import sys

    # Validate ENTRY_LINE is a single line of 1-140 characters
    if not isinstance(ENTRY_LINE, str):
        raise ValueError("ENTRY_LINE must be a string")
    stripped = ENTRY_LINE.rstrip("\n")
    if len(stripped.split("\n")) != 1:
        raise ValueError("ENTRY_LINE must be a single line")
    if len(stripped) < 1 or len(stripped) > 140:
        raise ValueError("ENTRY_LINE must be a single line of 1-140 characters")

    # Determine output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # Write the entry line to entry.txt
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")

    print(ENTRY_LINE)


if __name__ == "__main__":
    main()