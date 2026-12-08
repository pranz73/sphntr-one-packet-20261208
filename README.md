# sphntr-one-packet-20261208

[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/pranz73/sphntr-one-packet-20261208/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8/pranz73/sphntr-one-packet-20261208/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8)

## What it does

Writes one vivid sentence (178 characters, within the 180-character
limit) to `/output/entry.txt`: the single best real-world upgrade that
turns one packet of instant noodles into a restaurant-worthy bowl.

The chosen upgrade: spoon chili crisp into the empty bowl and pour the
boiling noodles over it, so the fried garlic and chile bloom in the
first steam and gloss each strand with crunchy, lingering heat. It is
the bowl-bottom aromatic bloom that ramen tare and dan dan bowls are
built on -- one spoonable ingredient that fires aroma, gloss, crunch
and heat at once.

Five candidate upgrades were drafted and scored on chef-real effect
versus sensory arrival (egg-yolk emulsion, chili-crisp bloom, butter
emulsion, black-vinegar finish, broth reduction); the reasoning is
documented in the `main.py` docstring.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

Standard library only, deterministic: repeated runs produce identical
output. The program creates `/output` if it does not exist.
