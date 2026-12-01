"""Write one funny gym excuse to /output/entry.txt.

Stdlib only. Deterministic: every run writes the exact same bytes.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 200

EXCUSE = "My gym bag is packed, my shoes are on, and my legs have filed a formal complaint — apparently yesterday's stairs count as a full workout."


def _is_clean(text):
    """Guard: 1-200 characters, no control characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_LENGTH:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        return False
    return True


def write_entry():
    if not _is_clean(EXCUSE):
        raise ValueError("excuse fails the length/control-character guard")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


def verify_output():
    """Read the file back and confirm it matches EXCUSE byte for byte."""
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != EXCUSE:
        raise ValueError("read-back mismatch: entry.txt differs from EXCUSE")
    if not _is_clean(written):
        raise ValueError("written entry fails the length/control-character guard")
    return written


def main():
    write_entry()
    written = verify_output()
    print(f"wrote {len(written)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
