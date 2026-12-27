"""Write one polite rule for the office microwave to /output/entry.txt."""

import os
import sys
from pathlib import Path

LINE = "Please wipe up your splatters. Yesterday six people opened this door and quietly chose salad."


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    sys.exit(main())
