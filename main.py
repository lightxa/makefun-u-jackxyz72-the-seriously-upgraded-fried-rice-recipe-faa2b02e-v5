"""Tom Yum Firecracker Fried Rice: writes one complete recipe to entry.txt.

The upgrade is Bangkok street-stall heat: sour tom yum paste, bruised
lemongrass and torn makrut lime leaves, with prawns seared fast and lime
juice added off the heat so the brightness survives the wok.
"""
import os

TEXT = (
    "Tom Yum Firecracker Fried Rice — Bangkok street-stall heat\n"
    "Cold rice, one smoking wok, ten minutes to sour-spicy smoke.\n"
    "Sauce: 2 Tbsp tom yum paste, 1 Tbsp fish sauce, 1 tsp sugar, 1 Tbsp lime juice, "
    "1 tsp chilli jam. Protein: 150g prawns. Veg: 80g cherry tomatoes, 60g long beans, "
    "2 spring onions. Egg: 2 eggs, beaten. Aromatics: 2 lemongrass stalks, 3 lime leaves, "
    "3 garlic cloves, 1 red chilli.\n"
    "1. Wok hot, high, 1 Tbsp oil: prawns 90 sec a side; remove.\n"
    "2. Medium-high: lemongrass, lime leaves, garlic, chilli 30 sec.\n"
    "3. High: tomatoes and beans 1 min; push aside, scramble eggs 1 min.\n"
    "4. High: 300g cold rice in, flat, untouched 60 sec, toss 2 min till crisp.\n"
    "5. Sauce at the hot edge, toss 1 min; prawns, lime juice, spring onions off heat.\n"
    "Variations: 1) Chicken: 150g thigh for prawns, extra lime. 2) Veggie: 150g mushrooms, "
    "100g fried tofu.\n"
    "Tips: 1) Cold dry rice only. 2) Sauce at the edge, never pooled, so grains fry smoky. "
    "3) Lime juice last, off heat, or the brightness dies.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

