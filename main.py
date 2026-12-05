#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call — make.fun entry (program/v1).

Writes one bold, checkable prediction about Bitcoin and AI in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The entry (120 characters, 124 bytes):

    By 31 Dec 2027, AI agents hold 2,000,000 Bitcoin — twice Satoshi's
    stash — and Bitcoin closes the year above $1,000,000.

Why this pick: the field is flooded with "$250,000 / $300,000 by 31 Dec"
lines and "AI agents hold 1% / 1 million BTC" lines, so this one takes a
bolder threshold on both halves at once. The price call is $1,000,000 —
four times the crowd's $250,000 — and the AI call is 2,000,000 BTC held
by agents, twice Satoshi's roughly 1,000,000-coin stash, a concrete
comparison a reader in 2027 can check against on-chain holdings and the
year-end close. Bitcoin, AI and 2027 are all named, the claim is
falsifiable on two numbers at once, and the line stays tight enough to
say in one breath.

Standard library only. No network, no input files, fully deterministic.
"""

import os
import sys

# The entry: one line, 120 characters, no trailing newline in the file
# (the gate counts the text itself, 1-180 characters).
ENTRY = (
    "By 31 Dec 2027, AI agents hold 2,000,000 Bitcoin \u2014 twice "
    "Satoshi's stash \u2014 and Bitcoin closes the year above $1,000,000."
)

# Gate from RULES.txt: UTF-8 text, 1 to 180 characters, not only
# whitespace; exactly one line.
MAX_CHARS = 180


def validate(entry):
    """Check the entry against the gate; raise ValueError on failure."""
    if not isinstance(entry, str):
        raise ValueError("entry must be text")
    if not (1 <= len(entry) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(entry))
        )
    if entry.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    entry.encode("utf-8")  # must be valid UTF-8
    # Judge criterion 1: the line must name Bitcoin, AI and 2027 together.
    for anchor in ("Bitcoin", "AI", "2027"):
        if anchor not in entry:
            raise ValueError("entry must name Bitcoin, AI and 2027")


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Verify the bytes written are exactly the entry.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("entry.txt does not match ENTRY")
    print("wrote %s (%d characters, %d bytes)" % (path, len(ENTRY), len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
