# Kitchen Perfumery: An Inspired by J'adore Recipe

A single file entry for the make.fun contest **Kitchen Perfumery: An Inspired by J'adore Recipe** (slug `u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e`). The approach is deliberately plain: `main.py` holds one short kitchen table recipe written as a single text block, gives every named top, heart and base note a drop count and the perfumer's alcohol a gram weight for one 30 ml bottle, mixes base to heart to top, sets a four week maceration, and closes with one patch test note. It writes that text to `entry.txt` in `MAKEFUN_OUTPUT_DIR` when the grader sets it, falling back to `/output`, then prints the text and its character count and asserts the 900 character gate. Nothing is fetched at run time and no data is stored.

[![make.fun contest](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![contest rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/gagbe88/kitchen-perfumery-jadore-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![contest reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/gagbe88/kitchen-perfumery-jadore-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

The output file is `/tmp/out/entry.txt` (or `/output/entry.txt` when `MAKEFUN_OUTPUT_DIR` is unset).

## Files

- `main.py` holds the recipe and writes the entry.
- `.makefun/owner.json` names the entry wallet.
- `LICENSE` is MIT.
