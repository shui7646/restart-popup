#!/usr/bin/env python3
"""Write the honest one-line restart popup message to output/entry.txt.

Reads entry.txt, strips surrounding whitespace, validates that the
remaining text is a single non-blank line of 1-199 characters, and
writes it to output/entry.txt, printing the character count.
"""
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 199


def main():
    entry_path = BASE / "entry.txt"
    output_path = BASE / "output" / "entry.txt"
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
    print(f"Wrote {len(text)} characters to output/entry.txt")


if __name__ == "__main__":
    main()
