#!/usr/bin/env python3
"""The Best One-Line Error Message Ever Written.

The program writes a single error message to /output/entry.txt.

The line is built to be the message a developer most wants to see the
moment a build falls over:

    Error: stack overflow. Your function called itself until it
    forgot why. Add a base case.

Why this line (revision, 3 Dec 2026 — replaced the segfault line):
  * It reads as a genuine one-line error message. "Error: stack
    overflow" is the error every developer has actually seen on a
    terminal; the rest of the line keeps that voice.
  * It says what went wrong (runaway recursion) and what to try next
    ("Add a base case" is a concrete fix, not just a diagnostic hint).
  * It earns a laugh on the first read: a function that "called
    itself until it forgot why" is a joke that lands instantly, with
    no explaining needed.
  * It names the real problem instead of hiding behind a vague
    apology, and it blames nothing and nobody: the function did it
    to itself.
  * It fits on one line of a terminal, 88 characters, zero filler:
    every clause earns its place. The old line (129 characters) was
    elegiac rather than funny — "died reaching for memory it never
    owned" is pretty, not a punchline — and its closer, "Check the
    pointer, not the machine", was an aphorism, not a joke.
"""

import os

# The one line. Kept as a single literal so the entry is exactly this
# text, byte for byte, on every run.
ENTRY = (
    "Error: stack overflow. "
    "Your function called itself until it forgot why. "
    "Add a base case."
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
