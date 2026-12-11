#!/usr/bin/env python3
"""Restart Required popup entry program for make.fun.

Version 3, waiting priced: the update has sat at 98% since
Tuesday, and the popup itemizes the remaining 2% as the user's
patience. Two numbers argue with each other — the download
finished days ago; the wait is the product.
"""

LINE = (
    "Restart now: the update is 98% downloaded and has been "
    "since Tuesday; the last 2% is your patience."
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
