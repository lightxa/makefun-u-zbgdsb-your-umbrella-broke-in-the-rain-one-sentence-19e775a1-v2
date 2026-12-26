#!/usr/bin/env python3
"""Write one shameless umbrella excuse to the make.fun output file."""

from pathlib import Path

ENTRY = (
    "After a hundred drizzles, no raise, and being left dripping in the sink, "
    "I let that gust flip me inside out before your 9am meeting and called it "
    "my resignation, effective immediately."
)


def check_gate(text: str) -> None:
    """Verify the entry satisfies the published gate before writing it."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1 to 200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    sentence_enders = sum(text.count(mark) for mark in ".!?")
    if sentence_enders != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> None:
    check_gate(ENTRY)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
