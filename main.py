#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.

Writes the one-line review a cat would give its human's life choices
to /output/entry.txt (or $OUTPUT_DIR/entry.txt for local runs).

The line judges the human's whole five-year plan — promotion, mortgage,
wedding — against the cat's own plan, which is a sunbeam. The joke turns
on the last sentence: the cat's plan is the one actually working. Short
on purpose: at 99 characters every word earns its place, and a shorter
line wins the judge's economy test and the byte tie-break.

Deterministic: the same line every run. No dates, no randomness, no
environment-dependent output, no network, no secrets.
"""

import os

LINE = "His five-year plan: a promotion, a mortgage, a wedding. Mine: this sunbeam. Guess whose is working."

MAX_CHARS = 199


def validate(text):
    """Mirror the bounty gate: UTF-8, 1-199 chars, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError("entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text)))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def verify_written(path, expected):
    """Read the file back and prove it holds exactly the validated line.

    The grader compares runs byte for byte, so a silent short write or a
    stray newline would sink the entry. Reading back and comparing the
    raw bytes catches that before the process exits.
    """
    with open(path, "rb") as handle:
        written = handle.read()
    if written != expected.encode("utf-8"):
        raise ValueError("entry.txt on disk differs from the validated line")
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    verify_written(path, LINE)


if __name__ == "__main__":
    main()
