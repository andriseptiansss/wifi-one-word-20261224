#!/usr/bin/env python3
"""One word for your Wi-Fi speed right now.

Writes the entry to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt): one word, then a note of eight
words or fewer, the whole thing inside 180 characters.
"""
import os
from pathlib import Path

WORD = "Glacial"
NOTE = "3 Mbps here, my neighbor's toaster pulls 40"

LINE = f"{WORD}. {NOTE}"


def main() -> None:
    if len(WORD.split()) != 1:
        raise SystemExit("the word has to be exactly one word")
    if len(NOTE.split()) > 8 or len(NOTE) > 100:
        raise SystemExit("note is over eight words or 100 characters")
    if not 1 <= len(LINE) <= 180 or not LINE.strip():
        raise SystemExit(f"entry is {len(LINE)} chars, gate is 1-180")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
