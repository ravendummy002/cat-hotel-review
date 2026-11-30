#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes the funniest one-line hotel review a cat would leave for its human
to /output/entry.txt. The human is the hotel: minibar, concierge, checkout.
"""

import os

ENTRY = (
    "The minibar held one treat, the concierge ate it, "
    "and checkout is 11am. I live here. I am never leaving."
)


def main() -> None:
    # Gate: one line, 1-159 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 159:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-159")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
