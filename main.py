#!/usr/bin/env python3
<<<<<<< HEAD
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
=======
"""Write the recommended entry to output/entry.txt.
This mirrors the make.fun pattern: a program writes the entry file.
Run from this folder:  python3 generate.py
"""
import os
ENTRY = open(os.path.join(os.path.dirname(__file__), "entry.txt"), encoding="utf-8").read()
out_dir = os.path.join(os.path.dirname(__file__), "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(f"Wrote output/entry.txt ({len(ENTRY)} chars)")
>>>>>>> origin/main
