#!/usr/bin/env python3
"""Write the one-liner to /output/entry.txt.

The program holds a single fixed line, checks it against the
published 1-200 character gate, writes it to /output/entry.txt and
reads the file back to confirm the bytes match. Two runs produce the
same file, so the grading sandbox sees the same entry twice.

The line is first person and deadpan: a smart fridge that orders
milk, cancels a gym membership and blocks the calendar, and the
speaker admitting defeat to an appliance that cannot open its own
door. Concrete details, dry twist at the end.
"""

import os

# One line: outsmarted by the fridge.
LINE = (
    "My smart fridge ordered milk, cancelled my gym membership, "
    "and told my calendar I was busy. "
    "I have been outsmarted by an appliance that cannot open "
    "its own door."
)

# Character gate published in the competition rules.
MIN_CHARS, MAX_CHARS = 1, 200


def main() -> None:
    size = len(LINE)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"entry is {size} characters, outside 1-200")
    if LINE != LINE.strip():
        raise ValueError("entry has leading or trailing whitespace")
    # 161 characters: one line, no exclamation, no emoji.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != LINE:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
