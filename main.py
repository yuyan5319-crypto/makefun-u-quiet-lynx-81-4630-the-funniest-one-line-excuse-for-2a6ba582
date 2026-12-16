#!/usr/bin/env python3
"""Write one funny excuse for hitting snooze to entry.txt.

The gate is 1-120 UTF-8 characters, one line, not only whitespace.
This entry keeps the excuse to a single sentence well under the cap
and verifies the written file by reading it back before exiting.
"""

import os
import re
import sys

LINE = (
    "I hit snooze because my bed made a stronger case than my "
    "responsibilities, and it brought blankets as evidence."
)


def check(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    sentences = re.findall(r"[.!?](?:\s|$)", line)
    if len(sentences) != 1:
        raise ValueError(f"entry must be one sentence, got {len(sentences)}")


def main() -> int:
    check(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written.rstrip("\n") != LINE:
        raise ValueError("read-back does not match the intended entry")
    check(written.rstrip("\n"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
