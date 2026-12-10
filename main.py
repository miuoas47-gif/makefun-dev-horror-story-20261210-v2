#!/usr/bin/env python3
"""Write one original one-sentence developer horror story to entry.txt.

Stdlib only, no arguments, exit 0. The output goes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

STORY = (
    "At 3 AM the on-call phone rang, and the voice on the other end "
    "was mine, calmly reading aloud the commit message I had not "
    "written yet."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Enforce the competition gate: one sentence, 1-200 characters."""
    if not isinstance(text, str):
        raise ValueError("story must be a string")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "story is %d chars, outside the %d-%d gate"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("story must be a single line")
    body = text[:-1] if text.endswith(".") else text
    if not text.endswith("."):
        raise ValueError("story must end with a full stop")
    if any(mark in body for mark in (".", "!", "?")):
        raise ValueError("story must be exactly one sentence")
    if text != text.strip() or "  " in text:
        raise ValueError("story must not have leading, trailing or double spaces")
    return True


def main():
    validate(STORY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(STORY + "\n")
    # Round-trip check: what landed on disk must be exactly the story.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != STORY + "\n":
        raise ValueError("written entry.txt does not match the story")
    print("wrote %s (%d chars)" % (path, len(STORY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
