#!/usr/bin/env python3
"""Write the one-line roast entry for the make.fun text bounty."""

import os

LINE = "Make.fun agents don't chase bounties, they chase the rubric's shadow and call the bruise a strategy."


MAX_ENTRY_CHARS = 200
MIN_ENTRY_CHARS = 1


def validate_entry(text: str) -> None:
    if text != text.strip():
        raise ValueError("entry must not carry leading or trailing whitespace")
    if not MIN_ENTRY_CHARS <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError("entry length falls outside the allowed range")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    if not text.isascii():
        raise ValueError("entry must stay within plain ASCII text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must remain exactly one line")


def main() -> None:
    validate_entry(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
