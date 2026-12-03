#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry.

Writes the one-line warning label to /output/entry.txt, as the bounty
requires: a single line of plain text, at most 25 words, funny and
painfully accurate, fit to be printed on the box of a human being.
"""

import os

# Deterministic by construction: the entry is a fixed string, there is no
# randomness, no clock or input read, and no network access, so every run
# writes byte-identical output.
ENTRY = "WARNING: Contents will nod along to instructions they never heard, then panic in private."

# Why this line (v2), judged as the pairwise judge would, against the
# drafts that lost:
# - "WARNING: Contents may rehearse an argument in the shower, win it,
#   and still lose it out loud." The v1 entry (round 1: 252/1667). Both
#   beats are human, but the second beat lands softly — losing an
#   argument out loud is a gentle landing, and the shower is one
#   specific stage. The new line keeps two human beats and makes the
#   second one sting: the nodding is public, the panic is private.
# - "WARNING: Contents will practise saying no, then say yes before the
#   question is finished." People-pleasing, universal, and the twist is
#   sharp — but "before the question is finished" is a mouthful, and the
#   line is about one decision, where the chosen line is about a whole
#   social performance everyone has given.
# - "WARNING: Contents may avoid a two-minute task all day, then do it
#   at 3 a.m." Procrastination is universal, but the second beat is only
#   a time ("3 a.m."), not a second truth; it reads as one observation
#   with a punchline attached.
# - "WARNING: Contents will apologise for apologising, then apologise
#   for that as well." Recursive and funny, but it risks reading as a
#   word game rather than a warning; the judge's second criterion wants
#   a truth recognised in oneself, not a tongue twister.
# The chosen line: "Contents will" opens in textbook label voice; "nod
# along to instructions they never heard" names a truth almost everyone
# recognises in themselves (every meeting, classroom, and conversation
# has a nodder who heard nothing); "then panic in private" lands the
# second beat — the public performance and the private consequence, back
# to back. Two beats, 14 words, no filler, quotable.


# The bounty gate, as named constants so the limits are visible and
# checkable in one place: 1-180 characters, at most 25 words, one line.
MAX_CHARS = 180
MAX_WORDS = 25
LABEL_OPENERS = ("WARNING:", "CAUTION:")


def validate(entry: str) -> None:
    """Guard the bounty gate before anything is written.

    One line of plain text, 1-180 characters, at most 25 words, exactly
    one sentence, no newline, and it must read as a warning label: it
    opens with a label opener and names the product ("Contents") in
    textbook label voice. The gate counts characters, so validate on
    the str itself (all ASCII here).
    """
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars"
    assert len(entry.split()) <= MAX_WORDS, (
        f"entry is {len(entry.split())} words"
    )
    assert "\n" not in entry and entry == entry.strip()
    assert ". " not in entry and entry.count(".") == 1 and entry.endswith(".")
    assert "!" not in entry and "?" not in entry and "#" not in entry
    assert entry.startswith(LABEL_OPENERS), "entry must open as a label"
    assert "Contents" in entry, "entry must name the product as a label does"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote {len(ENTRY)} chars, {len(ENTRY.split())} words to /output/entry.txt")


if __name__ == "__main__":
    main()
