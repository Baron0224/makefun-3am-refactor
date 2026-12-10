"""makefun-3am-refactor: write one commit-message line to /output/entry.txt.

Deterministic, stdlib only. Writes the entry, reads it back, and asserts
byte-equality plus the competition length gate (UTF-8, 1-160 chars, not
only whitespace). Exits non-zero on any mismatch.
"""

import os
import sys

LINE = (
    "Renamed every variable after my feelings, rewired the database "
    "at 3 a.m., and somehow the codebase has never looked prouder "
    "of itself."
)

ENTRY_PATH = "/output/entry.txt"


def main() -> int:
    data = LINE.encode("utf-8")
    text = data.decode("utf-8")

    if not (1 <= len(text) <= 160):
        print(f"length gate failed: {len(text)} chars", file=sys.stderr)
        return 1
    if not text.strip():
        print("length gate failed: entry is only whitespace", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "wb") as f:
        f.write(data)
    os.chmod(ENTRY_PATH, 0o644)

    with open(ENTRY_PATH, "rb") as f:
        back = f.read()
    if back != data:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {ENTRY_PATH} ({len(text)} chars, {len(text.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
