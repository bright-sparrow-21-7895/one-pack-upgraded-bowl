"""Write an upgraded instant noodle recipe to /output/entry.txt.

One pack of instant noodles, lifted with a miso-butter broth boost,
seared chicken, mushrooms and a jammy egg. The recipe gives exact
amounts for the broth, protein, vegetables, egg and toppings, timed
steps with heat levels, two variations and three tips, all inside
the 1000-character gate.
"""

import os

RECIPE = """MISO-BUTTER MIDNIGHT RAMEN — one pack, one bowl.

BROTH BOOST: 1 tbsp white miso, 1 tbsp butter, 1 tsp soy sauce, 1/2 tsp chili crisp, 1 tsp sesame oil, 1 tsp rice vinegar, and the packet.
PROTEIN: 100g chicken thigh, thin-sliced, seared 2 min a side.
VEGETABLES: 60g mushrooms, sliced; 1 spring onion.
EGG: 1 egg, boiled 6.5 min, halved.
TOPPINGS: 1 tbsp sesame seeds, 1 tsp chili crisp, lime wedge.

1. Boil 500ml water; cook noodles 2 min, drain, keep 150ml broth.
2. Melt butter on medium; fry mushrooms 2 min.
3. Add broth, miso, soy, chili crisp; simmer 2 min.
4. Add noodles and chicken; cook 1 min, tossing to coat.
5. Off heat, stir in sesame oil and vinegar; top with egg, onion, sesame, lime.

VARIATIONS: Swap chicken for 120g tofu, pan-fried 3 min; or add 1 tbsp peanut butter and lime for a satay twist.
TIPS: Cook noodles apart so the broth stays rich. Add vinegar last to keep it bright. Serve at once — noodles go soggy in 3 minutes."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
