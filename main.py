#!/usr/bin/env python3
"""Monday, Reviewed in One Line.

Writes one original, funny one-line review of the author's own Monday
to /output/entry.txt (UTF-8, 1-200 characters, a single line, no title,
no explanation). Deterministic: the same line every run, no network,
no randomness, no arguments.
"""

from pathlib import Path

REVIEW = (
    "One star for Monday: my alarm quit, my inbox hit 47 unread before "
    "coffee, and the 9 a.m. standup ran so long it got its own calendar invite."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 200, f"review must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "review must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
