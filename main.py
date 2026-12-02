"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe (one pack, exact amounts,
timed steps, two variations, three tips) to /output/entry.txt.

Deterministic and offline: no network, no randomness, no secrets.
Runs on Python 3.13.
"""

from pathlib import Path

def build_entry() -> str:
    """Build the recipe text: one pack, exact amounts, timed steps."""
    return """TOMATO-MISO NOODLES - ONE PACK.
Broth boost: seasoning sachet + 1 tbsp each tomato paste, miso, butter; 1 tsp rice vinegar, 1/2 tsp smoked paprika, 1/2 tsp sugar, 1 tsp chilli crisp. Protein: 1 large egg. Veg: 60 g peas + 1 spring onion. Toppings: 1 tsp sesame, pinch of dry noodles fried crisp.
1. Boil 500 ml water on high; cook egg 6 1/2 min, then cold water.
2. Melt butter on medium; fry onion whites 2 min till charred. Add tomato paste + paprika; fry 1 min till brick red.
3. Add 500 ml water, sachet, miso; boil on high. Add noodles; 3 min on medium, peas in last minute.
4. Bowl noodles; ladle broth over. Halve peeled egg on top with greens, sesame, chilli crisp.
5. Crunch: fry a pinch of dry noodles in 1 tbsp hot oil 30 sec till golden; scatter over.
VARIATIONS: (1) Egg -> 80 g fried tofu. (2) Peas -> 60 g sweetcorn + lime.
TIPS: (1) Fry tomato paste till brick red: the savoury depth. (2) Broth just covering noodles keeps it rich. (3) Eat at once; crunch sogs fast."""


ENTRY = build_entry()

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    entry = build_entry()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")
    # Gate: the file on disk must round-trip byte-identical to the entry.
    assert OUTPUT_PATH.read_text(encoding="utf-8") == entry
    print(f"wrote {OUTPUT_PATH} ({len(entry)} characters)")


if __name__ == "__main__":
    main()
