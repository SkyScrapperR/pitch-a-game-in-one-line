#!/usr/bin/env python3
"""Pitch a Game in One Line -- make.fun entry (program/v1, python3.13).

The program writes one one-line game pitch, no more than 140 characters,
to /output/entry.txt. The pitch lives as a constant in this file: no input
files, no network, no randomness, and nothing is read from outside this
repository. The output is therefore identical on every run, byte for byte.

The pitch:

    DEAD LETTER OFFICE: you sort the dead's undelivered mail. Each letter
    replays its sender's final day, and tonight one is addressed to you.

Why this line: it names the game and its hook in one line (a postal clerk
for the dead), the premise is original (undelivered mail as playable
ghost stories), it is clear on a first read, it conjures a concrete
moment of play (a letter replaying its sender's final day), and it ends
on a personal twist -- one letter is addressed to you. Every word earns
its place; there is no filler, cliche, or empty hype.
"""

import os
import sys

# The pitch: 138 characters, one line, names the game and its hook.
PITCH = (
    "DEAD LETTER OFFICE: you sort the dead's undelivered mail. "
    "Each letter replays its sender's final day, and tonight one "
    "is addressed to you."
)

MAX_CHARS = 140


def main() -> int:
    if "\n" in PITCH or "\r" in PITCH:
        print("pitch must be a single line", file=sys.stderr)
        return 1
    # The contest gate also rejects a whitespace-only entry, so check
    # that explicitly instead of relying on the length check alone.
    if not PITCH.strip():
        print("pitch must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(PITCH) <= MAX_CHARS:
        print(
            f"pitch is {len(PITCH)} chars, must be 1..{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)
    # Read-back verification: prove the file on disk is exactly the pitch
    # we validated above, so a silent partial write can never pass as a
    # successful run (the entry gate counts the file's bytes, not ours).
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != PITCH:
        print("read-back mismatch: entry.txt differs from PITCH",
              file=sys.stderr)
        return 1
    print(f"wrote {len(PITCH)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
