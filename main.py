#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick (make.fun bounty).

Writes a single funny one-line excuse (at most 160 characters)
to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
Deterministic: the same line on every run.
"""
import os
import sys

LINE = (
    "My goldfish staged an intervention, my houseplant filed for custody, "
    "and my alarm clock is testifying against me — I need today to negotiate peace."
)


def main() -> int:
    if len(LINE) > 160:
        print(f"error: line is {len(LINE)} characters, limit is 160", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        print("error: read-back does not match written line", file=sys.stderr)
        return 1

    # Report the entry and its length so the limit is easy to verify.
    print(LINE)
    print(f"characters: {len(LINE)} / 160")
    print(f"wrote: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
