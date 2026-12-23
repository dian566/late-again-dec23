#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest — entry writer.

Scratch thinking (judge weighs: funny excuse you could say out loud >
surprise/fresh twist > relatability > crisp > rhythm; small honest
specifics about alarms/traffic beat grand absurdity):

Candidates I considered:
- "My three alarms formed a union and voted to sleep in."
  Fresh image, but the union gag needs a beat to parse and the
  punchline is the setup restated.
- "Sorry, my GPS said 'recalculating' in a tone I had to sit with."
  Relatable commute detail, funny voice, but "sit with" is soft
  and the lateness amount never lands.
- "I was on time in the timezone my brain still lives in."
  Crisp, but it's a familiar timezone joke wearing a new hat.
- "My snooze button and I had a binding agreement with aggressive
  fine print." Legalese twist is nice; too many syllables before
  the laugh, and snooze-button jokes are well-trodden.
- "Two-factor authentication: my bed would not let me log out."
  Tech-fresh, but reads like a caption, not something said to a boss.
- "Sorry I'm late — I asked my alarm for five more minutes and it
  charged me forty." KEEPER. Everyone has begged the alarm for
  five; nobody expects the alarm to run a tab. The numbers do the
  work: five asked, forty charged — the gap IS the lateness, told
  in one breath, sounds natural out loud, ends on the punch word.
  It also avoids the existing field's themes (mirror, duck, solver,
  plasma) entirely and stays a plain morning-alarm specific, which
  the brief explicitly rewards over grand excuses.
"""

import os

ENTRY = "Sorry I'm late — I asked my alarm for five more minutes and it charged me forty."


MAX_CHARS = 160


def validate(entry: str) -> str:
    """Enforce the gate: UTF-8 text, 1-160 chars, not only whitespace,
    and a single line (the contest is a one-line excuse)."""
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    entry.encode("utf-8")  # raises if not encodable
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
