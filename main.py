import os

CARD = """ONE-POT CHICKPEA PASTA SOUP (PASTA E CECI) — 13 MIN, SERVES 1
No shop trip.

PANTRY
80g small pasta; 240g canned chickpeas, drained, liquid kept;
1 tbsp olive oil; 2 sliced garlic cloves; 1 tbsp tomato paste;
1 tsp dried rosemary; 1/2 tsp chili flakes; 500ml water;
1/2 tsp salt; 1 tsp vinegar or lemon; pepper;
15g grated cheese if you have it.

METHOD
1. Medium heat: oil, garlic, rosemary, chili, 60 seconds,
until fragrant, garlic pale gold.
2. Stir in tomato paste; fry 2 minutes until brick-red, sweet.
3. Add chickpeas, their liquid, water, salt. Mash a third
against the pot; simmer 3 minutes.
4. Add pasta; simmer 8-9 minutes, stirring often, until just
tender and soup coats a spoon. Splash in water if tight.
5. Off heat: vinegar, pepper, cheese. Rest 2 minutes;
it thickens as it sits.

PRO TIP: Cook pasta in the soup, not beside it. Its starch
and the mashed chickpeas make a creamy broth, no cream,
seasoned through every bite.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD)
