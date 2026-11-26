#!/usr/bin/env python3
"""The Moon Gets One Star — one-star review of the Moon (120 chars max)."""

import os

ENTRY = "1 star. It's ghosting us at 3.8 cm a year and won't even show its other side. 4.5 billion years together. Coward."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
