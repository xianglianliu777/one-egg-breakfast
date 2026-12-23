import os

TEXT = (
    "Slide an egg into sizzling chili crisp; fry until lacy edges crackle, then spoon the garlicky red oil over a jammy yolk. Breakfast gets crunch, heat, and a self-made sauce."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
