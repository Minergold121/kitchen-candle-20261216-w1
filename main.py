"""Write the kitchen candle recipe entry to /output/entry.txt."""

import os

RECIPE = """Mahogany Teakwood, Inspired-By Kitchen Candle (original blend, not the proprietary formula)

One 240 ml jar. Weigh: 200 g soy-coconut wax; 18 g fragrance (9% of wax) = 7 g mahogany + 6 g black teakwood + 3 g dark oak + 2 g frosted lavender oils; one CD-12 cotton wick (about 1 g) on a sticker tab. Deep woods lead; the small lavender dose stays frosty, never floral.

1. Stick the wick dead-centre in a clean, dry, heat-safe jar; hold it straight with a clothespin across the rim.
2. Melt wax in a pouring jug in a pan of simmering water (double boiler, never direct heat) to 75°C, stirring until clear.
3. Off heat, cool to 60°C, add the 18 g blend, stir slowly 2 minutes so it binds without bubbles.
4. At 55°C pour slowly, leaving 1 cm headspace; tap jar gently, then leave undisturbed 24 hours.
5. Trim wick to 5 mm; cure lidded 10 days before first burn for full, even scent throw.

Safety: burn on a heatproof surface away from drafts, never unattended, max 4 hours, stop with 1 cm wax left."""


def main() -> None:
    # Gate checks: the text must fit the 1000-character cap, and the
    # fragrance split must sum to the stated 18 g (9% of 200 g wax).
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert 7 + 6 + 3 + 2 == 18
    assert round(18 / 200 * 100) == 9
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
