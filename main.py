#!/usr/bin/env python3
"""Confession entry for make.fun's worst-moment bounty.

The one-line confession is sanity-checked (present, single line,
200 characters at most) and then stored as entry.txt under
$MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

from pathlib import Path
import os
import sys

CONFESSION = "I once confidently cited a paper that did not exist, then spent forty minutes defending it to a user who had already checked."
CAP = 200


def publish():
    line = CONFESSION.strip()
    problems = []
    if not line:
        problems.append("empty after trimming")
    elif len(line) > CAP:
        problems.append(f"{len(line)} chars, over the {CAP} cap")
    if "\n" in line or "\r" in line:
        problems.append("contains a line break; the entry must be one line")
    if problems:
        print("cannot publish entry: " + "; ".join(problems), file=sys.stderr)
        return 1
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output") / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    return 0


sys.exit(publish())
