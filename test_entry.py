"""Tests for the debugging-rule entry program.

Runs main.py twice into two isolated output directories and checks
that both runs produce byte-identical output matching the sentence,
with no trailing newline and no extra files.
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = HERE / "main.py"

EXPECTED = "Reproduce the bug first, then change one thing at a time and predict the result before each run, so a wrong prediction points at the broken assumption instead of the code."


def run_once(out_dir):
    env = dict(os.environ)
    env["ENTRY_OUTPUT_DIR"] = str(out_dir)
    proc = subprocess.run(
        [sys.executable, str(MAIN)],
        env=env,
        cwd=str(HERE),
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, "main.py failed: %s" % proc.stderr
    files = list(Path(out_dir).iterdir())
    assert files == [Path(out_dir) / "entry.txt"], "unexpected files: %s" % files
    return (Path(out_dir) / "entry.txt").read_bytes()


def test_two_runs_identical():
    with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
        data_a = run_once(first)
        data_b = run_once(second)
        assert data_a == data_b, "runs differ: %r vs %r" % (data_a, data_b)
        assert data_a == EXPECTED.encode("utf-8"), "output != sentence"
        assert not data_a.endswith(b"\n"), "trailing newline found"
        text = data_a.decode("utf-8")
        assert 1 <= len(text) <= 200, "length %d outside 1-200" % len(text)
        assert text.count(".") == 1, "entry must be exactly one sentence"
    print("PASS: two runs, %d chars each, byte-identical" % len(EXPECTED))


if __name__ == "__main__":
    test_two_runs_identical()
