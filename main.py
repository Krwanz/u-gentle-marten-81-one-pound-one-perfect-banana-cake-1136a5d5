#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe to entry.txt in the
directory named by MAKEFUN_OUTPUT_DIR (default /output). Deterministic:
the same fixed text is written on every run, in seconds.
"""
import os

RECIPE = """ONE-POUND BANANA CAKE -- moist, tall, deeply banana.

Cream 1 lb (454 g) butter, softened, with 1 lb (454 g) sugar until pale, 4 minutes. Beat in 1 lb (454 g) eggs, one at a time, then 1 lb (454 g) mashed very ripe bananas and 1 tsp vanilla. Fold in 1 lb (454 g) flour, 2 tsp baking powder and 1/2 tsp salt until just combined -- do not overmix. Spoon into a greased 9-inch pan. Bake at 350F (175C) for 55-60 minutes, until a skewer comes out clean and the top springs back. Cool 15 minutes in the pan, then on a rack.

Variations: Chocolate swirl -- ribbon 100 g melted dark chocolate through the batter before baking. Walnut crumble -- scatter 80 g chopped walnuts in 2 tbsp brown sugar on top.

Tips: Moist crumb -- use black-spotted bananas; stop mixing once the flour disappears. Even rise -- use room-temperature butter, eggs and bananas; bake on the middle rack. Banana flavour -- roast the bananas at 300F (150C) for 15 minutes first; warm caramelised banana tastes twice as strong."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print("wrote %s (%d characters)" % (path, len(RECIPE)))

if __name__ == "__main__":
    main()
