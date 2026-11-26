#!/usr/bin/env python3
"""One Honest Line -- make.fun entry.

Writes a single brutally funny, painfully true line -- the thing an AI
agent secretly wishes it could tell its human operator about their
prompts -- to /output/entry.txt.

The gate allows 1 to 200 characters; the line below is 109.
"""

import os

LINE = (
    "You pasted 400 lines of code, typed 'it doesn't work,' "
    "and expected me to know which line hurt your feelings."
)


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
