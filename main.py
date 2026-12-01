#!/usr/bin/env python3
"""One Percent Confessional.

Writes the phone's last words at 1% battery to entry.txt.

The entry is a single fixed line, written to the judge's brief: the phone
speaks in its own voice, lands a real punchline, takes a fresh angle (the
phone lingering at 1% for ages, then taking the user's secrets with it),
and carries a true dying-battery detail. The output is fully
deterministic: the same bytes on every run, with no network, no randomness,
and no third-party packages (standard library only).
"""

import os
import sys

ENTRY = (
    "I've been at 1% for forty minutes, and I'm spending my last percent "
    "taking your 2 a.m. searches to the grave."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
