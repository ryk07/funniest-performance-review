#!/usr/bin/env python3
"""One-line performance review entry for make.fun's
"Funniest One-Line Performance Review" bounty.

Writes a single original one-line performance review (138 characters)
to /output/entry.txt. Python 3, stdlib only. The output path is the
absolute path the bounty mandates, so nothing is resolved from the
working directory and the program behaves the same from anywhere.
"""

import os

REVIEW = (
    "Brilliant strategist: gave me his whole job, took the credit, "
    "then asked me to write this review. "
    "Rating: 5/5 - would be managed by again."
)


def main():
    if not 1 <= len(REVIEW) <= 140:
        raise ValueError(f"review must be 1-140 characters, got {len(REVIEW)}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(f"Wrote {len(REVIEW)} characters to {path}")


if __name__ == "__main__":
    main()
