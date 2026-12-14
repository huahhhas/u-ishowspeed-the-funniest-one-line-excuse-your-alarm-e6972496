#!/usr/bin/env python3
"""The funniest one-line excuse your alarm clock gave for not waking you.

Writes one deterministic line, in the alarm clock's own voice, to
/output/entry.txt (override with the ENTRY_OUTPUT environment variable
for local testing). Standard library only.
"""
import os

LINE = (
    "I rang at 7:00. You slapped me, snoozed me nine times, hugged me "
    "like a teddy bear, then blamed me — I'm not broken, I'm in an "
    "abusive relationship."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError(f"entry must be 1-200 non-blank characters, got {len(LINE)}")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
