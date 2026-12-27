"""Write one polite rule for the office microwave to /output/entry.txt."""

import os
import sys
from pathlib import Path

LINE = "Please microwave your lovely fish only when a meeting runs over. Nothing else has ever ended one."
LIMIT = 160


def checked(line: str) -> str:
    """Return the line unchanged, or stop with an error if it cannot be entered."""
    if not line.strip():
        raise SystemExit("the line is blank")
    if len(line) > LIMIT:
        raise SystemExit(f"the line has {len(line)} characters, the limit is {LIMIT}")
    if line.splitlines() != [line]:
        raise SystemExit("the entry must be exactly one line")
    return line


def main() -> None:
    data = checked(LINE).encode("utf-8")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    sys.exit(main())
