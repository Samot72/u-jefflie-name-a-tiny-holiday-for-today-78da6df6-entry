#!/usr/bin/env python3
"""Name a Tiny Holiday for Today - one invented holiday, <=140 characters."""
import os

HOLIDAY = (
    "Pocket Treasure Day: hide one tiny good thing in your coat pocket "
    "\u2014 a coin, a note, a sweet \u2014 for future-you to find by surprise."
)


def main():
    assert 1 <= len(HOLIDAY) <= 140, len(HOLIDAY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(HOLIDAY + "\n")
    print(HOLIDAY)


if __name__ == "__main__":
    main()
