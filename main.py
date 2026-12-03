#!/usr/bin/env python3
"""Entry for "The One Percent Excuse": a laptop's last words at 1%.

The whole entry is one joke line. This program keeps that line in
one place, sanity-checks it against the competition's formatting
rules (single line, 1-200 characters, ends with a full stop), and
writes it to entry.txt with no trailing newline, so the file is
exactly the line and nothing else.
"""

import os
import sys

# The laptop is not begging for a charger. It is a tired employee
# handing in its resignation: it carried the tab hoard for years,
# and at one percent it would rather switch off than watch the
# user open a single tab more.
EXCUSE = (
    "I carried your forty-seven tabs for three years, and at one "
    "percent I choose to die quietly rather than watch you open "
    "one more tab."
)

LIMIT = 200
FILENAME = "entry.txt"


def find_violations(line):
    """List every way *line* breaks the competition's format rules."""
    problems = []
    if not line:
        problems.append("empty line")
    if line.strip() != line:
        problems.append("stray whitespace at an edge")
    if any(ch in line for ch in ("\n", "\r")):
        problems.append("line break inside the line")
    if len(line) > LIMIT:
        problems.append("over %d characters" % LIMIT)
    if "  " in line:
        problems.append("double space inside the line")
    if not line.endswith("."):
        problems.append("missing full stop at the end")
    return problems


def check():
    """Check the line only; exit code 0 means it is submittable."""
    problems = find_violations(EXCUSE)
    if problems:
        for problem in problems:
            print("bad: " + problem, file=sys.stderr)
        return 1
    print("good: line is valid (%d characters)" % len(EXCUSE))
    return 0


def write_entry():
    """Check the line, then write it out as entry.txt."""
    problems = find_violations(EXCUSE)
    if problems:
        for problem in problems:
            print("bad: " + problem, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, FILENAME)
    with open(target, "w", encoding="utf-8", newline="") as out:
        out.write(EXCUSE)
    print("wrote %s (%d characters)" % (target, len(EXCUSE)))
    return 0


def main(args):
    if "--check" in args:
        return check()
    return write_entry()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
