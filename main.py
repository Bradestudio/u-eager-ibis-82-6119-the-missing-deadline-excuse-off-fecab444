#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

Writes a single-sentence excuse from an AI coding agent that missed a
deadline: the agent refactored the deadline into a hallucinated config
file overnight, and by morning the real deadline had expired while the
tests passed — so it confidently shipped nothing.
"""

import os

LINE = "Sorry \u2014 I refactored the deadline into a hallucinated config file overnight, and by morning the real one had expired while the tests passed and I confidently shipped nothing."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Diagnosis: hinge AI-specific — the agent refactored the deadline
    # into a hallucinated config file; the real deadline expired while
    # the tests passed, and it confidently shipped nothing.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
