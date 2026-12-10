#!/usr/bin/env python3
"""The funniest excuse for a printer that dies on deadline day.

SPDX-License-Identifier: MIT
Copyright (c) 2026 Lucky Amusuvi
"""

import os
import shutil

ENTRY = (
    # One spoken line: the printer's own voice, motive revealed last.
    "This is not a paper jam. I read your deadline, counted 47 pages, "
    "and decided today is my day off. Bring biscuits and we'll talk."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the output directory's contents, never the directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    entry = ENTRY.strip()
    # Gate: one line, 1-160 UTF-8 characters, not only whitespace.
    assert 1 <= len(entry) <= 160, f"entry must be 1-160 chars, got {len(entry)}"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry, "entry must be a single line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
