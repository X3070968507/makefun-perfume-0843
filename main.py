#!/usr/bin/env python3
"""Write and print an original inspired-by perfume recipe (stdlib only)."""
import os

RECIPE = """Sicilian Dawn No. 9 — an original inspired-by perfume

This is my own beginner blend in the spirit of Coco Mademoiselle, built only
from its public notes. It is not a copy of any commercial formula. It makes
about 30 ml of fresh, rosy eau de parfum using a glass jar, droppers, a
coffee filter, and a dark 30 ml spray bottle.

Ingredients
Top: 18 drops bergaptene-free (FCF) bergamot essential oil; 14 drops sweet
orange essential oil (Sicilian orange if you can find it).
Heart: 10 drops rose essential oil or rose absolute diluted to 10% in alcohol;
8 drops jasmine absolute diluted to 10%; 6 drops skin-safe lychee fragrance oil.
Base: 8 drops patchouli essential oil; 4 drops vetiver essential oil;
6 drops vanilla CO2 extract or skin-safe vanilla fragrance oil;
12 drops skin-safe white musk fragrance oil.
Carrier: 24 ml perfumer's alcohol, or high-proof unflavoured vodka, plus
2 ml distilled water. Total fragrance is about 4 ml, roughly 13% of the bottle.

Method
1. Put the base oils in the clean glass jar first, then the heart oils, then
the citrus top oils. Swirl gently for one minute.
2. Pour in the alcohol slowly, swirling as you go. Cap tightly and shake for
30 seconds.
3. Rest (macerate) in a cool, dark cupboard for 14 days. Shake gently once a
day for the first week, then leave it alone.
4. Add the distilled water, shake, and rest another 48 hours. If it turns
slightly cloudy, chill it in the fridge overnight and pour it through a
coffee filter into the dark spray bottle. Label with name and date; use within 12 months.

Safety
Do a patch test first: one spray on the inner elbow, wait 24 hours, and do
not use it if you get redness or itching. Do not exceed these amounts — the
finished perfume is about 13% fragrance, and undiluted essential oils should
never go directly on skin. Citrus oils can cause photosensitivity, so use
only bergaptene-free bergamot, keep the orange dose as written, and avoid
strong sun on sprayed skin for 12 hours. Keep away from eyes, broken skin,
children, and pets, never ingest it, and keep the alcohol mixture away from
flames and heat while making and storing it.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
