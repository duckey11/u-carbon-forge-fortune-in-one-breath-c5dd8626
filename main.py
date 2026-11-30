#!/usr/bin/env python3
"""Write one fortune-cookie sentence for a person living in 2026.

Deterministic: no randomness, no time, no environment input. Every run
writes the exact same bytes to /output/entry.txt.
"""

import os

FORTUNE = "Your notifications can wait; the rice on the stove cannot."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
