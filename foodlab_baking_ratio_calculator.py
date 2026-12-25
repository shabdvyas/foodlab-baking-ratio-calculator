FORMULAS = {
    "Country Sourdough": {"flour": 100, "water": 75, "starter": 20, "salt": 2.0},
    "Soft Sandwich Loaf": {"flour": 100, "water": 58, "milk": 10, "butter": 6, "sugar": 5, "yeast": 1.2, "salt": 1.8},
    "Ciabatta": {"flour": 100, "water": 85, "olive oil": 4, "yeast": 0.8, "salt": 2.2},
    "Brioche": {"flour": 100, "egg": 45, "butter": 40, "milk": 12, "sugar": 12, "yeast": 1.5, "salt": 2.0},
}
LIQUIDS = {"water", "milk", "egg", "starter"}

def hydration(formula):
    # starter counts half flour / half water; egg is ~75% water
    water = formula.get("water", 0) + formula.get("milk", 0) * 0.87 \
        + formula.get("egg", 0) * 0.75 + formula.get("starter", 0) * 0.5
    flour = 100 + formula.get("starter", 0) * 0.5
    return water / flour * 100

def scale(formula, target_g):
    total_pct = sum(formula.values())
    flour_g = target_g / total_pct * 100
    return {k: flour_g * v / 100 for k, v in formula.items()}

def crumb(h):
    return ("tight, sliceable crumb" if h < 62 else "soft open crumb" if h < 72
            else "open airy crumb" if h < 82 else "very open, custardy crumb - handle gently")

def main():
    for name, formula in FORMULAS.items():
        h = hydration(formula)
        weights = scale(formula, 900)
        print(f"{name}: hydration {h:.0f}% -> {crumb(h)}")
        print("   900 g dough:", ", ".join(f"{k} {v:.0f}g" for k, v in weights.items()))
    print("\nBaker's %: every ingredient is a percentage of flour weight,")
    print("so any batch size is one multiplication away.")

if __name__ == "__main__":
    main()
