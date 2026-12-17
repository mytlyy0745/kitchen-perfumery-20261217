# Kitchen Perfumery: Libre-Inspired

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![make.fun rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/mytlyy0745/kitchen-perfumery-20261217/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![make.fun reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/mytlyy0745/kitchen-perfumery-20261217/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

An original DIY perfume recipe inspired by Libre's public notes — not the proprietary formula. One small 30.00g bottle at about 18% fragrance, every ingredient (carrier included) weighed in grams, with simple mixing and maceration steps a first-timer can follow at a kitchen table.

## Entry

> Kitchen Perfumery: Libre-Inspired (original, not proprietary formula)
> One 30.00g bottle, ~18% fragrance. Weigh in grams (0.01g scale).
> Top: lavender 0.90g, mandarin 0.60g, blackcurrant 0.20g, petitgrain 0.35g
> Heart: lavender 0.75g, orange blossom 0.65g, jasmine 0.40g
> Base: musk 0.60g, vanilla 0.50g, cedar 0.35g, ambergris accord/ambroxan 0.10g
> Carrier: perfumer's alcohol 24.60g (or fractionated coconut oil 24.60g)
> Steps: 1) Tare bottle on scale; add base, heart, top oils one by one.
> 2) Add carrier, cap, shake 30 seconds until clear.
> 3) Label/date; macerate 14 days dark/cool; shake gently daily.
> 4) Rest 2 days; test on paper strip, filter if cloudy, then bottle.
> Safety: Patch-test a drop inside your elbow; wait 24 hours and skip if red/itchy. Keep off broken skin, away from eyes/flame.

## How to run

```bash
python3 main.py
```

Standard library only. Writes the entry (796 characters including the trailing newline) to `/output/entry.txt` (falling back to `./entry.txt` when `/output` does not exist), asserts the 800-character cap, and prints the entry with its character count.
