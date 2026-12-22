#!/usr/bin/env python3
"""Write the one-line mosquito entry to the output directory."""
import os
import stat

# Time, room place, and bite spot in one breath; the blanket is the villain.
LINE = (
    "3:17 a.m., off the cold windowpane, I bit your kneecap"
    "—your blanket had a restraining order on me."
)
assert len(LINE) <= 100 and "\n" not in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
