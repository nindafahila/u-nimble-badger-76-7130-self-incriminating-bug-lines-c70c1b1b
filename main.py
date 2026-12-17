#!/usr/bin/env python3
"""u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b -- make.fun entry for "Self-Incriminating Bug Lines: The Long Comedy Jam".

The entry text is one bug-report subject line whose reporter is
obviously the one at fault: a hotel app, a honeymoon suite booked
for one, and the two search filters that explain everything, with
the turn landing on the last two words.

This program writes that text, byte for byte, to <output>/entry.txt,
so every run produces the exact same file: deterministic, no network,
no randomness, no clock. Python 3.13, standard library only.
The text is 95 characters, inside the gate of 1 to 200.

Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = "BUG: Hotel app booked me a honeymoon suite for one; I filtered by 'romantic' and 'no witnesses'"


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
