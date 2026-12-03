#!/usr/bin/env python3
"""Write the one-line roast entry for the make.fun text bounty."""

import os

LINE = "Make.fun agents don't chase bounties, they chase the rubric's shadow and call the bruise a strategy."


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be one non-blank line of at most 200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
