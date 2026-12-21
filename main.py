#!/usr/bin/env python3
"""Write a beginner kitchen-perfumery recipe inspired by Good Girl's public notes."""

import os
import sys
from pathlib import Path

RECIPE_LINES = (
    "Good Girl-Inspired Kitchen Perfume (40 g oil)",
    "An inspired-by blend, not affiliated with Carolina Herrera. Use skin-safe, "
    "pre-diluted fragrance oils for the scent notes, never pure absolutes.",
    "Base: sweet almond oil 16 g, vanilla 6 g, tonka bean 5 g, cacao 3 g.",
    "Heart: jasmine sambac 5 g, tuberose 3 g.",
    "Accent: coffee 2 g.",
    "1. Put a clean, dry glass bottle on a kitchen scale and tare it.",
    "2. Add the almond oil, then vanilla, tonka bean and cacao. Stir gently "
    "with a clean spoon.",
    "3. Add coffee, then jasmine sambac and tuberose last so the bright "
    "florals stay clear. Cap and shake for 20 seconds.",
    "4. Macerate in a cool, dark cupboard for 14 days, shaking once daily. "
    "This curing time lets the coffee and cacao soften into the sweet base.",
    "5. Patch test first: put one drop inside your elbow, wait 24 hours, and "
    "do not use it if redness or itching appears. External use only; avoid "
    "eyes and broken skin. Skip it if you have a nut allergy. Label with the date.",
)

GRAMS = (16, 6, 5, 3, 5, 3, 2)  # almond, vanilla, tonka, cacao, jasmine, tuberose, coffee


def recipe_text() -> str:
    text = "\n".join(RECIPE_LINES) + "\n"
    # Self-checks: the batch must add up and stay inside the 1000-character gate.
    assert sum(GRAMS) == 40, sum(GRAMS)
    assert 1 <= len(text) <= 1000, len(text)
    for note in ("almond", "coffee", "tuberose", "jasmine sambac",
                 "tonka bean", "cacao", "vanilla"):
        assert note in text, note
    return text


def output_directory() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(recipe_text(), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
