#!/usr/bin/env python3
"""Restart Required popup entry program for make.fun.

Version 2, hostage button: the popup announces a ten-minute
countdown and confesses that its own "Remind me later" button
is decorative. The interface admits the choice it offers was
never real; the honesty is the joke.
"""

LINE = (
    "Your computer will restart in 10 minutes. The \"Remind me "
    "later\" button is decorative; it has never once reminded "
    "anyone later."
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
