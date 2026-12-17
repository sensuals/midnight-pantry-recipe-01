import os

CARD = """Midnight pantry rescue card (draft)
Ingredients and method to follow.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD)
