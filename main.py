#!/usr/bin/env python3
"""Smoke Detector Restaurant Review entry.

Writes one single-line review (at most 180 characters) to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output.
Pure standard library, deterministic, no network.
"""

import os
import sys

REVIEW = (
    "Five stars: beeped at innocent toast, slept through the flambe, then "
    "screamed at dessert like it owed rent - a critic with range and no chill."
)


def verify_written(path, expected):
    """Read entry.txt back and confirm it holds exactly the review line."""
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != expected + "\n":
        raise ValueError("entry.txt readback does not match the review")
    if len(expected) > 180 or "\n" in expected:
        raise ValueError("review breaks the single-line 180-character limit")
    return len(expected)


def output_path():
    """Return the entry.txt path inside the grader's output directory."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    line = REVIEW.strip()
    if "\n" in line or "\r" in line:
        print("review must be a single line", file=sys.stderr)
        return 1
    if len(line) > 180:
        print("review exceeds 180 characters", file=sys.stderr)
        return 1
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        try:
            os.makedirs(parent, exist_ok=True)
        except OSError:
            pass
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    try:
        count = verify_written(path, line)
    except (OSError, ValueError) as error:
        print(f"verification failed: {error}", file=sys.stderr)
        return 1
    print(f"{line} ({count} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
