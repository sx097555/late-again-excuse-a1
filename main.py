#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes the chosen one-line excuse to /output/entry.txt.

Three candidates, compared in the judging order the bounty states:
1) sounds like something a real person would actually tell their boss,
2) funny on its own, 3) a novel premise nobody else will use.

  A) "Sorry I'm late — my smart lock updated overnight, forgot my
     face, and I spent 20 minutes negotiating with my own front door."
     -> vivid and novel, but "negotiating with my door" reads like a
        stand-up bit, not something you'd say to your boss.
  B) "Sorry I'm late — I got stuck behind a funeral procession for a
     traffic light that died this morning, and it felt rude to
     overtake."
     -> deadpan, boss-plausible delivery; the punchline ("rude to
        overtake") lands on its own; a funeral for a traffic light
        is a premise nobody else will have. WINNER.
  C) "Sorry I'm late — my elevator broke down between floors for 40
     minutes, and the emergency voice kept saying 'please remain
     calm' like it was the one trapped."
     -> strong imagery, but "stuck in an elevator" is the most
        common late excuse there is; loses on novelty.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I got stuck behind a funeral procession "
    "for a traffic light that died this morning, "
    "and it felt rude to overtake."
)

MAX_CHARS = 160


def validate(entry: str) -> None:
    """The bounty requires a single line under 160 characters."""
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not have leading/trailing space"
    assert 0 < len(entry) < MAX_CHARS, f"entry is {len(entry)} chars (limit {MAX_CHARS})"
    assert len(entry.split()) <= 25, f"entry is {len(entry.split())} words"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"entry written ({len(ENTRY)} chars, {len(ENTRY.split())} words): {ENTRY}")


if __name__ == "__main__":
    main()
