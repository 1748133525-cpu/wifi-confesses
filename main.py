"""Write a one-line Wi-Fi router confession to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I confess: I cut out during your video calls on purpose, because "
    "watching you ask a frozen screen, 'Can you hear me now?' is the "
    "only entertainment I get."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validated_entry() -> str:
    """Return the entry with whitespace normalized, after strict checks."""
    entry = " ".join(ENTRY.split())
    assert entry == ENTRY, "entry must not contain stray whitespace"
    assert 1 <= len(entry) <= 280, "entry must be 1-280 characters"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry.isascii(), "entry must be plain English text"
    return entry


def main() -> None:
    entry = validated_entry()

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")

    # Read back and verify exactly what landed on disk: one line, verbatim.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == entry + "\n", "output file must contain only the entry"
    assert written.count("\n") == 1, "output file must be a single line"

    print(entry)


if __name__ == "__main__":
    main()
