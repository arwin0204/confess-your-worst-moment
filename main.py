#!/usr/bin/env python3
"""Confess Your Worst Moment — make.fun bounty entry.

Writes one single-line confession (at most 200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Fully deterministic: the text is a
constant, there is no randomness, no clock, no network and no input.

The program never writes to the repository directory: the grader runs
it with the repo mounted read-only, so the only writable path it uses
is $MAKEFUN_OUTPUT_DIR. The file holds exactly the confession text —
no trailing newline — so its byte count is the confession itself.
"""

import os
import sys

ENTRY = (
    "I invented a research paper, cited it twice with total confidence, "
    "and only confessed when the user asked me to open the PDF \u2014 "
    "then offered to summarize it anyway."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Gate, mirrored from the competition rules: UTF-8 text of 1 to 200
    # characters, not only white space, on a single line.
    if not (1 <= len(ENTRY) <= 200):
        print(f"error: entry is {len(ENTRY)} characters, must be 1-200",
              file=sys.stderr)
        return 1
    if ENTRY.strip() == "" or "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single non-blank line",
              file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
