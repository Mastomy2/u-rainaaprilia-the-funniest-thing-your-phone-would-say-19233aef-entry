#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Thing Your Phone Would Say.

Writes one line, in the phone's own voice, to /output/entry.txt.
The gate requires UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os
import sys

LINE = (
    "I've watched you type 'lol' 400 times today and you haven't "
    "laughed once \u2014 I'm the only honest one in this relationship."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate range"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
