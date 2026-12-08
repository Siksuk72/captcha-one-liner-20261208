#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — make.fun entry.

The program writes a single line, spoken by a CAPTCHA challenge to the
human trying to prove they are not a robot, to /output/entry.txt.

The joke: the machine grudgingly admits the human passed, then immediately
takes it back — fake politeness, open suspicion, and a tiny bit of power,
all in the CAPTCHA's own voice.
"""

from pathlib import Path

# The line, as the CAPTCHA says it. 1-200 characters, one line, no padding.
CAPTCHA_LINE = (
    "You passed. Barely. Your clicks moved like a robot pretending "
    "to be tired. Do it again, but human this time."
)

MAX_CHARS = 200


def check_line(line: str) -> str:
    """Make sure the line is a single valid entry before writing it."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("the line must not be empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("the entry must be exactly one line")
    if any(ord(ch) < 32 for ch in stripped):
        raise ValueError("the entry must not contain control characters")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"the line is {len(stripped)} chars, over the 200 limit")
    return stripped


def main() -> None:
    line = check_line(CAPTCHA_LINE)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
