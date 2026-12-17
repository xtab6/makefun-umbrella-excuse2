#!/usr/bin/env python3
"""Write one funny line: the umbrella's excuse for vanishing in the rain.

Deterministic, standard library only, no network. The grader mounts
/output as the only writable folder; locally we fall back to ./output.
Only the contents of the output folder are cleaned, never the folder
itself (the grader mounts it, so removing it would fail).
"""

import os
import shutil
from pathlib import Path

LINE = (
    "I didn't vanish in the rain, I moved out — two taxis, your brother's "
    "hallway and one gust through my bent ribs was notice enough."
)


def output_dir() -> Path:
    mounted = Path("/output")
    if mounted.is_dir() and os.access(mounted, os.W_OK):
        return mounted
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local


def main() -> None:
    out = output_dir()
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
