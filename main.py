#!/usr/bin/env python3
"""Golden-Yolk Wok Rice: a seriously upgraded fried rice recipe.

Writes the complete recipe as one text to /output/entry.txt (the gate
wants UTF-8 text of 1 to 1000 characters). Run with: python3 main.py
"""

import os

RECIPE = """Golden-Yolk Wok Rice, serves 2.
Sauce: 1 tbsp soy, 1 tsp fish sauce, 1 tsp Shaoxing, 1 tsp sugar, 1/2 tsp white pepper.
Protein: 120 g char siu, diced; 8 prawns, peeled.
Vegetables: 80 g charred corn, 60 g peas, 3 spring onions.
Egg: 2 - 1 yolk tossed through the rice, 1 whole egg for ribbons.
Aromatics: 4 garlic cloves; 1 tbsp ginger; 2 tbsp oil.
1. Toss cold rice with the yolk till each grain shines, 30 sec.
2. Wok on high 2 min till smoking; fry pork and prawns, 90 sec.
3. Garlic and ginger 20 sec, then corn and peas, 1 min.
4. Push aside, scramble egg to ribbons, 30 sec, fold in.
5. Add rice, sauce round the wok edge, toss on high 2 min.
6. Press flat, rest 90 sec for a golden crust, break up, top with spring onions and chilli-crisp butter.
Swap: crisp-fried spam for the pork; or 150 g smoked tofu plus a third egg.
Tips: 1) Day-old rice, fridge-cold, loosened by hand - warm rice steams and clumps. 2) Sauce round the wok edge, never on the rice. 3) Don't stir in the 90-sec press."""



def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)
    print(RECIPE)
    print("---")
    print("chars:", len(RECIPE))


if __name__ == "__main__":
    main()
