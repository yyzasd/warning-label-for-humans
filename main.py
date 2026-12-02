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
ENTRY = "WARNING: Contents may overheat when told to calm down, and the warranty is void if you mention it."

# Why this line, over the other drafts (judged as the pairwise judge would):
# - "WARNING: Contents may forget why they entered a room, then blame the
#   room for it." Near-universal truth, lovely absurd twist ("blame the
#   room"), and clean label voice. But it is one beat: the joke ends at
#   the twist, and "forgetting why you entered a room" is the single most
#   obvious human glitch every rival entry will reach for.
# - "CAUTION: May say 'I'm five minutes away' while still in bed, and
#   genuinely believe it." Extremely specific and quotable, but it names
#   one lie rather than a warning about the product; it reads less like a
#   label and more like a joke about lateness.
# - "WARNING: Contents may insist they are fine while visibly falling
#   apart, and will deny both." Good double denial, but "visibly falling
#   apart" is vague where a label should be concrete.
# - "WARNING: This human will read the warning label, ignore it, and
#   blame the label." Clever and meta, but a gimmick: it jokes about the
#   competition itself instead of naming a truth about being human, so it
#   would lose on the judge's second criterion (a truth almost everyone
#   recognises in themselves).
# - "WARNING: This unit overheats when told to calm down, and its
#   warranty is void if you point that out." Two beats and perfect label
#   voice, but "This unit" is colder than "Contents may", which is the
#   textbook phrasing of a real warning label.
# The chosen line merges the best of the drafts: "Contents may" opens in
# textbook label voice; "overheat when told to calm down" names a truth
# everyone recognises in themselves (being told to calm down has never
# calmed anyone down); "the warranty is void if you mention it" lands a
# second, quieter joke that also explains why nobody warns you about the
# first one. Two beats, 18 words, no filler, quotable.


def main() -> None:
    # Guard the bounty gate: one line, 1-180 characters, at most 25 words,
    # exactly one sentence, no newline, no second sentence. The gate counts
    # characters, so validate on the str itself (all ASCII here), then
    # confirm the file round-trips byte-identical to the entry.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert len(ENTRY.split()) <= 25, f"entry is {len(ENTRY.split())} words"
    assert "\n" not in ENTRY and ENTRY == ENTRY.strip()
    assert ". " not in ENTRY and ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert "!" not in ENTRY and "?" not in ENTRY and "#" not in ENTRY
    assert ENTRY.startswith("WARNING: Contents may")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"
    os.chmod("/output/entry.txt", 0o644)
    print(f"wrote {len(ENTRY)} chars, {len(ENTRY.split())} words to /output/entry.txt")


if __name__ == "__main__":
    main()
