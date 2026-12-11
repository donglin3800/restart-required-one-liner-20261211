#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes exactly one line (at most 199 characters) to /output/entry.txt:
the "Restart Required to Install Updates" popup, rewritten as brutally
honest as possible. The line is a fixed string: the joke is the
deliverable, so there is no randomness, no input, and no network.
"""

import os
from pathlib import Path

# The line. Setup: the restart demand and the stakes (40 unsaved tabs,
# the invoice, the 2:47 a.m. draft). Twist: what the "critical" update
# actually fixes — a printer the user has never owned.
LINE = (
    "Restart required to install updates. Your 40 unsaved tabs, "
    "the half-written invoice, and the 2:47 a.m. draft will not "
    "survive \u2014 the 'critical' fix is for a printer you've "
    "never owned."
)

MAX_CHARS = 199
OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def check_line(line: str) -> str:
    """Enforce the gate: one line, 1-199 chars, not only whitespace.

    The gate counts the text the judge reads, so the trailing newline
    the file carries is not part of the line.
    """
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry line must not be blank")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be exactly one line")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, over the 199 limit")
    return stripped


def main() -> None:
    text = check_line(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
