#!/usr/bin/env python3
"""The Funniest Lazy One-Liner entry.

Writes one original one-line joke about being lazy to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line is a single string held in this file: it is validated here
(1-200 characters, one line, no line breaks) and then written out
exactly as validated, with a read-back check so a partial write or
encoding slip cannot pass silently.
"""

import os
import sys

LINE = (
    "I finally ran a marathon \u2014 in my dreams. "
    "I woke up exhausted, demanded a medal, and took a nap to recover."
)

MAX_CHARS = 200


def main() -> int:
    chars = len(LINE)
    if not LINE.strip() or chars < 1 or chars > MAX_CHARS:
        print(f"entry line must be 1-{MAX_CHARS} characters, got {chars}",
              file=sys.stderr)
        return 1
    if "\r" in LINE or "\n" in LINE:
        print("entry line must not contain a line break", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(LINE)

    with open(target, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt on disk does not match the validated line",
              file=sys.stderr)
        return 1

    print(f"wrote {chars} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
