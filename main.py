#!/usr/bin/env python3
"""Entry 3 for make.fun bounty u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.

Writes one complete classic banana pound cake recipe to /output/entry.txt.
Angle: chocolate-marble — cocoa marbled through the batter. A total reset
versus entries 1 and 2: no roasted bananas, no brown butter, no spiced crumb,
no cardamom, no orange. The recipe is embedded below and written unchanged.
"""

import os

RECIPE = """Chocolate-Marble Banana Pound Cake
1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs, very ripe bananas. Heat oven 170C (325F). Grease and line a 23 cm loaf tin. Mash bananas until smooth. Beat butter and sugar 5 min till pale. Beat in eggs one at a time, then bananas. Fold in flour and 1 tsp baking powder. Stir 3 tbsp cocoa into a third of the batter. Layer batters in alternating dollops; swirl a knife through once. Bake 60-65 min until a skewer comes out clean and the top springs back. Cool 15 min, turn out. Each slice: dark ribbons through golden, banana-scented crumb.
Variations: 1) Cream-cheese swirl: dollop sweetened cream cheese through the batter, no cocoa. 2) Espresso marble: stir 2 tbsp instant coffee into the cocoa.
Tips: 1) Moist crumb: stop folding once flour vanishes - overmixing toughens it. 2) Even rise: everything at room temperature; middle shelf, door shut until 45 min. 3) Banana flavour: use black-spotted bananas; pale ones taste of nothing."""


def main():
    # Mirror the sealed gate: UTF-8 text, 1 to 1000 characters, not only
    # whitespace. Fail loudly here instead of shipping an invalid entry.
    assert RECIPE.strip(), "recipe is empty"
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, cap is 1000"
    for probe in ("1 lb (454 g)", "Variations:", "Tips:",
                  "Moist crumb", "Even rise", "Banana flavour"):
        assert probe in RECIPE, f"recipe is missing {probe!r}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote /output/entry.txt ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
