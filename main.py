"""Kitchen-perfumery entry writer.

The formula below is a single-bottle, no-leftover batch: the weighed
concentrate plus perfumer's alcohol lands exactly on the finished mass,
so nothing is scaled, split, or thrown away at the bench.  Note totals
are stated beside every layer and re-added in the base line, letting a
home perfumer audit the arithmetic before any material is opened.
The sandalwood accord pairs S. album oil with Polysantol/Javanol
for creamy sandalwood depth, rounded by a creamy musk drydown.
"""

import os

# Layer masses in grams; top + heart + base = the whole concentrate.
TOP_G = 0.34
HEART_G = 0.56
BASE_G = 2.70
CONCENTRATE_G = 3.60
ALCOHOL_G = 16.40
FINISHED_G = 20.00
STRENGTH_PCT = 18

# Diluted doses carry their strength label; actives are what count.
LINES = [
    "Santal 33-inspired EDP (not Le Labo's): 3.60g concentrate + 16.40g perfumer's alcohol = 20.00g, 18%. 0.01g scale.",
    "TOP 0.34g: cardamom oil 0.30; violet leaf abs. 0.04 (potent).",
    "HEART 0.56g: alpha-ionone 0.26; orris butter 0.08; vetiver 0.10; cypriol 0.12 (papyrus facet).",
    "BASE 2.70g: S. album sandalwood oil 1.05; Polysantol 0.22; Javanol 0.06; Atlas cedar 0.38; Iso E Super 0.30; ambroxan 0.14; ethylene brassylate 0.20; labdanum 10%/DPG 0.25; birch tar rect. 10%/DPG 0.10 (leather). 0.34+0.56+2.70=3.60g.",
    "Amber bottle (tared): warm 1/3 alcohol, water bath/no flame; dissolve ambroxan/ethylene brassylate/orris, add base/heart/top, rinse in rest, seal/label.",
    "Macerate 2 weeks cool/dark, shake daily week 1; strip-test, chill/filter if hazy, rest 72h; if harsh, rest another week.",
    "Patch-test finished EDP on inner elbow 24h; stop/wash if red/itchy/burning. Flammable: no flame/eyes/children/broken skin. Follow supplier IFRA Cat.4/allergen limits (cardamom/violet leaf/birch tar/labdanum).",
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
    assert 1 <= len(text) <= 1000, (len(text), text[:40])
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
