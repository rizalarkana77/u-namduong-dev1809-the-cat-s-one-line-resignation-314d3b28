#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter (make.fun entry).

A house cat formally resigns from living with humans, in exactly
one line. Running this module prints the entry and, when an output
directory is available, writes it to entry.txt for the entry gate.
"""

import os

ENTRY = (
    "Dear humans, I resign: kibble pay, a litter-box office, and "
    "unpaid 6 a.m. yowling overtime were never in the contract I "
    "slept on."
)


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it satisfies the entry rules.

    The gate accepts 1-200 characters, the competition asks for
    exactly one line, and that line may contain at most 25 words.
    Failing loudly here beats silently submitting a malformed
    resignation letter.
    """
    if not 1 <= len(entry) <= 200:
        raise ValueError(
            f"entry is {len(entry)} chars; must be 1-200 chars"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    words = len(entry.split())
    if words > 25:
        raise ValueError(f"entry is {words} words; limit is 25")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    print(entry)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir and os.path.isdir("/output"):
        output_dir = "/output"
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(entry + "\n")


if __name__ == "__main__":
    main()
