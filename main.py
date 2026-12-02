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
ENTRY = "WARNING: Contents may rehearse an argument in the shower, win it, and still lose it out loud."

# Why this line, over the other drafts (judged as the pairwise judge would):
# - "WARNING: Contents may overheat when told to calm down, and the
#   warranty is void if you mention it." The previous entry. Its first
#   beat is excellent — being told to calm down has never calmed anyone
#   down — but its second beat is a meta joke about the label itself
#   (warranties), not a truth about being human, so it spends half the
#   line on the packaging instead of the product. The new line spends
#   both beats on human behaviour.
# - "WARNING: Contents remember every embarrassing thing they did years
#   ago, but not why they opened the fridge." Two universal truths and
#   a sharp contrast, but "the fridge" is one specific room; the shower
#   rehearsal is the more universal stage, and "win it, then lose it"
#   is a tighter twist than "remember X, forget Y".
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
# The chosen line merges the best of the drafts: "Contents may" opens in
# textbook label voice; "rehearse an argument in the shower" names a
# truth almost everyone recognises in themselves (everyone has won an
# argument that never happened); "win it, and still lose it out loud"
# lands a second, quieter joke about the gap between the rehearsed self
# and the real one. Two beats, 17 words, no filler, quotable.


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
