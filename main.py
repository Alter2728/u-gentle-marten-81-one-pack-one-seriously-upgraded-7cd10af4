"""Write the upgraded instant noodle recipe to /output/entry.txt.

Deterministic entry for make.fun bounty
u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.
The recipe upgrades one pack of instant noodles with exact amounts,
timed steps, two variations, and three tips. Output is validated to
stay within the 1-1000 character limit.
"""

from pathlib import Path

RECIPE = """ONE-PACK MISO BUTTER CHICKEN RAMEN
1 pack (85g) instant noodles + seasoning.
Broth boost: 400ml water, 1 tsp white miso, 1 tsp soy sauce, 1 tsp butter, 1/2 tsp sesame oil, 1 tsp ginger, 1 garlic clove minced.
Protein: 60g cooked shredded chicken. Veg: 1 cup baby spinach, 1/2 cup frozen corn, 1/4 cup julienned carrot. Egg: 1 large egg. Toppings: 1 tbsp sliced scallion, 1 tsp chili crisp, 1 tsp toasted sesame seeds.
Steps: 1) Medium-high: boil egg 6.5 min, cool, peel. 2) Medium-high: boil 400ml water 2 min, add noodles, corn, carrot, cook 2 min. 3) Low: stir in seasoning, miso, soy, butter, sesame oil, ginger, garlic, chicken; simmer 30 sec. 4) Off heat: add spinach 20 sec until wilted. Top with halved egg, scallion, chili crisp, sesame.
Variations: A) Swap chicken for 80g firm tofu cubes. B) Add 1 tsp gochujang + 1/2 tsp sugar for spicy-sweet.
Tips: 1) Undercook noodles 30 sec; they finish in hot broth, not soggy. 2) Miso off boil keeps aroma rich. 3) Add 1 tsp lime if too salty."""


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(f"Recipe length {len(RECIPE)} outside 1-1000")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
