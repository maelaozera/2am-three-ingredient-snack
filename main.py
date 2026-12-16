import os

LINES = [
    "Midnight Crispy Rice Melt",
    "Exactly 3 ingredients: 1 cup cold leftover rice, 1 egg,",
    "and 1/2 cup shredded cheddar or any melting cheese.",
    "Mash everything together in a bowl with a fork.",
    "Tip it into a hot nonstick pan and press flat into one pancake.",
]
LINES += [
    "Cook 3 minutes, until the bottom is deep golden and lacy at the edges.",
    "Flip once, cook 1 minute more, then slide it onto a plate.",
    "No oil or salt needed: the cheese brings both.",
    "Crisp, salty edges, a soft cheesy middle, one pan to wash.",
    "Eat it hot, in wedges, standing by the stove if you must.",
]

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(LINES) + "\n")
