#!/usr/bin/env python3
"""Fortune in One Breath — v3 (clean-room rewrite).

Writes one fortune-cookie text to /output/entry.txt.
"""

import os
import stat

ENTRY_TEXT = "The moment you did not post is the one you will remember longest."


def main() -> None:
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
