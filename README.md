# Dinner Table Argument Line

[![make.fun](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/c/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?ref=h379tqrk)
[![rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/karmilanerila/dinner-table-argument-line/rank.svg)](https://make.fun/c/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?ref=h379tqrk)
[![reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/karmilanerila/dinner-table-argument-line/reward.svg)](https://make.fun/c/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?ref=h379tqrk)

One sharp, funny sentence stating an unpopular food opinion — the kind
that starts a real argument at the dinner table. Entry for the
[make.fun competition](https://make.fun/c/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?ref=h379tqrk).

## The line

> Every family's secret recipe is just the same dish with one ingredient swapped and a lot of pride.

## How it works

`main.py` writes that single sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), validating the competition gate first:
UTF-8, 1–180 characters, one sentence, at most 25 words. Standard library
only, no network, no dependencies.

## Run locally

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
