#!/usr/bin/env python3
"""Write the one-line excuse for 'It Works on My Machine' to entry.txt.

The program writes exactly one line (110 chars) to /output/entry.txt,
or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set, then validates
the result against the competition gate: UTF-8, 1-200 characters,
a single line, not only whitespace.
"""

import os
import sys

LINE = (
    "because the demo worked at 2 p.m. in front of twelve people, "
    "and at 2:03 I deleted the line that was the login"
)


def main() -> int:
    # Fail before writing anything if the line itself breaks the gate.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or "\r" in LINE or not LINE.strip():
        print("gate fail: line does not fit 1-200 chars, single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")

    if not 1 <= len(text) <= 200:
        print(f"gate fail: {len(text)} chars (need 1-200)", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("gate fail: blank or padded text", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("gate fail: more than one line", file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
