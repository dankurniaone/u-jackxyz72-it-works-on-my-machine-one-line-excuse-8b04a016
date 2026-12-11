#!/usr/bin/env python3
"""Write the one-line excuse entry for the make.fun competition."""

import os
from pathlib import Path

LINE = (
    "It works on my machine. My .env has had FEATURE_FLAG=please since March; "
    "prod, never asked nicely, declined at 09:03 in front of the client."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry must be 1-200 non-whitespace characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
