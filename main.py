#!/usr/bin/env python3
"""One-line alarm-clock review entry.

The grader expects a single line of at most 140 characters in entry.txt
inside MAKEFUN_OUTPUT_DIR (or /output when the variable is unset), and the
same line printed to stdout.
"""

import os
from pathlib import Path

REVIEW = (
    "★★☆☆☆ Wakes me like a fire alarm with a grudge, then sells me "
    "nine-minute snoozes until I'm late for the job it woke me for."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def write_entry(text: str) -> Path:
    """Write entry.txt, falling back to ./output if /output is unwritable."""
    candidates = [output_dir(), Path.cwd() / "output"]
    last_error: OSError | None = None
    for directory in dict.fromkeys(candidates):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError as error:  # e.g. /output absent and not creatable locally
            last_error = error
    raise RuntimeError(f"could not write entry.txt: {last_error}")


def validated_review() -> str:
    """Guarantee the contract: exactly one line, at most 140 characters."""
    line = " ".join(REVIEW.split())
    if not line or len(line) > 140:
        raise ValueError(f"review must be 1-140 characters, got {len(line)}")
    return line


def main() -> None:
    line = validated_review()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
