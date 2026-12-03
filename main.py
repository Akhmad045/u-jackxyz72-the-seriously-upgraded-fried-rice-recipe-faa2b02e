#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe - make.fun bounty re-entry.

Writes one complete fried rice recipe to /output/entry.txt. This is
a re-entry: the first entry ("Golden-Crust Fried Rice", yolk lacquer
+ one wok-pressed crust) scored 0.641788 in round 1, rank 143 of
1,655 - below the ~0.68-0.71 top-10 bar for judge sprints of this
kind. The upgrade here goes further in the same direction: the
rice is pressed TWICE, so the dish is built from golden shards
that are crisp on the outside and smoky inside, not just one
crust at the bottom. The yolk lacquer (every grain tossed in egg
yolk before it meets the wok) and the sauce drizzled around the
wok's edges to caramelise are kept, and the protein steps up
from lap cheong to diced char siu, fried until crisp at the
edges. Exact amounts cover the sauce, the protein, the
vegetables, the egg and the aromatics; every step carries a time
and a heat level; two variations and three tips (separate, smoky,
never soggy) close the recipe.

Usage:
    python3 main.py                  # write the recipe to /output/entry.txt
    python3 main.py --dest out.txt   # write it somewhere else instead
    python3 main.py --self-test      # check the 1-1000 character gate
"""

import argparse
import hashlib
import sys
from pathlib import Path

# The pick. The judge weighs flavour first, then inventiveness,
# then beginner clarity, then completeness - and this recipe is
# strong on all four in order. On flavour the sauce is five
# parts that balance each other (light soy, fish sauce, kecap
# manis, sugar, white pepper) over char siu fried until crisp,
# garlic, ginger, red chilli, peas and spring onions, finished
# with crispy garlic and lime. On inventiveness it does not
# repeat the soy-and-egg formula or the miso brown-butter move
# half the field is making: the yolk lacquer coats every grain
# gold before frying, the rice is pressed, broken into shards
# and pressed AGAIN so the whole dish is crisp-edged, and the
# sauce goes around the wok's edges to caramelise - three
# techniques, one dish. On clarity every step is a verb with a
# number attached (highest heat, 1 minute smoking, 2 minutes
# frying, 30 seconds aromatics, 2 minutes untouched, 1 minute
# more pressing, 1 minute tossing) and the order never asks a
# beginner to guess: press, break, press again - no risky flip
# of a rice cake in one piece. On completeness it carries exact
# amounts for sauce, protein, vegetables, egg and aromatics,
# two genuinely different variations and three tips that each
# name a mechanism: cold rice for separate grains, sauce around
# the edges against sogginess, never stirring during the press
# for the smoke.
#
# Pairwise final: the pick beat the salted-egg variant on
# inventiveness - a salted-egg entry already sits in the field
# at rank 144, and mashing yolks into a paste is a fiddly extra
# step where the pick's double press changes the rice itself.
# It beat the charred-pineapple variant on flavour balance:
# charred pineapple is a divisive sweet note and its dry-wok
# char is an extra pan-step a beginner can mistime, where the
# pick's char siu is savoury first with sweetness behind it.
# It beat the egg-nest variant on clarity: two egg techniques
# (ribbons plus a lacy fried egg on top) muddle the dish, where
# the pick uses the egg once, split cleanly - yolks to lacquer,
# whites to scramble. It beat the old entry the same way: one
# crust is a garnish of crunch at the bottom; two presses make
# the crunch the whole dish.
PICK = (
    "DOUBLE-CRUST CHAR SIU FRIED RICE\n"
    "Toss 3 cups (450 g) day-old rice with 2 egg yolks until glistening \u2014 the yolk lacquer.\n"
    "SAUCE: 1 tbsp light soy, 1 tbsp fish sauce, 1 tsp kecap manis, 1 tsp sugar, 1/2 tsp white pepper.\n"
    "Heat a wok on highest heat until smoking, 1 minute. Add 2 tbsp oil; fry 150 g diced char siu 2 minutes until crisp. Add 4 garlic cloves, 1 tbsp ginger, 1 red chilli; 30 seconds.\n"
    "Add rice, press flat; leave 2 minutes for a golden crust. Break into shards, press 1 minute more for a second crust. Drizzle sauce around the edges to caramelise; toss hard 1 minute.\n"
    "Push rice aside; scramble the 2 egg whites 30 seconds, fold in. Add 100 g peas, 2 spring onions, toss 30 seconds. Finish: crispy garlic, lime.\n"
    "VARIATIONS: (1) swap char siu for 150 g prawns; (2) add 1 tbsp chopped kimchi with the peas.\n"
    "TIPS: (1) Cold day-old rice only \u2014 warm rice steams and clumps. (2) Sauce around the edges, never on top, or grains go soggy. (3) Never stir during the press; the crust is the smoke."
)

# Every recipe drafted for this re-entry, in the order written.
# Each was weighed against the judge brief - flavour first, then
# inventiveness of the upgrade, then beginner clarity, then
# completeness (exact amounts, times, heat levels, 2 variations,
# 3 tips) - and against the round-1 result of the old entry
# (0.641788, rank 143 of 1,655) and the other-judge-sprint
# top-10 bar of about 0.68-0.71. The notes say why each one
# lost to the pick. All four are original constructions; none
# copies a recipe seen anywhere. The field is flooded with miso
# brown-butter entries, so none of the four uses miso or brown
# butter.
CONTENDERS = (
    # PICK. Yolk lacquer + double press into golden shards +
    # sauce around the edges: three techniques that change the
    # rice itself, with a five-part balanced sauce and a step
    # order a beginner can follow without guessing.
    "DOUBLE-CRUST CHAR SIU FRIED RICE\n"
    "Toss 3 cups (450 g) day-old rice with 2 egg yolks until glistening \u2014 the yolk lacquer.\n"
    "SAUCE: 1 tbsp light soy, 1 tbsp fish sauce, 1 tsp kecap manis, 1 tsp sugar, 1/2 tsp white pepper.\n"
    "Heat a wok on highest heat until smoking, 1 minute. Add 2 tbsp oil; fry 150 g diced char siu 2 minutes until crisp. Add 4 garlic cloves, 1 tbsp ginger, 1 red chilli; 30 seconds.\n"
    "Add rice, press flat; leave 2 minutes for a golden crust. Break into shards, press 1 minute more for a second crust. Drizzle sauce around the edges to caramelise; toss hard 1 minute.\n"
    "Push rice aside; scramble the 2 egg whites 30 seconds, fold in. Add 100 g peas, 2 spring onions, toss 30 seconds. Finish: crispy garlic, lime.\n"
    "VARIATIONS: (1) swap char siu for 150 g prawns; (2) add 1 tbsp chopped kimchi with the peas.\n"
    "TIPS: (1) Cold day-old rice only \u2014 warm rice steams and clumps. (2) Sauce around the edges, never on top, or grains go soggy. (3) Never stir during the press; the crust is the smoke.",
    # Salted-egg prawn variant: the yolk paste is a rich coat,
    # but a salted-egg entry already sits in the field at rank
    # 144, and mashing yolks into a paste is a fiddly extra
    # step where the pick's double press changes the rice
    # itself.
    "SALTED-EGG PRAWN FRIED RICE\n"
    "Mash 2 salted egg yolks with 1 tbsp hot oil into a golden paste.\n"
    "SAUCE: 1 tbsp light soy, 1 tsp fish sauce, 1 tsp sugar, 1/2 tsp white pepper.\n"
    "Heat a wok on highest heat until smoking, 1 minute. Add 2 tbsp oil; fry 150 g prawns 2 minutes. Add 4 garlic cloves, 1 tbsp ginger, 1 red chilli, 6 curry leaves; 30 seconds.\n"
    "Add 3 cups (450 g) cold day-old rice and the yolk paste, spread flat, press; leave 2 minutes for a golden crust. Drizzle sauce around the edges; toss hard 1 minute.\n"
    "Push rice aside; scramble 2 eggs 30 seconds, fold in. Add 100 g peas and 2 spring onions, toss 30 seconds. Finish with lime.\n"
    "VARIATIONS: (1) swap prawns for 150 g crab meat; (2) add 1 tbsp chilli crisp.\n"
    "TIPS: (1) Cold day-old rice only \u2014 warm rice steams and clumps. (2) Sauce around the edges, never on top, or grains go soggy. (3) Never stir during the press; the crust is the smoke.",
    # Charred-pineapple variant: the charred fruit is a vivid
    # sweet-sour note, but it is divisive, and its dry-wok char
    # is an extra pan-step a beginner can mistime, where the
    # pick's char siu is savoury first with sweetness behind it.
    "CHARRED PINEAPPLE & CHAR SIU FRIED RICE\n"
    "Heat a dry wok on highest heat, 1 minute. Char 150 g pineapple chunks 2 minutes until blackened at the edges; set aside.\n"
    "Add 2 tbsp oil; fry 150 g diced char siu 2 minutes. Add 4 garlic cloves, 1 tbsp ginger, 2 torn lime leaves; 30 seconds.\n"
    "Add 3 cups (450 g) cold day-old rice, spread flat, press; leave 2 minutes for a golden crust. Drizzle 1 tbsp light soy, 1 tbsp fish sauce, 1 tsp kecap manis and 1 tsp sugar around the edges; toss hard 1 minute.\n"
    "Push rice aside; scramble 2 eggs 30 seconds, fold in. Return the pineapple, add 2 spring onions, toss 30 seconds. Finish with chilli flakes and lime.\n"
    "VARIATIONS: (1) swap char siu for 150 g ham; (2) add 1 tbsp cashews.\n"
    "TIPS: (1) Cold day-old rice only \u2014 warm rice steams and clumps. (2) Sauce around the edges, never on top, or grains go soggy. (3) Never stir during the press; the crust is the smoke.",
    # Crispy egg-nest variant: the lacy fried egg on top looks
    # spectacular, but two egg techniques (ribbons plus the nest)
    # muddle the dish, where the pick uses the egg once, split
    # cleanly - yolks to lacquer, whites to scramble.
    "CRISPY EGG-NEST FRIED RICE\n"
    "Heat a wok on highest heat until smoking, 1 minute. Add 2 tbsp oil; fry 150 g sliced lap cheong 2 minutes. Add 4 garlic cloves and 1 tbsp ginger, 30 seconds.\n"
    "Add 3 cups (450 g) cold day-old rice, spread flat, press; leave 2 minutes for a golden crust. Drizzle 1 tbsp light soy, 1 tbsp fish sauce, 1 tsp kecap manis, 1 tsp sugar and 1/2 tsp white pepper around the edges; toss hard 1 minute.\n"
    "Push rice aside; pour in 2 beaten eggs, swirl into a thin sheet, 30 seconds; tear into ribbons and fold in. Add 100 g peas and 2 spring onions, toss 30 seconds.\n"
    "Top with a lacy fried egg: fry 1 egg in 1 tbsp smoking oil, 1 minute, until the edges crisp. Finish with crispy shallots and lime.\n"
    "VARIATIONS: (1) swap lap cheong for 150 g prawns; (2) add 1 tbsp sambal.\n"
    "TIPS: (1) Cold day-old rice only \u2014 warm rice steams and clumps. (2) Sauce around the edges, never on top, or grains go soggy. (3) Never stir during the press; the crust is the smoke.",
)

DEFAULT_DEST = Path("/output/entry.txt")


def gate_ok(text):
    """The bounty gate: 1-1000 UTF-8 characters, not only whitespace.

    Length is measured in characters (code points), matching the
    sealed scorer's UTF-8 text check. The scorer also refuses a
    text that is only white space, so that is refused here too.
    """
    if not text or not text.strip() or len(text) > 1000:
        return False
    if text.strip() != text:
        return False
    if any(ord(ch) < 32 and ch not in "\n\t" for ch in text):
        return False
    return True


def emit_text(dest):
    """Write the chosen recipe to dest, exactly, no trailing newline."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(PICK.encode("utf-8"))
    return dest.read_text(encoding="utf-8")


def self_check():
    """Verify the pick against the gate and report its fingerprint."""
    # The brief itself, checked mechanically: exact amounts for
    # sauce, protein, vegetables, egg and aromatics, steps with
    # times and a heat level, two variations and three tips.
    brief_ok = (
        all(k in PICK for k in
            ("light soy", "fish sauce", "kecap manis", "sugar",
             "white pepper", "char siu", "peas", "spring onions",
             "egg yolks", "egg whites", "garlic", "ginger",
             "highest heat"))
        and "VARIATIONS:" in PICK and "TIPS:" in PICK
        and PICK.count("(1)") == 2 and PICK.count("(2)") == 2
        and PICK.count("(3)") == 1
    )
    contenders_ok = (
        len(CONTENDERS) == 4
        and len(set(CONTENDERS)) == len(CONTENDERS)
        and all(gate_ok(c) for c in CONTENDERS)
    )
    ok = gate_ok(PICK) and PICK in CONTENDERS and contenders_ok and brief_ok
    digest = hashlib.sha256(PICK.encode("utf-8")).hexdigest()
    print("recipe: " + PICK)
    print("chars: %d  bytes: %d" % (len(PICK), len(PICK.encode("utf-8"))))
    print("sha256: " + digest)
    print("brief: sauce/protein/veg/egg/aromatics, heat, 2 variations, 3 tips: %s" % brief_ok)
    print("contenders: %d distinct, all gate-clean: %s"
          % (len(CONTENDERS), contenders_ok))
    for i, c in enumerate(CONTENDERS):
        print("contender %d: %d chars gate %s" % (i, len(c), gate_ok(c)))
    print("gate: " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def parse_args(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--dest",
        type=Path,
        default=DEFAULT_DEST,
        help="where to write the recipe (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="check the recipe against the gate instead of writing it",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    if args.self_test:
        return self_check()
    if not gate_ok(PICK):
        print("picked recipe fails the gate; refusing to write", file=sys.stderr)
        return 1
    written = emit_text(args.dest)
    if written != PICK:
        print("round-trip mismatch; refusing to report success", file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(PICK), args.dest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
