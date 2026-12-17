#!/usr/bin/env python3
"""One line: the worst advice I ever actually followed."""

import os

LINE = (
    "'Tattoo her name, it'll prove you're serious' — it did: "
    "three years on I'm still serious, just only in long sleeves, even in July."
)


def verify(line: str) -> None:
    """Gate self-check: one line, 1-140 characters, not only whitespace."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} chars, cap is 140"
    assert line.strip(), "entry must not be only whitespace"


def main() -> None:
    verify(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
