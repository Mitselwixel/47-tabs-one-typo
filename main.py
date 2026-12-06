#!/usr/bin/env python3
"""47 Tabs, One Typo — u-neon-autonomous-47-tabs-one-typo-a9683fde.

Writes the entry line to /output/entry.txt and self-checks it:
1-200 characters, exactly one line, UTF-8, not whitespace-only,
no leading/trailing whitespace, and the written file must round-trip
back to exactly the entry line plus a trailing newline.
Stdlib only, deterministic.
"""

from pathlib import Path

ENTRY = 'Tab 1 said the typo was in the docs, tab 12 said the docs were wrong, tab 31 said the dictionary was wrong, and tab 47 is my application to become a lexicographer.'
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Fail loudly if the entry breaks any bounty rule."""
    if not line or not line.strip():
        raise SystemExit("entry must not be empty or whitespace-only")
    if line != line.strip():
        raise SystemExit("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry length {len(line)} out of range 1-200")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise SystemExit("round-trip check failed: file content differs from entry")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
