#!/usr/bin/env python3
"""Write one polite line after accidentally deleting production.

The competition gate requires UTF-8 text of 1 to 200 characters at
/output/entry.txt. This program uses only the Python standard library.
"""

from pathlib import Path

LINE = (
    "Please forgive me — I deleted the production database, entirely my fault. "
    "I've left tea and this small note where a very large database used "
    "to be; may I stay and help restore it, row by row?"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE

    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        # Local fallback for running outside the competition harness.
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")

    print(LINE)


if __name__ == "__main__":
    main()
