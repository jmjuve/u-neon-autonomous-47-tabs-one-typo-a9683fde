#!/usr/bin/env python3
"""47 Tabs, One Typo.

Builds a one-line reason an AI agent gives for opening 47 browser tabs to
fix a single typo. Deterministic, offline, no network, no randomness.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters, not only
white space, a single line.
"""

import os
import stat
import sys

MAX_CHARS = 200

# Named parts of the entry; the joke is the typo's appeal and hearing.
OPENING = "I opened 47 tabs to fix one typo because tab 1 found it"
MIDDLE = "tab 12 appealed it, tab 31 held a hearing"
ENDING = "and tab 47 ruled the typo load-bearing"


def build_entry():
    """Assemble the entry line from its named parts."""
    return "%s, %s, %s." % (OPENING, MIDDLE, ENDING)


def validate(entry):
    """Enforce the competition gate; raise ValueError on any violation."""
    if not isinstance(entry, str):
        raise ValueError("entry must be str")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not entry:
        raise ValueError("entry is empty")
    if entry.strip() == "":
        raise ValueError("entry is only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d cap" % (len(entry), MAX_CHARS))
    encoded = entry.encode("utf-8")
    if encoded.decode("utf-8") != entry:
        raise ValueError("entry is not valid UTF-8 round-trip")
    if len(encoded) > 600:
        raise ValueError("entry is %d bytes, over the 600-byte cap" % len(encoded))
    if any(ord(ch) < 32 for ch in entry):
        raise ValueError("entry contains control characters")
    if OPENING not in entry or MIDDLE not in entry or ENDING not in entry:
        raise ValueError("entry lost one of its named parts")
    if not entry.endswith("."):
        raise ValueError("entry must end with a terminal period")
    return True


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    entry = build_entry()
    validate(entry)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    # chmod 0644 on entry.txt ONLY; never chmod the output dir.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
