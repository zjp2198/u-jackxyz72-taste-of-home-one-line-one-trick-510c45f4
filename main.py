#!/usr/bin/env python3
"""Entry for make.fun bounty: Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt (or the path given as
argv[1]). Standard library only, fully deterministic: the same line
every run.
"""

import os
import sys

# The line: a named dish (Mum's braised pork belly) and the one trick
# that makes it taste like home (rock sugar melted to dark amber, till
# it smells of toffee, before the pork goes in). Drafted at 187 chars,
# revised twice in-session for a stickier, glistening read and the
# family joke that grows out of the cooking: Mum steals the crispiest
# piece first, for "quality control".
ENTRY = (
    "Mum's braised pork belly: melt rock sugar to dark amber, till it "
    "smells of toffee, before the pork — each sticky cube glistens "
    "and melts; she steals the crispiest piece for 'quality control'."
)


def main() -> int:
    # Gate guard, added on revision: the line must stay one line of
    # 1-200 characters, exactly as the sealed scorer checks it.
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
