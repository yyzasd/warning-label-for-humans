#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun entry (v3).

Builds the one-line warning label that should come printed on the box
of a human being and writes it to /output/entry.txt, exactly as the
bounty requires: a single line of plain text, at most 25 words, funny
and painfully accurate.

The entry is a fixed string. There is no randomness, no clock, no
input file and no network access anywhere in this program, so every
run produces byte-identical output.
"""

import os

ENTRY = "WARNING: Contents may say 'I'm five minutes away' while still sitting on the couch."

# The gate, written out where it can be checked at a glance: the sealed
# scorer only accepts UTF-8 text of 1 to 180 characters, and the brief
# caps the line at 25 words. The line must also read as a warning
# label, so it opens with the label word and names the product.
MAX_CHARS = 180
MAX_WORDS = 25


def check(entry):
    """Refuse to write anything that would fail the bounty gate."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry is %d chars, gate is 1-%d" % (len(entry), MAX_CHARS))
    words = entry.split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry is %d words, gate is %d" % (len(words), MAX_WORDS))
    if entry != entry.strip() or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one clean line")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    if any(mark in entry for mark in ("!", "?", "#")):
        raise ValueError("entry must be plain text, no exclamation, question or hash")
    if not entry.startswith("WARNING:"):
        raise ValueError("entry must open as a warning label")
    if "Contents" not in entry:
        raise ValueError("entry must name the product, as a label does")


def main():
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("entry.txt does not match ENTRY")
    os.chmod("/output/entry.txt", 0o644)
    print("wrote %d chars, %d words to /output/entry.txt" % (len(ENTRY), len(ENTRY.split())))


if __name__ == "__main__":
    main()

# Why this line (v3), and why it is not v1 or v2 with new paint:
#
# v1 — "WARNING: Contents may rehearse an argument in the shower, win
# it, and still lose it out loud." Round 1: 252/1667. Its strength was
# the shape: a specific scene, two human beats, and a twist where the
# second beat undercuts the first. v3 keeps that shape and changes
# everything else: the scene, the flaw, and the twist.
#
# v2 — "WARNING: Contents will nod along to instructions they never
# heard, then panic in private." Round 2: 1314/2453, a big drop. The
# nodding is public and the panic is private, but the line asks the
# reader to picture a meeting; the second beat is a mood, not a
# punchline. v3 drops the meeting-room framing entirely.
#
# The new line, judged against the brief's criteria in order:
# 1. Label voice: "WARNING: Contents may say..." is textbook label
#    phrasing, and the whole thing is one plain sentence.
# 2. Universal truth: almost everyone has said "I'm five minutes
#    away" while nowhere near leaving — it is a lie people recognise
#    in themselves the moment they read it, not one they have to be
#    told about.
# 3. Wit through understatement: the twist is not a louder claim but
#    a quieter one — "while still sitting on the couch". The boast
#    and the posture sit in the same sentence, and the couch does
#    all the work. No shock, no cruelty, just the gap between what
#    people say and where they are.
# 4. Limits: 83 characters, 14 words, one line, plain text.
# 5. Quotable: "I'm five minutes away" is already a phrase people
#    repeat to friends; the line just adds the part everyone leaves
#    out.
#
# Drafts that lost to this one:
# - "WARNING: Contents will check the time, forget it instantly, and
#   check it again." Universal and looping, but the twist is a repeat
#   of the first beat rather than a reveal; it reads as an observation
#   with no second truth.
# - "WARNING: Contents will wave at a stranger they mistook for a
#   friend, then commit to the wave." Funny image, sharp second beat,
#   but waving at strangers is a rarer embarrassment than lying
#   about arrival time, so it scores lower on the brief's second
#   criterion — a truth almost everyone recognises in themselves.
# - "WARNING: Contents may open the fridge, forget why, and eat
#   standing up instead." Relatable, but the third beat is a shrug
#   rather than a twist; the line ends on a habit, not a reveal.
