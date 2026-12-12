#!/usr/bin/env python3
"""Write the honest one-line restart popup message to output/entry.txt.

Reads entry.txt, strips surrounding whitespace, validates that the
remaining text is a single non-blank line of 1-199 characters, and
writes it to output/entry.txt, printing the character count.
"""
from pathlib import Path
import os

BASE = Path(__file__).resolve().parent
MAX_CHARS = 199


def main():
    entry_path = BASE / "entry.txt"
    # The grader runs the repo read-only at /bot and gives a writable
    # output dir in MAKEFUN_OUTPUT_DIR; write there when present.
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", BASE / "output")) / "entry.txt"
    try:
        raw = entry_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise SystemExit("entry.txt not found next to main.py")
    text = raw.strip()
    if not text:
        raise SystemExit("entry.txt is blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry.txt must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry.txt is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")
    os.chmod(output_path, 0o644)
    print(f"Wrote {len(text)} characters to output/entry.txt")


if __name__ == "__main__":
    main()
