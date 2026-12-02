"""One Pound, One Perfect Banana Cake.

Writes the complete classic banana cake recipe to /output/entry.txt.
Deterministic, no network, no reads outside this repository.
"""

import os

RECIPE = """ONE POUND BANANA CAKE

Flour 1 lb (454 g), butter 1 lb (454 g), sugar 1 lb (454 g), eggs 1 lb (454 g, about 9), very ripe bananas 1 lb (454 g, about 4).

Heat the oven to 170°C (325°F). Butter and line a 23 cm tin.
1. Beat butter and sugar 4 minutes until pale and fluffy.
2. Beat in eggs one at a time, then fold in mashed bananas.
3. Fold in flour in two goes, just until no streaks remain.
Bake 60–70 minutes until deep golden and a skewer in the centre comes out with a few moist crumbs, never wet batter. Cool 15 min in the tin, then on a rack. Buttery crumb, caramelised crust, banana-toffee aroma.

VARIATIONS: Toasted walnut — fold in 100 g chopped walnuts. Chocolate swirl — marble in 60 g melted dark chocolate.

TIPS: Moist crumb — use bananas so ripe they smell like toffee; underripe fruit dries the cake. Even rise — cream butter and sugar until truly pale; don't open the oven before 45 minutes. Banana flavour — mash half smooth and dice the rest, so flavour runs through every bite."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
