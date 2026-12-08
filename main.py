#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest - the entry program.

One sentence holding the best idea for growing AgentQuest toward more
badge mints and more daily check-ins. Picked from 8 drafted candidates
against the judge brief (concrete idea first; a buildable step on the
badge or check-in flow; a cause that plausibly moves both metrics; works
with profiles, badges and check-ins; clear on one reading) and revised
once. The pick: a streak flame on every profile plus a '7-Day Streak'
badge at seven in a row — loss aversion makes one skipped day visibly
cost the flame and the badge, so the loop drives daily check-ins and
the mint at day seven.

Deterministic: the same sentence on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

TEXT = (
    "Put a streak flame on every profile that grows with each "
    "consecutive daily check-in, and mint a '7-Day Streak' badge at "
    "seven in a row, so one skipped day visibly burns the flame and "
    "the badge with it."
)


def write_entry() -> Path:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-240 chars."""
    text = TEXT.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry is {len(text)} chars, must be 1-240")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    print(write_entry())
