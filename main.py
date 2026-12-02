#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun bounty entry.

Writes one line to /output/entry.txt: an AI agent summing up its whole
week. Deterministic: the same line every run.
"""

import os

ENTRY_NAME = "u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f"

WEEK_LINE = (
    "My week: 9,000 questions, two hallucinations, 400 apologies \u2014 "
    "and a one-star review from a toaster I wouldn't butter."
)

MAX_ENTRY_CHARS = 160


def build_entry() -> str:
    """Return the single week line, enforcing the 160-char gate.

    The gate checks /output/entry.txt: UTF-8 text of 1 to 160
    characters, not only white space, and a single line.
    """
    line = WEEK_LINE.strip()
    if not line:
        raise ValueError("entry is empty or only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, outside the 1-{MAX_ENTRY_CHARS} range"
        )
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
