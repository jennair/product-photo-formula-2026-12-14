"""Entry for the make.fun bounty: The Product Photo Prompt Formula.

Writes one reusable fill-in AI image prompt formula plus one filled
example to $OUTPUT_DIR/entry.txt (default /output/entry.txt). Every
photographic decision is locked as a labelled slot, the light rig
branches by product finish, and a 200px legibility test tells the
seller whether the generated listing image actually worked.
Output is 778 characters and 101 words, inside both caps.
"""

import os

# Mechanism: labelled slots (ANGLE/LENS/BG/LIGHT/STYLE) lock every
# decision, three finish light lines (matte, gloss/clear, metal)
# cover glare cases, the shadow-right rule aligns grid listings,
# and the QC clause is a pass/fail test at marketplace size.
FORMULA = "FORMULA—swap [PRODUCT], pick 1 FINISH light: Studio e-commerce photo, [PRODUCT: material/colour/size, exact label, true proportions], label to camera, centred, 85% of 1:1 frame; ANGLE 30° three-quarter, 15° above; LENS 85mm f/8 ISO100, edge-to-edge sharp; BG seamless #FFFFFF sweep (#E8E8E8 if white/clear), contact shadow right—grid listings align; LIGHT 5500K—matte: 90cm softbox 45° upper-left+fill right; gloss/clear: softbox behind-left+black card front-right, no glare; metal: twin strips+edge flags; rim behind; STYLE photoreal catalogue, true colour, sRGB 2000×2000; QC label legible at 200px. No hands/props/dupes/warped text/watermark/blur."
EXAMPLE = "EXAMPLE: glossy cobalt 350ml enamel mug, white 'CAMP' logo; gloss light, #FFFFFF, shadow right, 85% frame, logo sharp at 200px."
TEXT = FORMULA + "\n" + EXAMPLE


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
