"""Kitchen-perfumery entry writer.

The formula below is a single-bottle, no-leftover batch: the weighed
concentrate plus perfumer's alcohol lands exactly on the finished mass,
so nothing is scaled, split, or thrown away at the bench.  Note totals
are stated beside every layer and re-added in the base line, letting a
home perfumer audit the arithmetic before any material is opened.
"""

import os

# Layer masses in grams; their sum is the whole concentrate.
TOP_G = 0.40
HEART_G = 0.76
BASE_G = 2.44
CONCENTRATE_G = 3.60
ALCOHOL_G = 16.40
FINISHED_G = 20.00
STRENGTH_PCT = 18

LINES = [
    "Santal 33-inspired DIY EDP (not Le Labo's), one bottle, no leftovers: 3.60g concentrate + 16.40g perfumer's alcohol = 20.00g at 18%. 0.01g scale.",
    "TOP 0.40g: cardamom oil 0.28; violet leaf abs. 10%/DPG 0.12.",
    "HEART 0.76g: orris butter 10%/DPG 0.38; alpha-ionone 0.30; vetiver 0.08 (papyrus facet).",
    "BASE 2.44g: sandalwood oil 1.15 (32%); Atlas cedar oil 0.42; ambroxan 0.32; Iso E Super 0.28; labdanum abs. 10%/DPG 0.20; birch tar rectified 10%/DPG 0.07 (smoky leather). 0.40+0.76+2.44=3.60g.",
    "Mix in tared amber bottle: dissolve ambroxan in 1/3 alcohol (warm water bath, never flame) till clear; add other base, heart, top last; rinse in rest, seal, label date.",
    "Macerate 4 weeks cool/dark; shake daily week 1; strip-test weekly. If hazy, chill 24h, filter, rest 48h.",
    "Safety: patch-test finished EDP on inner elbow 24h; wash off/stop if red/itchy/burning. Flammable: keep from flame/eyes/children/broken skin. Obey supplier IFRA Cat.4/allergen limits (cardamom/violet leaf/birch tar); max 18%.",
]


def check_totals():
    layers = round(TOP_G + HEART_G + BASE_G, 2)
    batch = round(CONCENTRATE_G + ALCOHOL_G, 2)
    assert layers == CONCENTRATE_G, layers
    assert batch == FINISHED_G, batch
    assert round(100 * CONCENTRATE_G / FINISHED_G) == STRENGTH_PCT


def build_text():
    check_totals()
    text = chr(10).join(LINES) + chr(10)
    assert 1 <= len(text) <= 1000, len(text)
    return text


def main():
    text = build_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(path, len(text), "chars")


if __name__ == "__main__":
    main()
