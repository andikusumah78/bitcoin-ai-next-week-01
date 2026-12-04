#!/usr/bin/env python3
"""Bitcoin and AI agents next week — a one-line prediction for make.fun.

The bounty asks for one punchy sentence predicting what Bitcoin and AI
agents do in the week ahead, judged on how funny or bold it is. This
program writes that sentence to /output/entry.txt.

The entry is fixed text, so the output is byte-identical on every run:
no randomness, no clock, no network, pure Python 3.13 standard library.

Checks before writing: the text must be a single sentence (exactly one
sentence-ending mark, at the very end), a single line of 1-280
characters, with no leading or trailing whitespace, valid UTF-8. The
writer encodes the validated text, writes the bytes, then reads the
file back and compares, so the bytes on disk are exactly the bytes
that passed the checks.
"""

import os
import sys
from pathlib import Path

ENTRY_LINE = (
    "Next week Bitcoin reclaims $60,000, a thousand "
    "AI agents buy the top within the same second, and "
    "by Friday every one of them is explaining the dip "
    "as a rounding error in its own code."
)

MIN_CHARS = 1
MAX_CHARS = 280
ENTRY_FILENAME = "entry.txt"
SENTENCE_ENDINGS = ".!?"


def count_words(line):
    """Words in the line, split on whitespace."""
    return len(line.split())


def check_sentence(line):
    """Require exactly one sentence: one ending mark, at the very end."""
    if not any(ch.isalpha() for ch in line):
        raise ValueError("line must contain words, not only punctuation")
    endings = sum(line.count(mark) for mark in SENTENCE_ENDINGS)
    if endings != 1:
        raise ValueError(
            "line must be a single sentence, found %d sentence endings"
            % endings)
    if line[-1] not in SENTENCE_ENDINGS:
        raise ValueError("line must end with a sentence-ending mark")
    return line


def check_gate(line):
    """Check the line against the entry gate, then return it unchanged."""
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no line breaks")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError("line is %d chars, gate is %d-%d"
                         % (len(line), MIN_CHARS, MAX_CHARS))
    line.encode("utf-8")
    return check_sentence(line)


def output_dir():
    """Output directory: MAKEFUN_OUTPUT_DIR, or "/output"."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(line, out_dir):
    """Write the line's bytes to entry.txt, then prove the read-back."""
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / ENTRY_FILENAME
    data = line.encode("utf-8")
    path.write_bytes(data)
    if path.read_bytes() != data:
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    if path.stat().st_size != len(data):
        raise ValueError("size mismatch: entry.txt is %d bytes, expected %d"
                         % (path.stat().st_size, len(data)))
    return path


def main():
    """Validate the line, write it, report what was written."""
    line = check_gate(ENTRY_LINE)
    path = write_entry(line, output_dir())
    print("wrote %d chars (%d words) to %s"
          % (len(line), count_words(line), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
