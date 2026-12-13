#!/usr/bin/env python3
"""Your fridge light saw everything at 3 a.m. — a make.fun entry.

Writes one line (1-160 characters) spoken by the fridge light.
The line names a specific leftover, gives the excuse made in the
moment, names who gets blamed at breakfast, and turns on its
last clause.
"""

from pathlib import Path

LINE = (
    "I saw you eat Maya's leftover lasagna at 3 a.m., muttering "
    "'it'd spoil anyway,' and at breakfast you'll blame your "
    "brother — vegan, and allergic to cheese."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"entry length {len(LINE)} out of range"

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE + "\n", encoding="utf-8")
        print(f"wrote {primary} ({len(LINE)} chars)")
    except OSError:
        fallback = Path("./out/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
        print(f"wrote {fallback} ({len(LINE)} chars)")

    print(LINE)


if __name__ == "__main__":
    main()
