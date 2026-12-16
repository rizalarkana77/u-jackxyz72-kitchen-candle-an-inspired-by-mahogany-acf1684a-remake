import os

ENTRY = """Frosted Woods Kitchen Candle (original inspired-by blend)

For one 240 ml jar you need 220 g soy-coconut wax, 18 g fragrance oil (8.2% load), and a 4 g braided cotton wick sized for a 75 mm jar. Blend from public notes only: 8 g rich mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender. My own ratio, not a proprietary formula.

1. Glue the wick to the jar centre and hold it upright with a clothespin.
2. Melt wax in a jug in simmering water to 70C; never over direct flame.
3. Take the jug off the heat, let it cool to 58C, add the 18 g blend, and stir slowly two minutes so the oil binds.
4. At 52C pour in a thin stream, leaving 12 mm headspace. Tap the jar gently to release bubbles.
5. Cool undisturbed 24 hours, trim the wick to 6 mm, then cure 10 days before the first burn for a fuller throw.

Safety: burn on a heat-proof tray, away from curtains and drafts, never unattended, and stop when 12 mm of wax remains."""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
