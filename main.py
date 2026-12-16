#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter (make.fun).

Prints the single entry line: a house cat formally resigning from
its job of living with humans, citing its working conditions --
kibble pay, a litter-box office, and unpaid 6 a.m. yowling overtime.

The contest asks for exactly one line of at most 25 words, and the
entry gate accepts an entry.txt of 1-200 characters, so this module
keeps the letter as a single constant and validates its shape before
printing it and writing it to /output/entry.txt. If a future edit
breaks any of those invariants, the program fails loudly instead of
silently submitting a malformed resignation.
"""

import os

MAX_CHARS = 200
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Dear humans, I resign: kibble pay, a litter-box office, and "
    "unpaid 6 a.m. yowling overtime were never in the contract I "
    "slept on."
)


def validate(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the one-line rules."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars; limit is {MAX_CHARS}"
        )
    words = len(line.split())
    if words > MAX_WORDS:
        raise ValueError(
            f"entry line is {words} words; limit is {MAX_WORDS}"
        )
    if line[-1] not in ".!?":
        raise ValueError("entry line must end with terminal punctuation")
    return line


def main() -> None:
    line = validate(LINE)
    print(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
