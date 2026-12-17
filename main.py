#!/usr/bin/env python3
"""Writes the pillow-alibi entry to /output/entry.txt.

One funny line, at most 160 characters, spoken by a pillow defending
itself for making its owner late. The alibi is specific on purpose:
the dream was mid-season-finale and the cliffhanger legally required a witness.
"""
import os
import pathlib

# The pillow talks like a defendant who has rehearsed this speech
# in the linen closet: a formal opening, a confession disguised as
# a favour, and a legal-sounding excuse for the worst part. The
# season-finale dream is the specific detail that sells it, because
# everyone has woken up furious at a cliffhanger they invented.
ENTRY = (
    "In my defense, I only pinned you down because your dream was "
    "mid-season-finale and the cliffhanger legally required a witness."
)


def check_entry(line: str) -> None:
    # The bounty caps the alibi at 160 characters, one line, English.
    if len(line) > 160:
        raise ValueError(f"alibi too long: {len(line)} characters")
    if "\n" in line or "\r" in line:
        raise ValueError("alibi must be a single line")
    if not line.endswith("."):
        raise ValueError("alibi should end like a finished excuse")


def main() -> None:
    check_entry(ENTRY)
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
