"""make.fun entry: Your Alarm Clock's Resignation Letter, In One Line.

Writes the one-line resignation letter to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3, standard library only.
"""

import os
import sys

LINE = "Dear owner: after 2,190 snoozes, 4:47 a.m. alarms you never keep, and one flight you missed anyway, I resign - effective the morning you actually need me."
# 154 characters: the resignation only takes effect on the morning the
# owner actually needs the clock -- the twist lands in the last words.


def main():
    if not 1 <= len(LINE) <= 199:
        print("line length out of gate (1-199): %d" % len(LINE), file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
