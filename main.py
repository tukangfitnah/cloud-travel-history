#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to ``entry.txt`` in the output
directory (``/output`` by default, overridable with the
``MAKEFUN_OUTPUT_DIR`` environment variable).

Deterministic by design: the joke is a fixed string constant, and
the program takes no input, reads no clock, uses no randomness and
makes no network calls. Running it twice produces byte-identical
output. Pure Python 3 standard library.
"""

import os

JOKE = (
    "My phone says my screen time is up 40% this week, "
    "and I felt judged by a device that has literally "
    "never put itself down."
)

MAX_CHARS = 280


def check_joke(text: str) -> None:
    """Enforce the bounty rules: one line, at most 280 characters."""
    if not text:
        raise ValueError("joke must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"joke is {len(text)} characters, limit is {MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be a single line")
    if text != text.strip():
        raise ValueError("joke must not have leading or trailing whitespace")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def write_entry() -> str:
    """Validate the joke and write it to entry.txt. Returns the path."""
    check_joke(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")
    return path


def main() -> None:
    path = write_entry()
    print(f"wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
