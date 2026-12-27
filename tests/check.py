"""Run main.py twice into fresh folders and check what it wrote."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"


def run_once(name: str) -> bytes:
    folder = WORK / name
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(folder))
    subprocess.run(
        [sys.executable, "-P", "-s", str(ROOT / "main.py")],
        env=env,
        check=True,
        timeout=10,
    )
    return (folder / "entry.txt").read_bytes()


def main() -> None:
    first = run_once("run1")
    second = run_once("run2")
    assert first == second, "two runs wrote different bytes"
    text = first.decode("utf-8")
    assert text.strip(), "the entry is blank"
    assert 1 <= len(text) <= 160, f"{len(text)} characters"
    assert len(text.splitlines()) == 1 and not text.endswith("\n"), "not one line"
    assert text == text.strip(), "white space at an end"
    assert text.isascii(), "a character outside plain ASCII"
    print(f"ok: {len(text)} characters, 1 line, same bytes twice")
    print(text)
    check_shortlist(text)


def check_shortlist(entry: str) -> None:
    """The ten lines in NOTES.md all fit, and the first one is the entry."""
    notes = (ROOT / "NOTES.md").read_text(encoding="utf-8")
    section = notes.split("## Shortlist\n", 1)[1].split("\n## ", 1)[0]
    lines = [row.split(". ", 1)[1] for row in section.splitlines() if row[:1].isdigit()]
    assert len(lines) == 10, f"{len(lines)} lines in the shortlist"
    assert lines[0] == entry, "the first of the shortlist is not the entry"
    assert all(len(line) <= 160 and line.isascii() for line in lines), "a line does not fit"
    print("ok: shortlist lengths", [len(line) for line in lines])


if __name__ == "__main__":
    main()
