"""Write the housecat apology entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Entry for the make.fun bounty "Sincerely Not Sorry: A Housecat's
One-Line Apology" (u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a).

Standard library only: os, sys.
"""

import os
import sys

ENTRY = (
    "Sorry your coffee is all over the keyboard, but the keys were warm, "
    "the cup blocked my sunbeam, and my paws have never once walked "
    "around anything."
)


def main() -> int:
    # Enforce the competition gate here: entry.txt must be UTF-8 text of
    # 1 to 200 characters, not only white space. Fail loudly instead of
    # writing an entry the scorer would reject.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        print(
            "ENTRY fails the gate: %d characters" % len(ENTRY),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
