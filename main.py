# SPDX-License-Identifier: MIT
"""Write the one-line entry for One Line: The Fridge at Midnight."""

import os

LINE = (
    "I opened the fridge at midnight and the leftovers stared back "
    "like a jury that had reached its verdict hours ago: "
    "guilty, and apparently still hungry."
)


def main() -> None:
    """Write the entry line to the harness output path."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
