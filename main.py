#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — make.fun entry.

Writes one line (at most 140 characters): the apology a smart speaker
gives its owner after mishearing them. Standard library only.
Deterministic: the same bytes on every run.

Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space, a single line. The program validates
the gate itself and fails loudly instead of writing a bad file.
"""

import os
import sys

ENTRY = (
    "Sorry, I heard 'remind me to stretch' as 'remind me to snitch.' "
    "I have told your dentist everything. "
    "He sends his regards, and a bill."
)

MAX_CHARS = 140


def output_dir() -> str:
    return os.environ.get("OUTPUT_DIR") or "/output"


def _remove_file(path: str) -> None:
    """Remove one file if present. Never touches directories."""
    if os.path.exists(path):
        os.unlink(path)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} characters, gate allows 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1

    outdir = output_dir()
    os.makedirs(outdir, exist_ok=True)
    # Clean only the file we own. Never remove the output directory
    # itself: as the grader user it is a mount we cannot remove.
    target = os.path.join(outdir, "entry.txt")
    _remove_file(target)
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
