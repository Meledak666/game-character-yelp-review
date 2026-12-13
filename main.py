#!/usr/bin/env python3
"""One-line Yelp review by a game character rating its player."""
import os

LINE = "★☆☆☆☆ 99 potions in my bag, 3% health in my body, and he's \"saving them for later.\" Later is my funeral."


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
