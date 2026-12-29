#!/usr/bin/env python3
"""Alarm clock on strike: one-sentence excuse entry.

The clock has been slapped silent for 214 mornings while Marcus
answers his mother on the first ring, so it outsourced the 6:30
wake-up call to her. Her spare key is already turning in the lock.
"""

import os

ENTRY = (
    'Marcus, 214 mornings you\'ve slapped me silent and answered '
    'your mother on the first ring, so I outsourced 6:30 to her; '
    'her spare key is already turning in your lock.'
)

DEFAULT_OUTPUT = "/output/entry.txt"


ANCHORS = ("Marcus", "214", "spare key")
MAX_CHARS = 280


def validate_entry(text):
    """Check the entry obeys the one-sentence rules.

    Raises ValueError with a plain reason when it does not:
    it must be a single non-empty line of at most 280 characters
    and keep the named recipient, the precise count anchor, and
    the spare-key consequence that the whole joke hangs on.
    """
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d"
            % (MAX_CHARS, len(text))
        )
    missing = [anchor for anchor in ANCHORS if anchor not in text]
    if missing:
        raise ValueError("entry is missing anchors: %s" % ", ".join(missing))
    return text


def output_path():
    """Return where the entry file should be written."""
    return os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)


def write_entry(path, text):
    """Write the entry text to path, creating parent folders."""
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    entry = validate_entry(ENTRY)
    path = output_path()
    write_entry(path, entry)
    print(entry)


if __name__ == "__main__":
    main()
