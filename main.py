import os

LINES = [
    "Kitchen Perfumery - Inspired-by Santal 33 (DIY; not Le Labo's formula)",
    "Weigh a 20.0g concentrate on a 0.1g scale.",
    "TOP 2.4g: cardamom oil 1.8g; violet leaf absolute (10% in DPG) 0.6g.",
    "HEART 5.4g: orris butter (10% in DPG) 2.2g; alpha-ionone (violet) 1.8g; papyrus oil 1.4g.",
    "BASE 12.2g: sandalwood oil 6.8g; Atlas cedarwood oil 2.0g; IFRA-compliant leather accord 1.6g; ambroxan 1.0g; Iso E Super 0.8g.",
    "Dilute to 18% EDP: 3.6g concentrate + 16.4g perfumer's alcohol (96% ethanol) = 20.0g.",
    "Mix: warm ambroxan in half the alcohol (water bath, never flame) until clear; add base, heart, then top; rinse beaker with the rest, seal in amber glass, label date.",
    "Macerate 3 weeks cool/dark, shake daily in week 1, rest 48 hours, filter only if cloudy.",
    "Safety: patch-test 1 spray on inner elbow, wait 24 hours; if redness, itching or burning, wash with soap and stop. Keep from eyes, flames and children; never on broken skin; do not exceed 18% - cardamom and violet leaf can sensitize.",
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
