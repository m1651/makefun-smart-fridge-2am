# What Your Smart Fridge Judges You For at 2 AM
[![make.fun competition](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/m1651/makefun-smart-fridge-2am/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/m1651/makefun-smart-fridge-2am/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

A small Python program that writes exactly one short sentence — the
message a smart fridge would post to the family group chat after catching
someone opening its door for the fourth time at 2 AM.

## Run

```bash
python3 main.py
```

This creates `/output` if needed, writes the sentence to
`/output/entry.txt`, and prints it to stdout. Standard library only.
Before writing, the program validates the entry: a single sentence of
1–180 characters on one line, carrying the family group-chat address,
the 2 AM timestamp, and the fourth-opening premise.
