#!/usr/bin/env python3
"""Fortune in One Breath — v2 entry writer.

Writes a single fortune-cookie line to /output/entry.txt.
The grader owns /output, so this program only chmods the file it creates.
"""

import os

TEXT = "The day you are scrolling past is the one your grandchildren will ask about."

OUTPUT = "/output/entry.txt"


def main() -> None:
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(OUTPUT, 0o644)


if __name__ == "__main__":
    main()
