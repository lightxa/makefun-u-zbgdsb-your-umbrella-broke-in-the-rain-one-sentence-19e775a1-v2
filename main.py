#!/usr/bin/env python3
"""Write the one-sentence umbrella entry to the output file."""

from pathlib import Path

ENTRY = (
    "After a hundred drizzles, no raise, and being left dripping in the sink, "
    "I let that gust flip me inside out before your 9am meeting and called it "
    "my resignation, effective immediately."
)


def self_check(text):
    """Validate the entry before anything is written."""
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8 text")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1:
        raise ValueError("entry must be exactly one sentence")


def write_entry(text):
    """Write to /output/entry.txt, falling back to ./entry.txt."""
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        target = Path("./entry.txt")
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main():
    self_check(ENTRY)
    target = write_entry(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {target}")


if __name__ == "__main__":
    main()
