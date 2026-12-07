#!/usr/bin/env python3
"""Soto Ayam Lamongan - one concrete Indonesian recipe, written to /output/entry.txt."""
import os

RECIPE = """Soto Ayam Lamongan (East Java)

For 4: 500g chicken thighs, 2L water, 3 tbsp oil, 4 garlic cloves, 6 shallots, 3cm ginger and turmeric, 2cm galangal, 3 candlenuts, 2 lemongrass, 3 lime leaves, 1 tsp coriander, 1/2 tsp pepper, 1 tsp salt, 1 tsp sugar, 100g each vermicelli, bean sprouts, cabbage, 2 boiled eggs, fried shallots, 1 lime, sambal, kecap manis.

1. Simmer chicken in water 30 min, medium heat, till cooked; lift out, shred, keep broth.
2. Grind garlic, shallots, ginger, turmeric, galangal, candlenuts to a paste; fry in oil 5 min until fragrant. Add bruised lemongrass and lime leaves; fry 1 min.
3. Stir paste into broth with coriander, pepper, salt, sugar; simmer 10 min. Taste: salty, warm, sour.
4. Soften vermicelli in hot water 3 min; drain.
5. Bowl vermicelli, cabbage, sprouts, chicken; ladle over hot broth; top with egg, fried shallots, lime, sambal, kecap manis.

Turmeric and lemongrass scent the steam; tender chicken, crisp sprouts, warm and bright in every spoonful."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
