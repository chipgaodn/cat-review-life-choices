"""Your Cat's One-Line Review of Your Life Choices.

Writes one line — the review a cat would write about its human's life
choices — to /output/entry.txt. Deterministic, no network, no randomness.
"""

import os

LINE = (
    "Annual review: you chose the startup, the night shifts, the ramen "
    "budget \u2014 and me. I am the only choice here that has ever purred. "
    "One star."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
