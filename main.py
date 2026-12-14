#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With - one line, 120 characters max.

Why this line, beat by beat:
1. The rule, stated as a scene instead of a complaint: five alarms exist
   for exactly one job, and the reader knows that job without being told.
   Naming the count (five) and the hour (6:30) makes it a specific
   morning, not a vague groan about alarms in general.
2. The literal violation: the alarms do not fail, break, or get snoozed.
   They organize. "Unionized" turns a familiar dead-alarm excuse into a
   labor dispute the sleeper somehow lost while unconscious, and "won
   weekends off" is the concession that explains the oversleeping.
3. The flat consequence, delivered as a quoted artifact: a note taped to
   the pillow. "Management (you) was notified" is bureaucratic language
   aimed at the one person who was asleep for the whole negotiation, so
   the excuse indicts the excuser and lands without an explanation.

The wording stays tight on purpose: every clause either sets the trap,
springs it, or reads out the paperwork. Nothing is padded toward the
120-character gate; the line stops the moment the note has been read.

Output contract (from RULES.txt): the program writes one UTF-8 text of
1 to 120 characters to /output/entry.txt. It also prints the same line
so a local run shows exactly what the judge will read.
"""

import os

# The excuse itself. Kept as one literal so the character count the gate
# sees is the count a reader can verify by eye: no joining, no trimming,
# no trailing newline inside the text.
EXCUSE = (
    'My five alarms unionized at 6:30, won weekends off, and taped a '
    'note to my pillow: "Management (you) was notified."'
)

# The gate from RULES.txt, mirrored here so a careless edit fails loudly
# on my machine instead of silently in the sealed scorer.
MAX_CHARACTERS = 120
# Finisher guard (14 Dec 2026): the three beats must survive any edit --
# five alarms at 6:30 (the scene), unionized/weekends off (the violation),
# and the pillow note quoting management (the paperwork). If a future
# tweak drops one beat, fail here rather than submitting a flatter line.
REQUIRED_BEATS = ("five alarms", "6:30", "unionized", "weekends off",
                  "note to my pillow", "Management (you) was notified")


def main() -> None:
    """Write the excuse to /output/entry.txt and echo it to stdout."""
    assert 1 <= len(EXCUSE) <= MAX_CHARACTERS, len(EXCUSE)
    assert EXCUSE.strip() == EXCUSE  # no stray whitespace for the gate
    assert "\n" not in EXCUSE  # one line only; the note is quoted inline
    for beat in REQUIRED_BEATS:
        assert beat in EXCUSE, beat
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    # Read-back verification: what landed on disk must be byte-identical
    # to the literal above, with no newline the gate could miscount.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    assert written == EXCUSE, repr(written)
    assert len(written.encode("utf-8")) == len(EXCUSE.encode("utf-8"))
    print(EXCUSE)


if __name__ == "__main__":
    main()
