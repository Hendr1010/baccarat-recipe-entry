"""Baccarat Rouge 540: Write the Home Recipe (make.fun).

Writes one short original inspired-by DIY recipe to /output/entry.txt.
Stdlib only, deterministic output.
"""

import os

RECIPE = """Baccarat Rouge 540 at home — inspired-by blend (10 ml EDP, 16% concentrate).

Concentrate (~1.6 ml / 32 drops; mix in this order, base first):
Base: ambroxan 10% — 6 drops; cedarwood oil — 4; fir balsam absolute — 3; oakmoss absolute 10% — 2.
Heart: amberwood accord — 4 drops; ambergris tincture 3% (or grey-amber accord) — 3.
Top: saffron infusion (0.1 g threads steeped in 10 ml alcohol, 1 week) — 5; jasmine absolute — 3.
Sweet lift: sugar-cane accord / ethyl maltol 10% — 2 drops.

Dilute: add 8.4 ml perfumer's alcohol (190 proof). Shake, rest 24 h, then macerate 4 weeks cool and dark, shaking weekly. Ready when the alcohol edge is gone and the scent smells round, sweet and woody.

Wear: 2 sprays on warm skin; lasts 8+ h. Store upright, dark and cool; use within 12 months. Buy: Perfumer's Apprentice, Eden Botanicals (ambroxan, absolutes, alcohol); saffron at a spice shop. Patch-test first — jasmine and oakmoss can irritate skin; skip oakmoss if unsure.
"""


DROPS = {"ambroxan 10%": 6, "cedarwood": 4, "fir balsam": 3, "oakmoss 10%": 2,
         "amberwood": 4, "ambergris 3%": 3, "saffron infusion": 5,
         "jasmine": 3, "sugar-cane / ethyl maltol 10%": 2}
ALCOHOL_ML = 8.4


def verify_formula() -> None:
    """Check the recipe arithmetic before writing: drops must add up and
    concentrate + alcohol must make exactly 10 ml at 16%."""
    total_drops = sum(DROPS.values())
    concentrate_ml = total_drops / 20.0  # ~20 drops per ml
    total_ml = concentrate_ml + ALCOHOL_ML
    if total_drops != 32 or abs(concentrate_ml - 1.6) > 1e-9:
        raise SystemExit(f"drop count {total_drops} != 32 (concentrate {concentrate_ml} ml)")
    if abs(total_ml - 10.0) > 1e-9 or abs(concentrate_ml / total_ml - 0.16) > 1e-9:
        raise SystemExit(f"dilution off: {concentrate_ml} ml + {ALCOHOL_ML} ml = {total_ml} ml")


def main() -> None:
    verify_formula()
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry length {len(text)} chars, must be 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
