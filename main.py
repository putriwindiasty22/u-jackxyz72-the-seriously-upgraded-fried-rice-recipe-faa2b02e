#!/usr/bin/env python3
"""Write the Seriously Upgraded Fried Rice recipe to /output/entry.txt."""
import os

RECIPE = """SMOKY MISO-BUTTER FRIED RICE (serves 2)

Sauce: 1 tbsp white miso, 1 tbsp soy sauce, 1 tsp dark soy, 1 tsp honey, 1 tsp rice vinegar, 1/2 tsp smoked paprika. Protein: 150 g chicken thigh, diced. Veg: 80 g peas, 1 carrot diced, 3 spring onions. Egg: 2 eggs, beaten. Aromatics: 3 garlic cloves, 1 tbsp ginger, 1 chilli sliced.

1. Whisk sauce smooth. 2. Wok on high, 1 tbsp oil, fry chicken 3 min; set aside. 3. Add 1 tbsp butter, garlic, ginger, chilli; 30 sec. 4. Add 400 g cold day-old rice; press flat, fry 2 min untouched, toss 1 min. 5. Push aside, scramble eggs 1 min, fold in. 6. Add peas, carrot, chicken, sauce; toss 2 min on high.

Variations: (1) Prawn & lime: use 150 g prawns, finish with lime zest. (2) Mushroom: use 150 g shiitake + 1 tsp sesame oil.

Tips: (1) Cold day-old rice only - warm rice clumps. (2) Leave rice untouched in a ripping-hot wok for smoky wok hei. (3) Sauce in last - wet rice never crisps."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
