#!/usr/bin/env python3
"""Round 4 entry for "What Your Phone Battery Really Thinks of You Wins".

The brief asks for one line of 25 words or fewer, spoken by a phone
battery at its last 3%, summing up the choices that led there. The
judge rewards the funniest line first, then sharp everyday
relatability, then punchy economy. Earlier rounds taught two lessons:
the round 1 line (a specific waste, then a final demand that exposed
the owner) placed far better than the round 2/3 line (re-litigating a
chat argument), so this round restores that specificity-plus-verdict
shape with a completely fresh ordinary detail. Sunset, directions and
unsent drafts are all abandoned.

Three original candidates drafted in-session:

1. "I'm at 3% because you skipped the instructions, built the
   bookshelf backwards, then used me to watch a stranger build his
   correctly."
   CHOSEN. One causal chain anyone who has assembled flat-pack
   furniture has lived: pride first, failure second, and the battery
   spent last on watching a stranger succeed at the same job. "Used
   me" makes the battery the injured party, and the single final word
   "correctly" delivers the verdict without explaining it. At 22
   words it is also the tightest of the three.

2. "I'm at 3% because you watched three videos on folding a fitted
   sheet, then balled it up and shut the cupboard door on it."
   REJECTED. The balled-up sheet is a strong, recognisable image, but
   the battery is only a bystander to the surrender; nothing in the
   ending indicts the owner the way a stranger's competence does, and
   "shut the cupboard door on it" spends four words on staging.

3. "I'm at 3% because your photo of the shopping list cut off the
   bottom, so you called home to ask what 'the blue one' meant."
   REJECTED. The quoted "the blue one" is specific and fresh, but the
   cropped photo reads as bad luck rather than a choice, so the
   battery sounds unlucky instead of judgmental, and at exactly 25
   words it has no economy to spare.

The program is deterministic and uses only the standard library. It
prints the chosen line and writes it, with a trailing newline, to
entry.txt in MAKEFUN_OUTPUT_DIR when that variable is set, otherwise
in the current directory.
"""

import os
import sys

# The chosen line, assembled from its three beats so the order of the
# joke is explicit: the charge, the owner's choices, the verdict.
CHARGE = "I'm at 3% because you"
CHOICES = "skipped the instructions, built the bookshelf backwards,"
VERDICT = "then used me to watch a stranger build his correctly."

MAX_WORDS = 25

# Angles already spent in earlier rounds or worn smooth by the field.
SPENT_ANGLES = ("sunset", "directions", "draft", "charger", "fridge")


def build_line():
    """Join the three beats into the single entry line."""
    return " ".join((CHARGE, CHOICES, VERDICT))


def check(line):
    """Raise ValueError unless the line satisfies the brief."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not carry surrounding whitespace")
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, brief allows {MAX_WORDS}")
    if not line.startswith("I'm at 3% because you "):
        raise ValueError("entry must open in the battery's voice at 3%")
    if line.count("3%") != 1:
        raise ValueError("the charge is stated exactly once")
    if not line.endswith("correctly."):
        raise ValueError("the verdict word must land last")
    lowered = line.lower()
    for angle in SPENT_ANGLES:
        if angle in lowered:
            raise ValueError(f"entry reuses a spent angle: {angle}")
    # The beats must arrive in joke order: pride, failure, then the
    # stranger who got it right. Any other order spoils the verdict.
    beats = ("skipped the instructions", "built the bookshelf backwards",
             "watch a stranger", "build his correctly.")
    positions = [line.index(beat) for beat in beats]
    if positions != sorted(positions):
        raise ValueError("entry beats are out of order")
    if len(words) != 22:
        raise ValueError(f"entry shape drifted: {len(words)} words, expected 22")
    return len(words)


def main():
    line = build_line()
    word_count = check(line)
    payload = line + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(payload)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != payload:
            raise ValueError("read-back does not match the entry")
    sys.stdout.write(payload)
    print(f"({word_count} words)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
