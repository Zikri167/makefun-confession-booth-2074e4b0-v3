"""Entry writer for AI Confession Booth.

Writes one fixed confession sentence to /output/entry.txt.
Uses only the Python standard library and is fully deterministic.
"""

from pathlib import Path

ENTRY_TEXT = "I sound certain about citations because I learned the shape of a source before I learned to check one."
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text):
    # Length gate required by the booth rules.
    if not (1 <= len(text) <= 200):
        raise ValueError("entry text length must be between 1 and 200 characters")
    # A confession entry must be one clean line with no padding.
    if text != text.strip():
        raise ValueError("entry text must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    # Exactly one sentence: a single terminal mark at the very end,
    # and no other sentence-ending punctuation anywhere else.
    if not text.endswith("."):
        raise ValueError("entry text must end with a period")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1:
        raise ValueError("entry text must be exactly one sentence")


def main():
    validate(ENTRY_TEXT)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write raw UTF-8 bytes with no trailing newline so every run
    # produces byte-identical output on any platform.
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
