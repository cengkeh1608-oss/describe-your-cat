"""Describe Your Cat in One Line — entry writer.

Writes the one-line cat description to the output directory.
"""

import os
from pathlib import Path

NAME = "Bimo"
LOOKS = "a small grey cat"
HABIT = "sleeps inside the motorcycle helmet I leave by the door"
EVIDENCE = "I have ridden to work twice with cat hair on my forehead"
TURN = "and once, briefly, with Bimo"

LINE = f"{NAME}, {LOOKS}, {HABIT}; {EVIDENCE} {TURN}."


def check_gate(text: str) -> str:
    """The gate: UTF-8 text of 1 to 200 characters, one line, not blank."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    text = check_gate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
