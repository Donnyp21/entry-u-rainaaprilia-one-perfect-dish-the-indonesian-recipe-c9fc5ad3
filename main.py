#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes one concrete Indonesian recipe — Nasi Goreng, Indonesia's smoky
fried rice — to /output/entry.txt. Deterministic: the same text on every
run, no input, no network, no environment reads.
"""

import os

RECIPE = (
    "Nasi Goreng \u2014 Indonesia's smoky fried rice. Serves 2, one wok, 15 minutes.\n"
    "Day-old rice crackles in hot oil, kecap manis turns dark and sweet, sambal wakes it up; egg folds through it.\n"
    "400g cold day-old rice; 2 eggs; 150g chicken, diced; 3 shallots; 3 garlic cloves; 2 red chillies; 2 tbsp kecap manis; 1 tbsp soy sauce; 1 tsp sambal; 1 tsp shrimp paste; 2 tbsp oil; spring onion, cucumber, krupuk.\n"
    "1. Pound shallots, garlic, chillies and shrimp paste to a rough paste.\n"
    "2. Wok on high, oil shimmering; fry paste 1 min until fragrant and darkened.\n"
    "3. Add chicken, 2 min until opaque. Push aside; scramble eggs 30 sec.\n"
    "4. Add rice, kecap, soy, sambal; toss hard 3 min until grains separate and smell smoky. Look for: grains jumping, edges lightly charred.\n"
    "5. Taste for salty-sweet heat. Serve with spring onion, cucumber and krupuk.\n"
    "Swap: 150g prawns for chicken, 2 min until pink.\n"
    "Tip: rice must be cold and dry \u2014 fresh rice steams into mush. If it clumps, splash 1 tsp water and keep tossing."
)

OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
