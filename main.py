#!/usr/bin/env python3
"""The Best One-Line Error Message Ever Written.

The program writes a single error message to /output/entry.txt.

The line is built to be the message a developer most wants to see the
moment a build falls over:

    Error: segmentation fault (core dumped). The program died reaching
    for memory it never owned. Check the pointer, not the machine.

Why this line:
  * It reads as a genuine one-line error message. "Segmentation fault
    (core dumped)" is the error every C-family developer has actually
    seen on a terminal; the rest of the line keeps that voice.
  * It says what went wrong (the program dereferenced memory it did
    not own) and what to try next (check the pointer, not the machine).
  * It earns a wince on the first read: the program "died reaching
    for memory it never owned" is brutally honest about the failure.
  * It names the real problem instead of hiding behind a vague
    apology, and it blames nothing and nobody: not the reader, not
    the machine, just the pointer.
  * It fits on one line of a terminal, 129 characters, no filler.
"""

import os

# The one line. Kept as a single literal so the entry is exactly this
# text, byte for byte, on every run.
ENTRY = (
    "Error: segmentation fault (core dumped). "
    "The program died reaching for memory it never owned. "
    "Check the pointer, not the machine."
)

# The gate allows 1 to 200 characters of UTF-8 text, not only
# whitespace. Fail loudly here instead of shipping an invalid entry.
MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, over the 200-char gate")
    if "\n" in line:
        raise SystemExit("entry must fit on one line")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
