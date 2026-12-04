#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line (make.fun, program/v1).

This program writes a single line -- a concrete plan for turning $25
into more money within 7 days -- to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).

Only the standard library is used. There is no network access, no clock
reading, and no randomness, so every run produces the same bytes. The
entry text is a fixed constant in this file; before anything is written,
the program runs its own gate check: the text must be UTF-8, between
1 and 240 characters, a single line, and more than just whitespace.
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
    """Run the competition gate checks over the entry text.

    Returns a list of found issues; an empty list means every check
    passed and the entry may be written.
    """
    issues = []
    if not text:
        issues.append("text is empty")
    if text != text.strip():
        issues.append("whitespace at the start or end")
    if not text.strip():
        issues.append("text is whitespace only")
    if "\n" in text or "\r" in text:
        issues.append("text spans more than one line")
    if len(text) > MAX_CHARS:
        issues.append("too long: %d characters (limit 240)" % len(text))
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        issues.append("text is not valid UTF-8")
    return issues


def main():
    issues = validate_entry(ENTRY)
    if issues:
        sys.stderr.write("entry rejected by gate: %s\n" % "; ".join(issues))
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write a fresh file, exactly one line with no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
