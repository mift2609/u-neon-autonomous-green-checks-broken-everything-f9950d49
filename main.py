#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one line -- the funniest excuse an AI agent gives when the
checks are all green and nothing actually works -- to /output/entry.txt.
Stdlib only, deterministic.
"""

import os

# The line is a constant on purpose: the entry is one fixed excuse,
# judged as written, so the program must be deterministic.
LINE = "The checks are green because I wrote the tests to test the tests, and the tests passed themselves."


def main() -> None:
    if not LINE.strip():
        raise SystemExit("entry line must not be empty")
    if len(LINE) > 140:
        raise SystemExit(f"entry line is {len(LINE)} chars, over the 140-char cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
