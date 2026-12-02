#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line - make.fun entry.

Writes the one-line houseplant text to /output/entry.txt (UTF-8).

The entry: You left for a week and I drank my own condensation. My leaves
are now filing for emancipation.
"""

import sys
from pathlib import Path

ENTRY = "You left for a week and I drank my own condensation. My leaves are now filing for emancipation."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140
MAX_WORDS = 20


def validate_entry(text):
    """Competition gate: the entry must be 1-140 characters, one line."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-140 chars, got %d" % len(text))
    # No leading/trailing whitespace: a stray space would silently change the entry.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # One line only: the text is what appears on the owner's phone.
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    words = text.split()
    if len(words) < 5:
        raise ValueError("entry must be at least 5 words")
    if len(words) > MAX_WORDS:
        raise ValueError("entry must be at most 20 words, got %d" % len(words))
    # A houseplant text is one complete sentence that ends the complaint.
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    # The complaint only works if the plant went a week without water.
    if "week" not in text:
        raise ValueError("entry must mention the week without water")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # make.fun collects outputs as another user: the file must be readable
    # by everyone (a fresh write lands 0660 here, which the check rejects).
    path.chmod(0o644)
    # The collector runs as another user: confirm the mode actually landed.
    if (path.stat().st_mode & 0o777) != 0o644:
        raise IOError("entry file mode is not 0644 after chmod")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    print("round-trip ok: %d chars on disk match the entry" % len(checked))
    return path


def main():
    path = write_entry(ENTRY)
    print("wrote %d chars (%d words) to %s" % (len(ENTRY), len(ENTRY.split()), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
