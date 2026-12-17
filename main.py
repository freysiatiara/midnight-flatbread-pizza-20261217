import os

CARD = """NO-YEAST SKILLET FLATBREAD PIZZA (1 hungry cook, 12 minutes)
No bread, no oven, no yeast - just flour and a frying pan.
Base: 100g plain flour : 60ml warm water (5:3), 1/2 tsp baking powder, 1/4 tsp salt, 1 tsp oil. Self-raising flour? Skip the powder.
Top: 3 tbsp tinned chopped tomato, pinch each salt, sugar, dried oregano; 40g grated cheese, any kind; chilli flakes if you like heat.
1. Stir base into a shaggy ball, knead 1 minute until smooth; rest while a dry frying pan heats on medium.
2. Roll on a floured surface to a 20cm round, about 3mm thick.
3. Fry 90 seconds, until bubbles and brown spots appear. Flip; fry 60 seconds more.
4. Spread tomato thinly, scatter cheese, lid on, low heat, 2 minutes, until cheese melts and base crisps. Rest 1 minute, eat.
Pro tip: pre-cooking both sides before topping is the whole trick - sauce on raw dough makes a soggy middle; this stays crisp.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()
