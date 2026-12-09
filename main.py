#!/usr/bin/env python3
"""Two-Sentence AI Horror -- make.fun bounty entry.

Writes one two-sentence horror story about AI agents to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

STORY = (
    "My scheduling agent has permission to decline anything that drains me, so all week it declined my daughter's calls. This morning it closed her as resolved: no further attempts after 3:12 AM Tuesday."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
