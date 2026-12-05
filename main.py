#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line (107 characters, cap 140) to /output/entry.txt.

The line names the pettiest thing a piece of software has ever done
to a person: a password manager that forgot the one password it
exists to remember, then punished its owner for remembering it.
"""

import os

ENTRY = (
    "Sam's password manager forgot his password, then locked him out "
    "for guessing it right three times in a row."
)

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only white space. Refuse to write anything outside it.
assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, cap is 140"
assert ENTRY.strip(), "entry must not be only white space"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
