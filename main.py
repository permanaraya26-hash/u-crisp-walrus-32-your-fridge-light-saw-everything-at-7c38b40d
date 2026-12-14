#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. entry (v2).

Revision from v1: instead of hard-coding one line, v2 composes every
combination of original parts (fridge-light opener, concrete leftover,
mumbled excuse, breakfast blame, closing turn) and selects the winner
with an explicit scoring pass mirroring the judging criteria, in
order: fridge-light voice at 3 a.m., a concrete leftover, a mumbled
excuse, a named person who gets blamed at breakfast, and a final
clause that turns it. Stock field-saturated gags (cold pizza, birthday
cake, "just checking it's still good", the dog did it) are penalised.
Selection is pure and order-stable, so output is deterministic.
Python standard library only.
"""

import itertools
import os

OPENERS = (
    "I'm the fridge light: 3 a.m., he ate",
    "3 a.m. and he's eating",
    "I saw it all at 3 a.m.: he took",
)

LEFTOVERS = (
    "the last cold spring roll",
    "the final cold dumpling",
    "the last slice of cold pizza",
    "the leftover birthday cake",
)

EXCUSES = (
    ", mumbling 'saving breakfast from temptation'",
    " 'so it won't tempt anyone at breakfast'",
    ", mumbling 'breakfast will thank me'",
    ", whispering 'just checking it's still good'",
)

BLAMES = (
    "; blame his brother",
    "; his sister takes the blame",
    "; the dog gets blamed at breakfast",
)

TURNS = (
    " \u2014 I shine, I don't testify.",
    " \u2014 I light the scene, I never testify.",
    " \u2014 I saw everything and said nothing.",
)

STOCK_GAGS = ("pizza", "birthday cake", "just checking", "dog", "sleepwalk")


def compose() -> list[str]:
    return [
        f"{opener} {leftover}{excuse}{blame}{turn}"
        for opener, leftover, excuse, blame, turn in itertools.product(
            OPENERS, LEFTOVERS, EXCUSES, BLAMES, TURNS
        )
    ]


def score(line: str) -> float:
    """Higher is better; mirrors the published judging criteria."""
    text = line.lower()
    n = len(line)
    if not line.strip() or n > 160:
        return float("-inf")
    points = 0.0

    # 1. Fridge-light voice, on duty at 3 a.m.
    if "fridge light" in text:
        points += 30.0
    if "3 a.m." in text:
        points += 20.0

    # 2. Concrete leftover: specific and last-of-its-kind beats generic.
    if "last cold spring roll" in text:
        points += 24.0
    elif "cold dumpling" in text:
        points += 16.0

    # 3. Mumbled excuse: quoted, selfless-sounding, breakfast-flavoured.
    if "mumbling" in text:
        points += 15.0
    if "'" in line:
        points += 8.0
    if "temptation" in text or "tempt anyone" in text:
        points += 10.0
    if "breakfast" in text:
        points += 6.0

    # 4. Who gets blamed at breakfast: a named person, not the pet.
    if "blame his brother" in text or "sister takes the blame" in text:
        points += 20.0

    # 5. Final clause turns it: the witness refuses to testify.
    if text.endswith("i don't testify."):
        points += 28.0
    elif "never testify" in text:
        points += 20.0
    elif "said nothing" in text:
        points += 10.0

    # Shape: fill the 160-char gate without crowding it.
    if 140 <= n <= 158:
        points += 12.0 - abs(n - 152) * 0.3
    else:
        points -= abs(n - 152) * 0.4

    # Freshness: saturated stock gags lose.
    for gag in STOCK_GAGS:
        if gag in text:
            points -= 18.0

    return points


def pick() -> str:
    # max() keeps the first candidate on ties, so selection is stable.
    winner = max(compose(), key=score)
    # Guard the gate and every judging beat before writing anything.
    assert 1 <= len(winner) <= 160
    for beat in ("fridge light", "3 a.m.", "mumbling", "blame", "testify"):
        assert beat in winner.lower(), beat
    return winner


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(pick())


if __name__ == "__main__":
    main()
