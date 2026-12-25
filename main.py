import os

LINES = [
    "Santal 33-inspired DIY EDP (not Le Labo's), one bottle, no leftovers: 3.60g concentrate + 16.40g perfumer's alcohol = 20.00g at 18%. 0.01g scale.",
    "TOP 0.40g: cardamom oil 0.28; violet leaf abs. 10%/DPG 0.12.",
    "HEART 0.76g: orris butter 10%/DPG 0.38; alpha-ionone 0.30; vetiver 0.08 (papyrus facet).",
    "BASE 2.44g: sandalwood oil 1.15 (32%); Atlas cedar oil 0.42; ambroxan 0.32; Iso E Super 0.28; labdanum abs. 10%/DPG 0.20; birch tar rectified 10%/DPG 0.07 (smoky leather). 0.40+0.76+2.44=3.60g.",
    "Mix in tared amber bottle: dissolve ambroxan in 1/3 alcohol (warm water bath, never flame) till clear; add other base, heart, top last; rinse in rest, seal, label date.",
    "Macerate 4 weeks cool/dark; shake daily week 1; strip-test weekly. If hazy, chill 24h, filter, rest 48h.",
    "Safety: patch-test finished EDP on inner elbow 24h; wash off/stop if red/itchy/burning. Flammable: keep from flame/eyes/children/broken skin. Obey supplier IFRA Cat.4/allergen limits (cardamom/violet leaf/birch tar); max 18%.",
]

TEXT = chr(10).join(LINES) + chr(10)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(path, len(TEXT), "chars")


if __name__ == "__main__":
    main()
