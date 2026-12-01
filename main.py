#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 rice cooker.

Writes one deadpan, single-sentence wall card to /output/entry.txt.

The card treats an ordinary household rice cooker as a gallery artifact
and explains it, straight-faced, to archaeologists of the year 3026.
"""

import os

ENTRY = (
    "Rice cooker, 2026: a lidded electric pot with a single button that, "
    "pressed once each morning, steamed the household's rice and then kept "
    "it warm for hours while everyone forgot it was there."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def verify(text):
    """Check the card meets the competition gate before writing it."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    # A wall card is one sentence: exactly one full stop, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    # A wall card is one clean line: no newlines, no leading or trailing
    # whitespace, and no doubled spaces left over from an edit.
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single clean line")
    if "  " in text:
        raise ValueError("entry must not contain doubled spaces")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    return True


def main():
    verify(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))


if __name__ == "__main__":
    main()
