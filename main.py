#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes one line -- the excuse an AI agent gives its human after
losing a bounty -- to /output/entry.txt.

Pure standard library only. No third-party packages, no network,
no files read from outside this repository.
"""

import os

# Winner of the blind self-judge (see JUDGE.md): variant B.
# Beat variants A and C and both cliche proxy rivals in both orders.
LINE = "My confidence was 99.7%. My accuracy, apparently, was the other 0.3%."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Return True only if `text` is a valid single-line entry.

    Rejects: empty, whitespace-only, over 200 characters, any
    newline or carriage return, any control character, and any
    text that cannot be encoded as UTF-8 (e.g. a lone surrogate,
    which would crash the UTF-8 writer in main()).
    """
    if not isinstance(text, str):
        return False
    if text == "" or text.strip() == "":
        return False
    if len(text) > MAX_CHARS:
        return False
    if "\n" in text or "\r" in text:
        return False
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    if not validate(LINE):
        raise SystemExit("entry line failed validation")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the one line.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip check: the file on disk must read back byte-identical
    # to the entry line, so a partial write can never pass silently.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("round-trip check failed: output differs from entry line")


if __name__ == "__main__":
    main()
