#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

Writes one original office-life joke, exactly one sentence and under
200 characters, to /output/entry.txt. Python 3.13, standard library only.
"""

import os

JOKE = (
    "The office plant has survived three rounds of layoffs, two CEOs, "
    "and one intern who watered it with cold brew."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Never delete the output directory itself: the grader may run this
    # with a root-owned output dir inside a sticky parent, where removing
    # the directory fails with EPERM. Only write the entry file.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
