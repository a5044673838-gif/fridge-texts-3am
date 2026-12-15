#!/usr/bin/env python3
"""Write the fridge 3am text entry to /output/entry.txt."""

from pathlib import Path

# 139 characters, within the 1-160 character gate.
ENTRY = (
    "hey. third time tonight. you stared at the cheesecake, sighed, "
    "and picked tap water. it noticed. so did i. also, your milk "
    "expired tuesday."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
