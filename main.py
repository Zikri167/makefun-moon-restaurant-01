#!/usr/bin/env python3
"""Emit the Moon restaurant review entry."""

import os
import sys
from pathlib import Path

SENTENCE = (
    "Order the tasting menu, but read the bill "
    "before inhaling: oxygen is charged by the breath, "
    "so I spent dessert breathing shallow over a soufflé "
    "swelling beautifully in one-sixth gravity, still "
    "deciding if it earned the air it cost to eat."
)

TERMINATORS = ".!?"
MAX_CHARS = 240


def validate(sentence: str) -> None:
    if sentence == "":
        raise ValueError("empty sentence")
    if len(sentence) > MAX_CHARS:
        raise ValueError(f"sentence too long: {len(sentence)} chars")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must not contain a newline")
    if sentence.strip() != sentence:
        raise ValueError("sentence must not have edge whitespace")
    found = [c for c in sentence if c in TERMINATORS]
    if len(found) != 1:
        raise ValueError("sentence needs exactly one terminator")
    if sentence[-1] not in TERMINATORS:
        raise ValueError("sentence must end with its terminator")


def main() -> int:
    validate(SENTENCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
