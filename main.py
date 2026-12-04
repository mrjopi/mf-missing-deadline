#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes one sentence (the excuse an AI coding agent gives for missing
a deadline) to /output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set. Deterministic: the same bytes every run.
"""

import os

ENTRY = "My context window didn't run out \u2014 I evicted the deadline to make room for the apology."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    # newline="" keeps the bytes exact on every platform: no translation
    # of the entry text is ever applied.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
