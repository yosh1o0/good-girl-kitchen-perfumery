"""DIY kitchen perfumery: an original recipe inspired by a warm,
sweet-floral style (almond/coffee top, tuberose/jasmine heart,
tonka/cacao/vanilla base). Not a copy of any commercial formula.

Draft notes / candidates:
- Alcohol base vs oil base: alcohol projects better and macerates
  cleaner; oil is gentler but mutes the coffee top. Chose alcohol.
- A 30 g batch is big enough to weigh accurately on a kitchen scale
  and small enough to waste if it goes wrong.
- Keep total fragrance load near 20% so it reads as perfume, not
  body spray, while staying kind to skin.
"""
import os

# First run came out over the 1000-character cap, so the recipe text
# was tightened: shorter material notes, same weights (6.0 g of
# fragrance in 24.0 g alcohol = 20% load), same steps and safety.
RECIPE = """Good-Girl-Inspired Kitchen Perfume (original DIY, 30 g)

Kit: 0.01 g scale, dark glass bottle, coffee filters.
Weigh in grams:
- almond 0.60 g (bitter almond accord)
- coffee 0.90 g (coffee CO2 extract)
- tuberose 1.20 g (absolute, diluted)
- jasmine sambac 1.00 g (absolute, diluted)
- tonka bean 0.80 g (absolute)
- cacao 0.50 g (absolute)
- vanilla 1.00 g (absolute)
Add 24.00 g perfumer's alcohol (96% ethanol).

Mixing: put cacao, tonka bean and vanilla in the bottle first,
then tuberose and jasmine sambac, almond and coffee last so the
top stays bright. Add the alcohol, cap, shake gently 1 minute.

Maceration/curing: rest sealed, cool and dark, for 4 weeks,
shaking briefly every few days. Chill overnight, filter through
a coffee filter into a clean spray bottle.

Safety: patch-test inside the elbow; wait 24 hours before
wearing and stop if red or itchy. Keep from eyes, broken skin,
children and flame. Personal use only.
"""


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
