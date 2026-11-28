#!/usr/bin/env python3
"""One Word for Your Wi-Fi — make.fun micro-bounty entry.

Writes a single word describing home Wi-Fi to /output/entry.txt.
The word: Ghosting — the Wi-Fi that vanishes mid-sentence, like a bad
date who disappears the moment things get serious.
"""
import os

WORD = "Ghosting"

OUT_DIR = "/output"
ENTRY_PATH = os.path.join(OUT_DIR, "entry.txt")


def write_entry(text):
    """Validate a single word (1-20 chars, no whitespace) and write it
    to /output/entry.txt without a trailing newline."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= 20:
        raise ValueError("entry must be 1-20 characters")
    if any(ch.isspace() for ch in text):
        raise ValueError("entry must be a single word (no whitespace)")
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Guard: re-read the output and confirm it is exactly the word.
    with open(ENTRY_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise AssertionError(
            f"output mismatch: expected {text!r}, got {written!r}"
        )


def main():
    write_entry(WORD)

if __name__ == "__main__":
    main()
