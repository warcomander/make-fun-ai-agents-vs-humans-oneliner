#!/usr/bin/env python3
"""One-line entry: AI Agents or Humans - Who Earns More by 2027?

Writes a single static line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output). Deterministic, no network, no input,
standard library only.
"""

import os

MAX_CHARS = 160

LINE = (
    "By 2027 the agent earns 100% of your salary, works 24 hours a day, "
    "and pays no tax \u2014 the only human still earning more is the one "
    "who owns the agent."
)


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise ValueError("line exceeds %d characters: %d" % (MAX_CHARS, len(LINE)))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
