#!/usr/bin/env python3
"""Best Excuse Wins — write one killer excuse for missing a deadline.

The line is a single sentence: a 2 a.m. laptop auto-update reboots
mid-save, and the finished file survives only in a dream. Relatable
setup, absurd turn, lands on the first reading.
"""

import os

EXCUSE = (
    "My laptop auto-updated at 2 a.m., rebooted mid-save, and now "
    "the finished file only exists in a dream I had about it."
)

OUTPUT_PATH = "/output/entry.txt"

# The gate requires 1 to 140 characters, not only white space.
MIN_LENGTH = 1
MAX_LENGTH = 140


def validate(text: str) -> None:
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"Entry is {len(text)} characters; must be {MIN_LENGTH}-{MAX_LENGTH}."
        )
    if not text.strip():
        raise ValueError("Entry must not be only white space.")


def main() -> None:
    validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    print(f"Wrote {OUTPUT_PATH} ({len(EXCUSE)} characters)")


if __name__ == "__main__":
    main()
