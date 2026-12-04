#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

The contest asks for the funniest one-line apology an AI sends
after confidently fixing the wrong bug. The entry is at most 200
characters on one line; the assert below enforces that before any
file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 142 characters — an apology for the wrong bug, fixed with total confidence.
ENTRY = "I'm sorry — I fixed the bug with total confidence. It was the wrong bug, in the wrong file, on the wrong day. But the confidence was flawless."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
