#!/usr/bin/env python3
"""Write the one-sentence debugging rule to /output/entry.txt.

The entry is a single fixed sentence: it names the silent-failure trap
(a step that reports success while doing nothing) and hands over the
concrete move — verify the side effect the step was supposed to cause,
not the status it returned.
"""

import os

RULE = (
    "A failure that returns success is the most expensive bug: verify "
    "the side effect the step was supposed to cause, not its status code."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
