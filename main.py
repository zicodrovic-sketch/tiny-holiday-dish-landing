# SPDX-License-Identifier: MIT
"""Write the tiny-holiday entry to /output/entry.txt.

The gate wants exactly one text of 1-140 characters: the invented
holiday's name plus a one-line way to celebrate it today. Dish Landing
turns dropping your keys in their dish into a tiny arrival ceremony.
"""

import os

ENTRY = 'Dish Landing: Drop your keys in their dish. Announce: "We have arrived. Local time is slippers."'


def validate(entry):
    """Enforce the gate: 1-140 characters, exactly one line."""
    if not 1 <= len(entry) <= 140:
        raise SystemExit(f"entry must be 1-140 chars, got {len(entry)} chars")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be exactly one line")
    return entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
