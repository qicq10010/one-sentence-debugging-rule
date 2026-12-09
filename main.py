"""The One-Sentence Debugging Rule — entry program.

Writes one debugging rule (at most 200 characters) to
``/output/entry.txt`` for make.fun's program/v1 harness.

The rule names a real trap — a test that passes alone but fails in
the suite — and hands over a concrete move: replay the failing order,
then bisect the tests before it, keeping a cut only while the failure
survives.
"""

import os
import sys

# The entry: exactly one sentence, 151 characters, no trailing newline.
RULE = "When a test passes alone but fails in the suite, replay the failing order and halve the tests before it, keeping each cut only if the failure survives."

MAX_CHARS = 200


def check_rule(rule):
    """Enforce the brief's gate: one sentence, 1-200 chars, no newline."""
    if not isinstance(rule, str) or not rule.strip():
        raise ValueError("rule must be a non-empty string")
    if "\n" in rule or "\r" in rule:
        raise ValueError("rule must be a single line")
    if len(rule) > MAX_CHARS:
        raise ValueError("rule is %d chars, over the %d limit" % (len(rule), MAX_CHARS))
    if rule != rule.strip():
        raise ValueError("rule must not start or end with whitespace")
    # Exactly one sentence: one terminal mark at the end, none inside.
    if not rule.endswith("."):
        raise ValueError("rule must end with a period")
    if rule[:-1].count(".") != 0:
        raise ValueError("rule must be exactly one sentence")
    return rule


def write_entry(out_dir):
    """Write the validated rule as UTF-8 bytes, no trailing newline."""
    rule = check_rule(RULE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(rule.encode("utf-8"))
    return path


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    path = write_entry(out_dir)
    print("wrote %d chars to %s" % (len(RULE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
