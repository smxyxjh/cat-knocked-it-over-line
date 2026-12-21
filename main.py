"""Write the cat's excuse line to /output/entry.txt.

The entry is one funny line, at most 280 characters, in the
voice of a cat who has just knocked something off a table and is
not sorry.  The program validates it (single line, length cap,
UTF-8) before writing, so a bad edit fails loudly here instead
of scoring zero on the server.

The joke is corporate promotion-speak: the object was not
knocked over, it was promoted from table to floor, where it can
be admired at cat eye level.
"""

from pathlib import Path

# The entry line itself, well under the 280-character cap.
LINE = (
    "I didn't knock it over; I promoted it from table to floor, "
    "where it can finally be admired properly, at my eye level."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if line != line.strip():
        raise ValueError("entry must not carry outer white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, gate allows "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        raise ValueError("entry must not be only white space")
    line.encode("utf-8")
    return line


def main() -> None:
    """Validate the line and write it to /output/entry.txt."""
    text = validate(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
