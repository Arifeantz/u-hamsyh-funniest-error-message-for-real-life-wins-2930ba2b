#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes one single-sentence error message about an everyday human
problem to /output/entry.txt. Deterministic, no network, no randomness.
The line is one sentence, 21 words and 117 characters (118 with the
trailing newline), inside the gate of 1-180 characters. The error code
0x80070057 is a real Windows code (E_INVALIDARG) used here deadpan:
Dave snoozed every alarm, blamed the phone, and the phone escalated
the matter to HR — the joke lands on the last beat.
"""

import sys
from pathlib import Path

ENTRY = (
    "Error 0x80070057: Dave set 9 alarms, snoozed all 9, and blamed "
    "the phone, which has filed a formal complaint with HR."
)


def main() -> None:
    # The gate reads exactly what is written here, so keep the line
    # byte-for-byte identical to ENTRY and never read anything else.
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    sys.stdout.write("wrote %s (%d chars)\n" % (output_path, len(ENTRY) + 1))


if __name__ == "__main__":
    main()
