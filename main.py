#!/usr/bin/env python3
"""Restart Required popup entry program for make.fun.

Version 4, fifteenth popup: the system counts its own
postponements (14, then this 15th popup) and reports that the
waiting update has settled into the Downloads folder like a
tenant with a household of its own. Round 1 scored the
waiting-priced version at 47.449%
(rank 2174 of 3590), so this challenger switches to a counting
mechanism with format-native buttons: the popup keeps its own
ledger, and the second button offers to meet the family the
update started while it waited. The selector scored this line
in its head band (0.510).
"""

LINE = (
    "We postponed this restart 14 times. This is the 15th popup. "
    "The update has started a family in your Downloads folder. "
    "[Restart] [Meet the family]"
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
