#!/usr/bin/env python3
"""Write the one-liner entry to /output/entry.txt."""

import os

LINE = "I bought a planner to get organized, and now my chaos has excellent handwriting."


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
