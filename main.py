#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes one line (<=200 characters): an honest, checkable prediction about
Bitcoin and AI agents in 2027, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Pure Python standard library only;
deterministic: the same line every run, byte for byte.

Usage:
    python3 main.py [--check] [--out-dir DIR]

    --check    validate the line (length, single line, non-blank, mentions
               Bitcoin and 2027) and print the counts instead of writing.
    --out-dir  directory for entry.txt (default: $MAKEFUN_OUTPUT_DIR or
               /output).
"""

import argparse
import os
import sys

# The entry: one honest, checkable prediction about Bitcoin and AI agents
# in 2027. <=200 characters, one line, honestly hedged ("likely"), with a
# concrete, checkable claim (direction + threshold + event) and a fresh
# angle on how Bitcoin and AI agents interact.
LINE = "By December 2027, AI agents will likely route more Bitcoin Lightning payments than humans do, and the busiest Lightning node on the network will be run by an agent, not a company."

MAX_CHARS = 200


def validate(line):
    """Return a list of problems with `line` (empty means valid)."""
    problems = []
    if not isinstance(line, str):
        return ["line is not a string"]
    if len(line) < 1:
        problems.append("line is empty")
    if len(line) > MAX_CHARS:
        problems.append("line is %d characters, over the %d limit"
                        % (len(line), MAX_CHARS))
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line spans more than one line")
    if not line.strip():
        problems.append("line is only whitespace")
    if "Bitcoin" not in line:
        problems.append('line does not mention "Bitcoin"')
    if "2027" not in line:
        problems.append('line does not mention "2027"')
    if "AI" not in line and "agent" not in line.lower():
        problems.append('line does not mention AI agents')
    return problems


def resolve_out_dir(explicit):
    """Resolve the output directory, refusing a path that is a file."""
    out_dir = explicit or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isfile(out_dir):
        raise ValueError("output directory %r is a file" % out_dir)
    return out_dir


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="validate the line instead of writing it")
    parser.add_argument("--out-dir", default=None,
                        help="directory for entry.txt")
    args = parser.parse_args(argv)

    problems = validate(LINE)
    if args.check:
        if problems:
            for problem in problems:
                print("CHECK FAIL: %s" % problem, file=sys.stderr)
            return 1
        print("CHECK OK: %d characters, %d bytes"
              % (len(LINE), len(LINE.encode("utf-8"))))
        return 0
    if problems:
        for problem in problems:
            print("ERROR: %s" % problem, file=sys.stderr)
        return 1

    out_dir = resolve_out_dir(args.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the line, so the gate
    # counts exactly len(LINE) characters.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
