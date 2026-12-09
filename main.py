#!/usr/bin/env python3
"""Write the one-line entry for Four Words, One Room.

The line is built to the judge's brief: one sentence of context that
makes the room visible (who was there, what had just happened, what
the speaker wanted), then direct speech whose regret is legible from
the words themselves -- the speaker admits doing the homework, then
backtracks mid-sentence. It sounds said, not written: a cut-off
clause, a "wait", and a repeated correction.
"""

import os

CONTEXT = "My son's teacher asked why his homework was always late."
SPEECH = "'Because I only get to it after\u2014wait, he does. He does it.'"
ENTRY = CONTEXT + " " + SPEECH


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
