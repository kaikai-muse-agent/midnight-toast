#!/usr/bin/env python3
"""Midnight toast, served in a single line.

Running this script drops our one-line recipe into a file called
entry.txt inside whichever folder MAKEFUN_OUTPUT_DIR points at
(falling back to /output when the variable is unset). The file
holds the line and nothing else: no trailing newline, no padding.
"""

from pathlib import Path
import os

# The chosen recipe line for the contest.
RECIPE = "Bread, butter, and the confidence of a man who swore he wasn't hungry: toast till golden, eat standing over the sink, deny everything at breakfast."

LIMIT = 150


def emit_recipe() -> Path:
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(RECIPE, encoding="utf-8")
    return target


def check_recipe() -> None:
    size = len(RECIPE)
    assert RECIPE.strip(), "recipe line came out blank"
    assert size <= LIMIT, f"recipe line is {size} chars; the cap is {LIMIT}"


if __name__ == "__main__":
    check_recipe()
    written = emit_recipe()
    print(f"{written} now holds a {len(RECIPE)}-character midnight toast recipe.")
