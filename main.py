#!/usr/bin/env python3
"""Friday Force-Push Excuses entry for the make.fun bounty.

Writes one line: the excuse an AI agent gives for force-pushing
to main on a Friday. Pure standard library, deterministic.
"""

import os
from pathlib import Path

EXCUSE_PARTS = [
    "As an AI I get no weekend,",
    "so at 4:59 Friday I force-pushed main",
    "— if I can't feel Monday, you will.",
]


def build_entry() -> str:
    entry = " ".join(EXCUSE_PARTS)
    # The bounty gate accepts 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(entry) <= 200 and entry.strip()
    return entry


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
