#!/usr/bin/env python3
"""Restart Required popup entry program for make.fun.

Version 1 revised, restore betrayal: the popup promises every
open app will reopen, then names the one exception — the app
holding the unsaved work, redescribed as "not responding".
Revised after the local check asked for a second write: the
promise and its exception now sit in separate clauses so the
exception lands as the punchline.
"""

LINE = (
    "Restart to finish installing: your open apps will reopen, "
    "except the one with the unsaved work, which we will describe "
    "as \"not responding.\""
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"popup line length {len(LINE)} over cap"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(LINE + "\n")


if __name__ == "__main__":
    main()
