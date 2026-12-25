#!/usr/bin/env python3
"""Entry for make.fun: "The Resolution I Already Broke: One Funny Line".

Writes one funny line (at most 160 characters) naming a New Year's
resolution the writer already broke, and how, to /output/entry.txt.
When /output does not exist (local runs), falls back to ./entry.txt.
Pass --check to validate the line without writing anything.
"""

import os
import sys

MAX_CHARS = 160

# The joke is built on one specific, self-inflicted failure: the
# resolution itself worked (12 minutes early), and vanity undid it
# in the car park. Two exact numbers carry the turn, and the line
# lands on the one word the resolution was meant to prevent.
LINE = (
    "I resolved to be on time, so Jan. 1 I got to brunch 12 minutes "
    "early, sat in my car so I wouldn't look eager, checked my phone "
    "once, and walked in 9 late."
)


def validate(line: str) -> list[str]:
    """Return a list of problems with the line; empty means valid."""
    problems = []
    if not line.strip():
        problems.append("line is empty")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(f"line is {len(line)} characters, over {MAX_CHARS}")
    lowered = line.lower()
    for required in ("resolved", "jan. 1", "early", "late"):
        if required not in lowered:
            problems.append(f"line must mention {required!r}")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    return problems


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./entry.txt locally."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main(argv: list[str]) -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    if "--check" in argv:
        print(f"ok: {len(LINE)} characters, single line")
        print(LINE)
        return 0
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
