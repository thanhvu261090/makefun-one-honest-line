#!/usr/bin/env python3
"""One Honest Line — make.fun bounty entry.

Writes the entry line to /output/entry.txt after validating it against
the bounty gate: 1-200 characters, a single line, not only whitespace,
valid UTF-8. Python 3 standard library only, no network, no self-tests.
"""

import os
import sys

ENTRY = ('"One small tweak," you say \u2014 and then describe a completely '
         'different product, with the confidence of a man who has never '
         'once opened the settings menu.')

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not ENTRY or not ENTRY.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 200:
        print("error: entry is %d characters, must be 1-200" % len(ENTRY),
              file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        print("error: read-back mismatch", file=sys.stderr)
        return 1

    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
