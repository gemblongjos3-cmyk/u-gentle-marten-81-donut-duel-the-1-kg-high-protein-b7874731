"""Entry for make.fun's "Donut Duel: The 1 kg High-Protein Recipe" bounty.

The program writes a complete 1 kg high-protein donut recipe to
/output/entry.txt.
"""

import os

ENTRY = """1kg High-Protein Donut Duel — 24 donuts.
Dough: 1000g high-protein flour, 550ml warm milk, 100g sugar, 15g salt, 12g instant yeast, 80g soft butter, 2 eggs, 1 tsp vanilla.
1. Mix flour, sugar, yeast, salt. Add milk, eggs, vanilla; knead 10 min until smooth. 2. Work in butter; knead 5 min more. 3. Rest 30 min. 4. Rise 60 min until doubled. 5. Roll 1.5cm thick, cut 8cm rings, rest 30 min. 6. Fry at 175C, 60-90 sec per side until golden. 7. Drain, cool 5 min.
Toppings: (a) cinnamon sugar — 150g sugar + 2 tsp cinnamon, toss warm. (b) chocolate glaze — 150g dark chocolate + 60ml cream, dip and set.
Tips: knead fully or strong flour turns tough; rest relaxes gluten so rings hold shape; fry at 175C — hotter burns the outside before the inside cooks."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning recipe, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
