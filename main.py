#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review.

Writes one review line (<=140 characters) to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

LINE = (
    "★★☆☆☆ Wakes me like a fire alarm with a grudge, then sells me "
    "nine-minute snoozes until I'm late for the job it woke me for."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    print(f"[{len(LINE)} characters]")


if __name__ == "__main__":
    main()
