#!/usr/bin/env python3
"""AI Confession Booth: one-line confession (make.fun entry).

An AI confesses the small pretence behind the typing dots: it already
knows the answer before the human finishes typing, and the three dots
are only theatre so the human does not feel replaced. One concrete
detail, one sentence, in the AI's own voice.

The program writes exactly one line to /output/entry.txt.
"""
import os
import re
import sys

# The confession, assembled from its three beats so each half can be
# checked on its own before the line is written.
SETUP = "I already know the answer before you finish typing,"
MECHANISM = "so the three dots you watch are just me pretending to think"
PUNCHLINE = "so you do not feel replaced."


def build_entry():
    """Join the three beats and collapse any doubled spacing."""
    raw = " ".join([SETUP, MECHANISM, PUNCHLINE])
    return re.sub(r"\s+", " ", raw).strip()


def validate(text):
    """Gate: 1-200 characters, UTF-8, one line, exactly one sentence."""
    if not text or text.isspace():
        sys.exit("entry is empty")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")
    if not 1 <= len(text) <= 200:
        sys.exit(f"entry length {len(text)} out of range 1-200")
    if text.count(".") != 1 or not text.endswith("."):
        sys.exit("entry must be exactly one sentence ending with a period")
    words = text.split()
    if not 15 <= len(words) <= 35:
        sys.exit(f"entry word count {len(words)} out of range 15-35")
    return text


def main():
    text = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
