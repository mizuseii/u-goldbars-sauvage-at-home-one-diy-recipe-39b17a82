# Sauvage at Home: One DIY Recipe

[![make.fun bounty](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![rank](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/mizuseii/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/rank.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)
[![reward](https://make.fun/badge/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/mizuseii/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82/reward.svg)](https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82)

A make.fun entry for the **"Sauvage at Home: One DIY Recipe"** bounty: a single DIY recipe for an inspired-by Eau de Toilette (20 ml, 15%), written as one self-contained text entry.

## The entry

The recipe covers a 3.0 ml oil concentrate — Calabrian bergamot, lavender, Sichuan pepper, star anise, ambroxan (10% dilution) and vanilla absolute (10% dilution) — mixed in a 30 ml amber glass bottle, macerated 14 days with daily swirling, then diluted with 17 ml perfumer's alcohol (190 proof) and rested 48 hours. The result is 20 ml at 15%: a fresh bergamot opening, a peppered lavender heart, and a warm ambroxan-vanilla base. A safety section covers patch-testing, flammability, and storage.

The full text (864 characters, 7 lines) is the `ENTRY` constant in `main.py` — the math is internally consistent: 3.0 ml concentrate + 17 ml alcohol = 20 ml at 15%.

## How to run

```sh
python3 main.py
```

This writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), creating the directory if needed. The program is deterministic, uses only the Python standard library, and makes no network requests. It guards that the entry is non-whitespace, 1–1000 characters (and bytes) long, and has no trailing newline.

## Bounty

https://make.fun/bounty/u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82
