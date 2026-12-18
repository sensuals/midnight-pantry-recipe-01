import os

# Midnight pantry rescue card: crisp spam rice, exact ratios, one pan.
CARD = """CRISPY SPAM RICE, JAMMY EGG (1 cook, 12 min, 1 pan)
Salty, crisp, steaming.

PANTRY
100g canned spam, cut in 1cm cubes; 250g microwave rice pouch;
1 egg; 2 tbsp oil, divided; 1 tsp soy sauce; 1 tsp sugar;
1/2 tsp chili flakes; 1 tsp sesame oil; 1 tbsp mayonnaise;
1 tsp vinegar; 1/4 tsp black pepper. No added salt.

METHOD
1. Medium-high: 1 tbsp oil, spam in one layer, 4 min, turning
once, until deep brown and crisp. Lift out.
2. Same pan, remaining oil. Squeeze pouch to break clumps, tip
rice in, spread flat. Leave 2 min for a crisp bottom.
3. Drizzle soy and sugar over rice; toss 60 sec until glossy.
Return spam, scatter chili, toss 30 sec more.
4. Push rice aside, crack in egg, cover pan 2 min: set white,
jammy yolk. Off heat: sesame oil, pepper, mayo loosened
with vinegar in ribbons. Break yolk over everything.

PRO TIP: Sugar last, not first: it caramelises on hot rice
in 60 seconds; earlier, it burns before the spam crisps.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD)
