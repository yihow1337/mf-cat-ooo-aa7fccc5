#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the competition artifact: one cat-authored out-of-office auto-reply.

Deterministic by construction: the line is a module constant, the output
directory is the only thing read from the environment, and nothing is
randomised, timestamped or network-dependent.
"""

import os
import sys

LINE = (
    "The human is away until Sunday and left me in charge of the inbox. "
    "Your request has been approved, denied, and approved again, depending "
    "on which side of the door I was on."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
