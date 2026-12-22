import os

# Revised: technique first, then the yolk-as-sauce payoff in one breath.
LINE = (
    "Crack one egg into sizzling chili crisp, baste it with the spicy oil until the "
    "edges lace, then break the jammy yolk so it sauces every crunchy, fiery bite."
)

assert len(LINE) <= 180, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
print(len(LINE))
