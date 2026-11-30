#!/usr/bin/env python3
"""Fortune in One Breath — make.fun entry.

Writes one single-sentence fortune (71 characters) to /output/entry.txt.
The line: a concrete, held image for a person living in 2026 — the phone
put down, the evening already begun. Wise, memorable, generous counsel
for a life of screens, speed and uncertainty.
"""
import os

FORTUNE = "Put the phone down: the evening you were waiting for has already begun."

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(FORTUNE)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
