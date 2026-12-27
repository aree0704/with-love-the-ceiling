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


if __name__ == "__main__":
    main()
