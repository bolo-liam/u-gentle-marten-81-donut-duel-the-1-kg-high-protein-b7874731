"""Muscle Donut: Greek-yogurt lemon-zest donuts from 1 kg high-protein flour.

Writes the complete recipe to /output/entry.txt (gate: 1-1000 chars UTF-8).
Stdlib only; no network, no secrets.
"""

import os

RECIPE = """MUSCLE DONUT - Greek-Yogurt Lemon-Zest Donuts

Zesty, protein-packed donuts with a soft yogurt crumb.

DOUGH: 1 kg high-protein flour, 14 g dry yeast, 110 g sugar, 3 eggs, 340 ml warm milk (38C), 250 g Greek yogurt, 100 g butter, 15 g salt, zest of 3 lemons.

1. Bloom yeast in warm milk + 1 tbsp sugar, 10 min until foamy. Mix flour, salt, sugar; add eggs, yogurt, zest and yeast mix.
2. Knead 12 min until smooth. Work in soft butter; knead 6 min more until elastic. Cover; proof 75 min at 28C until doubled.
3. Roll 2 cm thick; cut 9 cm rings. Rest 35 min until puffy.
4. Fry at 180C, 45-60 sec a side, golden. Drain on a rack.

TOPPINGS: (1) Lemon glaze: 100 g icing sugar + 3 tbsp lemon juice. (2) Yogurt dip: 150 g yogurt + 2 tbsp honey + toasted pistachios.

TIPS: (1) Fry 3-4 at a time so oil stays hot and donuts stay light, not greasy. (2) Proof until dough springs back slowly; under-proofed donuts stay dense. (3) Glaze while warm, rest 10 min; the coating sets and crumb stays soft."""

def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE.encode('utf-8'))} bytes, {len(RECIPE)} chars)")

if __name__ == "__main__":
    main()
