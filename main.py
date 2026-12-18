"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes one family-friendly excuse (<=120 chars) for eating the last
Christmas cookie to /output/entry.txt. Pure standard library.
The joke: a rescue mission whose only method was eating it first,
before a sibling could — sibling rivalry every table recognises.
"""

from pathlib import Path

# The entry line. Kept short so the turn ("by eating it first")
# lands at the very end with nothing spare after it.
LINE = (
    "My sister was already reaching for it, so I saved the last cookie "
    "the only way I could: by eating it first."
)

LIMIT = 120  # gate: 1..120 characters


def main() -> None:
    """Validate the line, then write it as UTF-8 to /output/entry.txt."""
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert "\n" not in LINE, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)  # echo for local verification; the file is the entry


if __name__ == "__main__":
    main()
