#!/usr/bin/env python3
"""Write one funny late excuse to /output/entry.txt."""

import os

LINE = "Sorry I'm late — my smartwatch logged my panic as a workout and made me finish the cool-down."
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Enforce the bounty contract: one sentence, 1-160 UTF-8 characters."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line length {len(line)} outside 1-160")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.endswith("."):
        raise ValueError("line must end as a complete sentence")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
