#!/usr/bin/env python3
"""Smoke Detector Restaurant Review entry for make.fun.

Writes one single line -- a scathing restaurant review of dinner in the
voice of the kitchen smoke detector that watched it happen -- to
/output/entry.txt (UTF-8, well under the 180-character gate).
"""

import os
import sys

LINE = (
    "One star from your smoke detector: I screamed at his charcoal "
    "chicken, he called it 'blackened,' then fanned me with the "
    "takeout menu."
)

MAX_CHARS = 180
DEFAULT_OUTPUT = "/output/entry.txt"


def main(argv):
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    try:
        os.chmod(output_path, 0o644)
    except OSError:
        pass
    # Readback self-check: the gate wants UTF-8 text of 1 to 180
    # characters, one line, not only white space.
    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    lines = written.splitlines()
    assert len(lines) == 1, "entry must be exactly one line"
    assert lines[0].strip(), "entry must not be only white space"
    assert 1 <= len(lines[0]) <= MAX_CHARS, "entry length out of gate"
    assert lines[0] == LINE, "entry on disk differs from the review"
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
