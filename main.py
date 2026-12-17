import os

ENTRY = """Velvet Lobby - Vanilla-Coffee Simmer Jar
100 g batch (% = grams): 38 cracked medium-roast beans, 23 toasted
rice, 14 vanilla sugar, 9 dried orange peel, 8 cocoa nibs, 4 cinnamon
bark, 3 cracked cardamom, 1 vanilla-pod seeds.
1. Toast rice dry 4 min to pale gold; cool.
2. Crack beans into halves, never powder: powder turns ashy, halves
release slowly and stay round.
3. Mix, seal 24 h; rice drinks in the oils as a slow-release base,
and the jar keeps sealed for a month.
4. Simmer 25 g in 500 ml water, lid ajar, lowest heat 20 min, never
boiling. Room only, not for skin or eating; never leave unattended.
Scent: orange-cardamom lift, vanilla cream over deep roast coffee, dry
cocoa-cinnamon finish - a quiet hotel lobby by a patisserie at opening,
warm and polished, never sugary or burnt.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
