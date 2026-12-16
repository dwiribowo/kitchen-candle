import os
TEXT = """Mahogany Teakwood-Inspired Candle (original blend, public notes only)

One 220 ml jar candle. Need: 184 g soy-coconut wax, 16 g fragrance (8% load), one cotton CD-12 wick (about 1 g, for a 70 mm jar), wick sticker, centering bar.
Blend: 6 g rich mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender. Batch total 200 g.

1. Stick wick to jar centre, hold upright with the bar, warm jar gently.
2. Melt wax in a double boiler to 75 C, never direct heat; remove from heat.
3. At 65 C add fragrance, stir slowly 2 minutes to bind it without bubbles.
4. At 57 C pour slowly down the jar side, tap out bubbles, leave 24 hours.
5. Trim wick to 5 mm; cure 7 days so the woods settle and lavender stays a cool top note. First burn: let the melt pool reach the jar edge (about 2 hours) to prevent tunnelling.

Safety: burn on a heatproof surface away from drafts, curtains, kids and pets; never unattended; max 4 hours per burn; stop with 10 mm wax left.
"""
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
