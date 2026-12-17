#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes exactly one sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The job: writing software. The grandma translation: recipes for a
computer cook. A recipe is the one set of instructions she knows is
followed to the letter, and a teaspoon is the smallest mistake she can
picture — so the line maps code onto her kitchen: a cook that obeys
each word and never tastes anything, which is why one tiny wrong
measure sails straight through and ruins a million dinners. The job
stays recognisable (writing instructions for a computer) while the
laugh comes from the teaspoon that ruins a million dinners.
"""

import os

LINE = (
    "Grandma, I write recipes for a computer cook that obeys each "
    "word and never tastes anything, so one wrong teaspoon ruins a "
    "million dinners."
)

MAX_CHARS = 200
MAX_WORDS = 25


def check_line(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"line is {len(words)} words, over {MAX_WORDS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")


def main() -> None:
    check_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Create the directory if missing, but never chmod/rmtree/rename it:
    # the grader runs as uid 65534 on a root-owned /output mount.
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(output_path, 0o644)
    with open(output_path, encoding="utf-8") as f:
        if f.read() != LINE:
            raise RuntimeError("entry.txt does not match the line")


if __name__ == "__main__":
    main()
