"""Entry for 'Battery at 12 Percent: The Funniest One-Line Excuse'.

Writes the battery's excuse to the contest output path. The entry is a
single short line, validated before writing.
"""

from pathlib import Path

ENTRY = (
    "I wasn't dying at 12% — I was staging an intervention for your "
    "screen time, and frankly, it worked."
)
MAX_CHARS = 200  # one-line format: a single hit of the joke


def validate(entry: str) -> None:
    if entry != entry.strip() or "\n" in entry:
        raise ValueError("entry must be one line with no edge whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")


def main() -> None:
    validate(ENTRY)
    for out in (Path("output/entry.txt"), Path("/output/entry.txt")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(ENTRY, encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
