#!/usr/bin/env python3
"""Write the AI video formula entry to /output/entry.txt.

Reads entry.txt beside this script, validates the make.fun gate
(UTF-8 text, 1-1000 characters, not only whitespace), and writes it
plus a trailing newline to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Python 3 stdlib only.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 1000


def main() -> int:
    source = Path(__file__).parent / "entry.txt"
    if not source.is_file():
        print(f"error: source entry not found: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry.txt is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    text = text.rstrip("\n")
    if not text or not text.strip():
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text + "\n", encoding="utf-8")
    if out_path.read_text(encoding="utf-8") != text + "\n":
        print("error: written output did not verify", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
