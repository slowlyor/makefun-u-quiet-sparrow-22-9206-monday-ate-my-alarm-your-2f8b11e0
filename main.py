#!/usr/bin/env python3
"""Monday Ate My Alarm: one funny excuse line, at most 160 characters.

The whole joke is a tiny workplace drama: the alarm does not merely
fail to ring, it resigns, explains itself on a sticky note, and walks
off with the car keys. The last two words turn that resignation into
the morning's real disaster.
"""

from pathlib import Path

# Final wording: a specific quit time and a sticky note make it feel
# lived-in, "severance" is the surprise turn, and the flat two-word
# ending lands the consequence without needing a second joke.
EXCUSE = (
    "Monday update: my alarm quit at 6:04, left a Post-it saying "
    "'nine snoozes isn't a relationship,' and took my car keys as "
    "severance. I'm walking."
)

MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not line.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
