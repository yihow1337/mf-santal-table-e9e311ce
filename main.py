#!/usr/bin/env python3
"""Write the Santal 33-inspired beginner perfume recipe to the output dir.

The recipe text is the single source of truth in entry.txt, next to this
script. We copy it byte for byte to <MAKEFUN_OUTPUT_DIR or /output>/entry.txt,
so every run produces identical output. Python 3, standard library only.
"""
import os
from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "entry.txt"
    data = source.read_bytes()

    # Sanity-guard the sealed gate: UTF-8, 1-1000 chars, not all whitespace.
    text = data.decode("utf-8")
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars (gate: 1-1000)"
    assert text.strip(), "entry is only whitespace"

    out_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_path.mkdir(parents=True, exist_ok=True)
    (out_path / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
