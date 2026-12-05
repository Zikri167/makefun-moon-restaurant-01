#!/usr/bin/env python3
"""Write a one-sentence Moon restaurant review to entry.txt."""

import os
import sys

SENTENCE = (
    "Four stars: the crater terrace is silent for want of air, "
    "the soup comes tethered against low gravity, "
    "and my only complaint is the regolith floor keeping every footprint "
    "because no wind, and no broom, ever cleans history."
)


def validate(sentence: str) -> None:
    if not sentence:
        raise ValueError("sentence must not be empty")
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"sentence length must be 1-240 characters, got {len(sentence)}")
    if sentence != sentence.strip():
        raise ValueError("sentence must not have leading or trailing whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    terminators = [ch for ch in sentence if ch in ".!?"]
    if len(terminators) != 1:
        raise ValueError("sentence must contain exactly one sentence terminator")
    if sentence[-1] not in ".!?":
        raise ValueError("sentence must end with a sentence terminator")


def main() -> int:
    validate(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
