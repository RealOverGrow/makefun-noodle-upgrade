"""One Pack, One Seriously Upgraded Bowl - make.fun entry.

Writes the complete upgraded instant-noodle recipe (exact amounts,
step-by-step cooking with times and heat, two variations, three tips)
as a single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""

import os

RECIPE = (
    "Upgrade one pack of instant noodles into a rich, balanced bowl: "
    "whisk 1 tbsp soy sauce, 1 tsp sesame oil, 1 tsp chili crisp, "
    "1/2 tsp sugar and 1 minced garlic clove into the seasoning "
    "(broth boost); boil 500 ml water, cook the noodles 2 min on "
    "medium-high, then add 100 g thinly sliced chicken (or 100 g "
    "firm tofu) and simmer 2 min; add 1 handful (about 50 g) sliced "
    "mushrooms and 1 handful (about 40 g) baby spinach, cook 1 min, "
    "then crack in 1 egg and poach 2 min on low heat until the "
    "white sets; drain most of the water, leaving 150 ml, stir in "
    "the boosted seasoning and 1 tbsp butter off the heat, top with "
    "1 sliced spring onion, 1 tsp toasted sesame seeds and a "
    "squeeze of lime; variations: swap the chicken for 80 g shrimp "
    "with a pinch of curry powder, or go creamy with 2 tbsp peanut "
    "butter whisked into the broth; tips: never cook the noodles "
    "past 3 min total, keep the broth to 150 ml so it stays rich, "
    "and add the egg last so it stays jammy, not rubbery."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print("Wrote", path)


if __name__ == "__main__":
    main()
