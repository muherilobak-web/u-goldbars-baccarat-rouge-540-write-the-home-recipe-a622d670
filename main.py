# Home-inspired Baccarat Rouge 540 recipe.
# I wrote this file from the prose brief alone: a 100-drop concentrate
# (about 5 ml) cut with 20 ml of perfumer's alcohol, giving a 25 ml
# blend at 20 percent strength, macerated 3-4 weeks. The program is
# deterministic: it always writes the exact same text, with no network
# access, no dates and no random numbers.

import os
import sys

RECIPE = (
    "Warm, radiant and glowing: a home-inspired Baccarat Rouge 540 from "
    "its public notes, not a copy of the formula.\n"
    "\n"
    "Concentrate, 100 drops (about 5 ml). Base first: oakmoss 4 drops, a "
    "tiny anchor kept small for skin safety; fir balsam 12; cedar 12; "
    "sugar cane 6. Middle: amberwood 30; ambergris accord 4; ambroxan 16. "
    "Top: jasmine 12; saffron infusion 4.\n"
    "\n"
    "Add 20 ml perfumer's alcohol, stir gently. Total 25 ml, so the "
    "concentrate is 20 percent: true eau de parfum strength.\n"
    "\n"
    "Macerate 3-4 weeks, cool and dark; shake gently every few days. "
    "Ready when the scent stops changing day to day, a blotter shows the "
    "full scent to drydown, and the colour stays stable.\n"
    "\n"
    "Patch-test first. Use 1-2 sprays on pulse points, never rub. Store "
    "in dark glass, away from sun and heat. Buy from online "
    "perfume-supply, essential-oil and aroma-chemical shops. Use an "
    "ambergris accord (real ambergris is hard to source ethically) and "
    "saffron infusion or saffron CO2 extract."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
