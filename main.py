#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the complete upgraded instant-noodle recipe to /output/entry.txt.
Pure stdlib. The text is the whole entry (gate: 1-1000 UTF-8 chars).
"""

import os

ENTRY = """CHILLI-LIME CHICKEN NOODLES

Base: 1 pack instant chicken noodles (80 g) + sachet.
Broth: 500 ml water, 1 tsp stock powder, 1 tsp soy sauce, 1 tsp chilli crisp, 1/2 tsp sesame oil, juice of 1/2 lime.
Protein: 80 g chicken thigh, thin-sliced.
Veg: 1 spring onion (sliced), 40 g baby spinach, 30 g sweetcorn.
Egg: 1 egg, soft-boiled 6 min, peeled, halved.
Top: 1 tsp sesame seeds, chilli flakes.

1. Boil 500 ml water on high; stir in stock powder and soy sauce.
2. Add noodles and chicken; cook 2 min on medium-high.
3. Add spinach, corn; cook 1 min. Off heat, stir in sesame oil, chilli crisp, lime.
4. Rest 1 min, pour into a warm bowl, top with egg, sesame, spring onion.

Variations: (1) Tofu: 80 g firm tofu + 1 tsp miso instead of chicken. (2) Swap lime for 1 tsp rice vinegar + 20 g mushrooms.
Tips: (1) Undercook noodles by 1 min; they finish in the hot broth. (2) Add the sachet off the boil so its flavour stays bright. (3) Warm the bowl first; a cold bowl cools broth and softens noodles."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
