#!/usr/bin/env python3
"""Donut Duel entry: writes the 1 kg high-protein donut recipe to /output/entry.txt."""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS (about 36)

DOUGH: 1000g high-protein flour, 12g instant yeast, 100g sugar, 18g salt, 3 eggs (150g), 420g warm milk (35°C), 80g soft butter.

1. Mix flour, yeast, sugar and salt. Add eggs and milk; knead 10 min until smooth. Add butter; knead 5 min more until elastic, glossy and passing the windowpane test.
2. Rest 10 min, then proof 60 min at 28°C until doubled.
3. Roll 1.5 cm thick, cut 8 cm rings, proof 30 min until puffy.
4. Fry in 2 L oil at 175°C, 60-90 sec per side, until deep golden-brown. Drain on a rack 5 min.

GLAZES: (A) Vanilla: 200g icing sugar, 45g milk, 5g vanilla. (B) Chocolate: 150g dark chocolate, 60g cream, 20g butter, melted. Dip the tops while warm so the glaze sets glossy.

TIPS: 1. Hold the oil at 175°C - cooler oil soaks in and turns the crumb greasy. 2. Proof until a gentle poke springs back in 2-3 seconds; under-proofed ones stay dense. 3. Glaze while warm and store airtight; a bread slice in the box keeps them soft till morning.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
