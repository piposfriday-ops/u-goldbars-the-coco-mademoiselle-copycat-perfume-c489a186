import os

RECIPE = """Parisian Morning, a homemade perfume inspired by Coco Mademoiselle.

In a clean 30 ml spray bottle, pour 20 ml perfumer's alcohol (high-proof vodka works) and 2 drops of glycerin to help it last. Add essential oils: 8 drops sweet orange and 6 bergamot for the bright citrus top; 6 rose, 4 jasmine and 2 lychee fragrance oil for the floral heart; then 5 patchouli, 3 vetiver, 4 vanilla and 3 white musk fragrance oil for the warm base. Cap and swirl gently until blended. Rest the bottle in a dark cupboard for two weeks, shaking it every few days, then top up with 5 ml distilled water and rest two more days. It opens sparkling citrus over rose and jasmine, drying down to soft patchouli, vanilla and musk. Spray on pulse points; patch-test first."""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
