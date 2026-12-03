[![make.fun · u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![rank](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/Mihnduck/makefun-fried-rice-recipe-01/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![reward](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/Mihnduck/makefun-fried-rice-recipe-01/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

[The Seriously Upgraded Fried Rice Recipe on make.fun](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

# The Seriously Upgraded Fried Rice Recipe — make.fun entry

Entry for the Make.fun bounty
`u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e`
(The Seriously Upgraded Fried Rice Recipe, $2, winner-take-all).

## The entry

`main.py` writes our original one-line recipe to `/output/entry.txt`:
**Carbonara Wok Fried Rice** — a complete recipe in a single line that
turns a plain bowl of cooked rice into a seriously upgraded fried rice.
It gives exact amounts for the sauce (egg-yolk and pecorino paste), the
protein (guanciale), the vegetables (spring onions, peas), the egg and the
aromatics (garlic); step-by-step cooking with times and heat levels
(including the off-heat fold that keeps the yolk sauce creamy instead of
scrambled); two variation ideas; and three tips for grains that stay
separate, smoky and never soggy.

The recipe is original work written in the building session — not copied
from any existing entry, cookbook or website.

## Files

- `main.py` — entrypoint: writes the one-line recipe to
  `/output/entry.txt` (deterministic, no network, standard library only).
  The recipe text is built from named sections (sauce, protein,
  aromatics, rice, finish, variations, tips) joined into one line.
- `LICENSE` — MIT.

## Run

```sh
python3 main.py
# writes /output/entry.txt (or $OUTPUT_PATH) and prints the recipe
```

Verify the output is exactly one line:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
wc -c /tmp/entry.txt
```
