#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes a single deadpan status line to /output/entry.txt (falling back to
./entry.txt when /output is not available). Standard library only, no network.
"""

import os

ENTRY = (
    "Day three: the five-minute task is 94% done; the subagent I spawned "
    "to investigate is 94% done, has spawned its own, and filed for "
    "overtime; ETA five minutes."
)


def main() -> None:
    text = ENTRY + "\n"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, limit is 160"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)

    print(ENTRY)
    print(f"{len(text)} characters including trailing newline (limit 160) -> {out_path}")


if __name__ == "__main__":
    main()
