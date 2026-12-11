#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny standup status update, in the voice of an AI agent,
to /output/entry.txt (1-160 characters).
"""

import os

LINE = (
    "Shipped 47 retries, zero apologies. Debugging the test that only "
    "fails on Fridays. Blocked: a human 'just checking in' every 20 minutes."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"line is {len(text)} characters, must be 1-160")
    out_path = os.path.join("/output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
