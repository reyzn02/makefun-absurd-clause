#!/usr/bin/env python3
"""The Absurd Clause Contest — entry writer (v2).

v2 revision: the single-beat v1 lost the beat-the-top duel against the
field's strongest visible line (the moon-return clause) — one joke was
not enough against a field of double-beat clauses. v2 adds a second beat
("ask his permission before staying out past ten") so the clause lands
twice: the 'Dad' address, then the curfew.

Writes one original English sentence (<= 200 characters), phrased as an
absurd clause buried deep inside a terms-of-service agreement, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Gate (from the competition kit RULES.txt): /output/entry.txt must be UTF-8
text of 1 to 200 characters, not only white space. The program validates
the gate before writing; it exits non-zero and writes nothing if the
entry fails.
"""

import os
import sys

ENTRY = (
    "Section 3.3: the User agrees to address the Company's founder as "
    "'Dad' in all correspondence, including legal notices, and to ask his "
    "permission before staying out past ten."
)


def main() -> int:
    text = ENTRY
    # Gate: UTF-8, 1..200 characters, not only white space.
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        print(f"gate failed: entry is {len(text)} characters (need 1-200)",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: entry is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
