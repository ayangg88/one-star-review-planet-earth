#!/usr/bin/env python3
"""One-star review of Planet Earth, written as if the planet were a holiday rental.

Writes the single review line to /output/entry.txt and prints it.
Standard library only; no input, no network, no arguments.
The line is 124 characters: one sentence of praise from the brochure,
one sentence of complaint from the guest, and nothing wasted.
"""

import os

ENTRY = (
    # One star, one line: a guest complains the listing hid the flooding.
    "One star. The brochure promised blue skies and endless water; "
    "nobody mentioned the water would be in my living room by 2050."
)


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the review line to path and return it unchanged."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return ENTRY


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()
