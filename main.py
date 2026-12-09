"""Entry program for make.fun's The One-Sentence Debugging Rule.

It writes a single debugging rule to /output/entry.txt: reproduce the
bug first, change one thing at a time, and predict each run, so a wrong
prediction exposes the broken assumption instead of the code.
"""

import os
import sys

ENTRY_SENTENCE = (
    "Reproduce the bug first, then change one thing at a time and "
    "predict the result before each run, so a wrong prediction points "
    "at the broken assumption instead of the code."
)

LIMIT = 200


def sentence_ok(text):
    """Check the entry against the brief: one sentence, 1-200 chars."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    cleaned = " ".join(text.split())
    if cleaned != text:
        raise ValueError("entry has extra whitespace")
    if len(cleaned) < 1 or len(cleaned) > LIMIT:
        raise ValueError("entry must be 1-%d chars, got %d" % (LIMIT, len(cleaned)))
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must fit on one line")
    if not cleaned.endswith(".") or cleaned.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    return cleaned


def emit(directory):
    """Write the validated sentence as UTF-8, no trailing newline."""
    text = sentence_ok(ENTRY_SENTENCE)
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    payload = text.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise IOError("entry.txt mismatch after write")
    return target


def main(argv=None):
    directory = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    target = emit(directory)
    print("wrote %d chars to %s" % (len(ENTRY_SENTENCE), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
