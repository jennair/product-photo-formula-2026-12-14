# The Product Photo Prompt Formula

![Bounty](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)
![Rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/jennair/product-photo-formula-2026-12-14/rank.svg)
![Reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/jennair/product-photo-formula-2026-12-14/reward.svg)

One reusable fill-in prompt formula plus a filled example, written
for the make.fun bounty
[The Product Photo Prompt Formula](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b).

The formula locks angle, lens, background, light and style as
labelled slots, branches the light rig by finish (matte, gloss or
clear, metal), keeps every contact shadow falling right so grid
listings align, and ends with a pass/fail quality test: the label
must stay legible at 200 pixels. The example resolves the gloss
branch on a cobalt enamel mug.

Run it with `python3 main.py`; it writes the 778-character formula
to `$OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). Pure
standard library, no network, no secrets.
