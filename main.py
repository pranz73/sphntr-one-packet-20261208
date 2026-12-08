#!/usr/bin/env python3
"""One packet, one genius upgrade.

Candidate single upgrades drafted and scored on two axes:
chef-real trick (does it truly lift the bowl?) and food-writer
sensory arrival (aroma, texture, heat, flavour).

1. Egg yolk whisked off-heat into the broth (carbonara-style emulsion).
   Chef: real, turns broth into a clinging sauce. Sensory: golden,
   silky, rich -- but aroma is quiet and a careless whisk curdles it.
2. Chili crisp spooned into the empty bowl, boiling noodles poured over.
   Chef: real, blooming aromatics in the bowl bottom is how ramen tare
   and dan dan bowls are built. Sensory: garlic-chile steam hits first,
   then gloss, crunch and lingering heat. Foolproof, no curdle risk.
3. Cold butter whisked into the hot seasoning broth (beurre monte).
   Chef: real emulsion, glossy and rich. Sensory: silky warmth, but
   the aroma stays generic-buttery and it can read as mere richness.
4. A splash of black vinegar to finish.
   Chef: real acid lift, cuts salt and fat. Sensory: bright tang, but
   it seasons more than it transforms -- texture unchanged.
5. Boiling the noodles in less water and reducing the broth.
   Chef: real concentration trick. Sensory: deeper flavour, yet the
   bowl still looks and feels like plain instant noodles.

Winner: candidate 2. It is the only one that fires on every sensory
channel at once -- aroma in the first steam, gloss and crunch on the
strand, heat that lingers -- while staying a single spoonable upgrade.
"""

import os

SENTENCE = (
    "Spoon chili crisp into the empty bowl and pour the boiling noodles "
    "over it, so fried garlic and chile bloom in the first steam and "
    "gloss each strand with crunchy, lingering heat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
