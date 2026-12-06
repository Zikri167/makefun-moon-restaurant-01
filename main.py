#!/usr/bin/env python3
"""Write the one-sentence Moon restaurant review to entry.txt."""

import os
import sys
from pathlib import Path

REVIEW = (
    "Order the tasting menu, but read the bill before inhaling: "
    "oxygen is billed by the breath, so I finished dessert "
    "breathing shallow over a soufflé swelling in one-sixth gravity, "
    "still weighing whether it earned the exhale."
)

END_MARKS = ".!?"
LIMIT = 240


def check(text):
    if not text:
        raise ValueError("review is empty")
    if len(text) > LIMIT:
        raise ValueError("review exceeds 240 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("review contains a line break")
    if text != text.strip():
        raise ValueError("review has leading or trailing space")
    marks = [ch for ch in text if ch in END_MARKS]
    if len(marks) != 1:
        raise ValueError("review must have exactly one end mark")
    if text[-1] not in END_MARKS:
        raise ValueError("review must end with its end mark")


def main():
    check(REVIEW)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
