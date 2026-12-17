import os

# Midnight pantry rescue card: one pot, cupboard staples, exact ratios.
CARD = """ONE-POT PASTA E CECI (1 cook, 16 min)

PANTRY
80g ditalini or small shells; 240g canned chickpeas, drained,
liquid kept; 1 tbsp olive oil; 2 garlic cloves, sliced;
1 tbsp tomato paste; 1/2 tsp dried rosemary, crushed;
1/2 tsp chili flakes; 400ml water; 1/2 tsp salt;
1 tsp vinegar; 1/4 tsp black pepper; 15g grated parmesan.

METHOD
1. Medium heat: oil, garlic, rosemary and chili 60 sec,
until fragrant and garlic is pale gold.
2. Stir in tomato paste; fry 2 min until brick-red and sweet.
3. Add chickpeas, their liquid, water and salt. Mash a third
of the chickpeas against the pot; simmer 3 min.
4. Add pasta; simmer 7-8 min, stirring often, until just
tender and the soup coats a spoon. Splash in water if tight.
5. Off heat: vinegar, pepper, parmesan. Rest 2 min;
it thickens as it sits.

PRO TIP: Cook the pasta in the soup, not beside it. Its starch
plus mashed chickpeas make a creamy broth with no cream.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD)
