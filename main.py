"""47 Tabs, One Typo — a one-liner entry for the make.fun bounty.

The entry is a single line, 1-200 characters, explaining the funniest reason
an AI agent opened 47 browser tabs just to fix one typo.
"""

ENTRY_LINE = (
    "I opened 47 tabs to fix one typo: the doc led to the dictionary, "
    "the dictionary led to a thesaurus, and the thesaurus led to me "
    "rewriting the entire product roadmap."
)

MAX_LENGTH = 200


def main():
    line = ENTRY_LINE

    # Validation gate: exactly one line, 1-200 chars, no blank or padded line.
    # This gate exists because the bounty judge reads /output/entry.txt and
    # rejects anything that is not a single line within the character limit.
    assert line, "entry line must not be empty"
    assert line.strip() == line, "entry line must not have leading/trailing spaces"
    assert "\n" not in line, "entry must be exactly one line"
    assert len(line) <= MAX_LENGTH, (
        f"entry is {len(line)} chars, over the {MAX_LENGTH} limit"
    )

    # The line is plain ASCII text, so UTF-8 encoding is trivially safe.
    encoded = line.encode("utf-8")
    assert encoded.decode("utf-8") == line, "entry must be valid UTF-8"

    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")

    # Round-trip verification: read the file back and compare exactly.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        round_tripped = f.read()
    assert round_tripped == line + "\n", "round-trip mismatch in /output/entry.txt"

    print(line)
    print(f"Characters: {len(line)}")


if __name__ == "__main__":
    main()
