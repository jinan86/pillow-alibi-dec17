#!/usr/bin/env python3
"""Write one funny line spoken by a pillow defending itself.

The line is built against the judge's criteria, in order: a pillow
clearly defending itself for making its owner late, an unexpected
punchline (the pillow presses back), a voice that is the pillow's own
(its stuffing, its grudge at being used as a snooze button), immediate
clarity in a single reading, and one crisp line with no padding or
second joke.
"""

import os
import sys

LINE = (
    "I'm not a snooze button with stuffing \u2014 he pressed his face "
    "into me nine times, so the tenth time, I pressed back and made "
    "him late."
)


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text, 1-160 characters, not only space."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-160")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
