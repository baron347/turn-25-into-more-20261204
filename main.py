#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line (make.fun, program/v1).

Writes one line -- a plan for turning $25 into more money within 7 days --
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, no network, no clock, no randomness: fully deterministic.
The entry text is a fixed constant; the program self-checks the competition
gate before writing: UTF-8, 1-240 characters, one line, not only whitespace.
"""

import os
import sys

ENTRY = (
    "Spend $25 on five $5 thrift-store winter coats, list each at $20 on "
    "Facebook Marketplace today; sell all five in 7 days for $100, and cut "
    "unsold ones to $12 on day 4."
)

MAX_CHARS = 240


def validate_entry(text):
    """Check the entry against the competition gate.

    Returns a list of violations; an empty list means the gate passes.
    """
    problems = []
    if not text:
        problems.append("empty")
    if text != text.strip():
        problems.append("leading/trailing whitespace")
    if not text.strip():
        problems.append("only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("more than one line")
    if len(text) > MAX_CHARS:
        problems.append("over 240 characters: %d" % len(text))
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not UTF-8")
    return problems


def main():
    problems = validate_entry(ENTRY)
    if problems:
        sys.stderr.write("gate failed: %s\n" % "; ".join(problems))
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Fresh file, no trailing newline: the content is exactly one line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
