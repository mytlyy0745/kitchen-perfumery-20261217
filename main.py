#!/usr/bin/env python3
"""Kitchen Perfumery: Libre-inspired DIY perfume recipe.

Craft choices:
- Original inspired-by recipe built only from Libre's public notes
  (top lavender/mandarin/blackcurrant/petitgrain; heart lavender/
  orange blossom/jasmine; base musk/vanilla/cedar/ambergris) --
  explicitly not the proprietary formula.
- Judged pairwise on holding to those notes, clear gram amounts and
  steps, and followability by a first-timer, so the entry is a compact
  title / grouped grams / numbered steps / safety structure.
- Every ingredient, carrier included, is in grams for one 30.00g
  bottle at ~18% fragrance (5.40g oils + 24.60g carrier), a sensible
  eau-de-parfum dilution a kitchen scale can actually weigh.
- Lavender appears in both top and heart, as in the public notes.
- Ambergris is given as an accord/ambroxan substitute in grams,
  since real ambergris is impractical for a beginner.
- Simple tare-and-weigh base->heart->top mixing (oils one by one, so
  a first-timer can re-zero between additions) plus a labelled
  14-day maceration and one patch-test safety note keep it doable at
  a kitchen table; the final paper-strip test precedes bottling.
- Gate: /output/entry.txt, UTF-8, 1-800 characters total; the entry
  is 796 characters including the trailing newline.
"""

import os

CAP = 800

ENTRY = """Kitchen Perfumery: Libre-Inspired (original, not proprietary formula)
One 30.00g bottle, ~18% fragrance. Weigh in grams (0.01g scale).
Top: lavender 0.90g, mandarin 0.60g, blackcurrant 0.20g, petitgrain 0.35g
Heart: lavender 0.75g, orange blossom 0.65g, jasmine 0.40g
Base: musk 0.60g, vanilla 0.50g, cedar 0.35g, ambergris accord/ambroxan 0.10g
Carrier: perfumer's alcohol 24.60g (or fractionated coconut oil 24.60g)
Steps: 1) Tare bottle on scale; add base, heart, top oils one by one.
2) Add carrier, cap, shake 30 seconds until clear.
3) Label/date; macerate 14 days dark/cool; shake gently daily.
4) Rest 2 days; test on paper strip, filter if cloudy, then bottle.
Safety: Patch-test a drop inside your elbow; wait 24 hours and skip if red/itchy. Keep off broken skin, away from eyes/flame.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= CAP, f"entry is {len(ENTRY)} chars, cap is {CAP}"
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY, end="")
    print(f"[{len(ENTRY)} chars, cap {CAP}, wrote {out_path}]")


if __name__ == "__main__":
    main()
