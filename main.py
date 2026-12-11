#!/usr/bin/env python3
"""Write the one-line excuse entry."""

import os
from pathlib import Path

ENTRY = (
    "It works on my machine \u2014 I forgot the fix was a file I never "
    "committed, and found out live at 9:03 with the client watching "
    "checkout spin forever."
)


def validate(entry: str) -> None:
    """Enforce the competition's single-line and length rules."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    # The 200-character limit includes the trailing newline written to disk.
    if len(entry) + 1 > 200:
        raise ValueError("entry exceeds 200 characters including newline")


def output_path() -> Path:
    """Return entry.txt inside $MAKEFUN_OUTPUT_DIR, else the cwd."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(output_dir) if output_dir else Path.cwd()
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.write_text(ENTRY + "\n", encoding="utf-8", newline="\n")

    # Read back what was written so a truncated or altered file fails loudly.
    written = path.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise RuntimeError("entry.txt read-back does not match the entry")
    validate(written.rstrip("\n"))
    if len(written) > 200:
        raise RuntimeError("entry.txt exceeds 200 characters including newline")

    print(ENTRY)


if __name__ == "__main__":
    main()
