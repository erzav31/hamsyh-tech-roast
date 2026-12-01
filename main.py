#!/usr/bin/env python3
"""One-Line Tech Roast entry.

Writes a single roast line to /output/entry.txt.
The line is one sentence, first-person, with a concrete number
and the twist in the final clause.
"""

import os

ENTRY = "I scheduled 47 meetings to discuss why nobody has time, then sent a summary calling it productivity."


def main():
    # Gate: entry must be 1-160 UTF-8 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise ValueError(f"entry length {len(ENTRY)} outside 1-160")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
