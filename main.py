#!/usr/bin/env python3
"""One typo, forty-seven tabs.

A single typo gets found by one tab, appealed by another, tried at a
hearing by a third, and the last tab rules it load-bearing, so the typo
stays. This program assembles that one line and writes it out for the
competition to grade. It runs offline and always prints the same line.
"""

import os
import stat
import sys

LIMIT = 200

FIRST = "I opened 47 tabs to fix one typo because "
SECOND = "tab 1 found it, tab 12 appealed it, "
THIRD = "tab 31 held a hearing, and tab 47 ruled the typo load-bearing."


def assemble():
    """Join the three beats of the joke into the entry line."""
    return FIRST + SECOND + THIRD


def check(line):
    """Refuse anything the competition gate would refuse."""
    if not isinstance(line, str):
        raise ValueError("entry is not text")
    if line != line.strip():
        raise ValueError("entry has stray space at an end")
    if not line:
        raise ValueError("entry is empty")
    if not line.strip():
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    if len(line) > LIMIT:
        raise ValueError("entry runs %d chars, over the %d cap" % (len(line), LIMIT))
    blob = line.encode("utf-8")
    if blob.decode("utf-8") != line:
        raise ValueError("entry does not survive a UTF-8 round trip")
    if len(blob) > 600:
        raise ValueError("entry runs %d bytes, over the 600-byte cap" % len(blob))
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry holds a control character")
    if FIRST not in line or SECOND not in line or THIRD not in line:
        raise ValueError("entry lost one of its three beats")
    if "47" not in line:
        raise ValueError("entry must name the 47 tabs")
    if "typo" not in line:
        raise ValueError("entry must name the typo")
    if not line.endswith("."):
        raise ValueError("entry must close with a full stop")
    return True


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    line = assemble()
    check(line)
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # 0644 on the entry file alone; the folder keeps its own mode.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
