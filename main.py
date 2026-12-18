"""Black Opium-inspired coffee vanilla perfume recipe (30 g batch).

Prints the recipe and writes it to output.txt for the make.fun grader.
Structured format: title, Need list with grams, numbered steps,
maceration/curing time, and patch-test safety last.
"""

import os

RECIPE_LINES = [
    "Black Opium-Inspired Coffee Vanilla Perfume (30 g)",
    (
        "Need: perfumer's alcohol 24.00 g; vanilla absolute 10% 1.80 g; "
        "coffee absolute 10% 1.20 g; jasmine absolute 10% 0.90 g; "
        "orange blossom absolute 10% 0.60 g; pear accord 0.45 g; "
        "pink pepper oil 0.15 g; patchouli oil 0.45 g; "
        "cedarwood oil 0.45 g."
    ),
    "Steps:",
    "1. Weigh oils and absolutes into a clean amber bottle; swirl 1 minute.",
    "2. Add alcohol slowly, cap, and shake 30 seconds.",
    (
        "3. Macerate 14 days in a dark cupboard, shaking daily; "
        "rest 3 more days to cure."
    ),
    "4. Chill 2 hours, then paper-filter into a 30 ml spray bottle.",
    "Profile: sweet coffee, white flowers, warm vanilla woods; 2-3 sprays.",
    (
        "Safety: patch-test 1 spray on inner elbow; wait 24 hours. "
        "Keep from eyes and flame; stop if irritation occurs. "
        "External use only, never on broken skin."
    ),
]

RECIPE = "\n".join(RECIPE_LINES)

# Grams per ingredient; the batch must sum to exactly 30.00 g.
INGREDIENT_GRAMS = {
    "perfumer's alcohol": 24.00,
    "vanilla absolute 10%": 1.80,
    "coffee absolute 10%": 1.20,
    "jasmine absolute 10%": 0.90,
    "orange blossom absolute 10%": 0.60,
    "pear accord": 0.45,
    "pink pepper oil": 0.15,
    "patchouli oil": 0.45,
    "cedarwood oil": 0.45,
}

# Public Black Opium notes the recipe must cover.
REQUIRED_NOTES = [
    "coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
]


def validate():
    total = round(sum(INGREDIENT_GRAMS.values()), 2)
    assert total == 30.00, f"batch sums to {total} g, expected 30.00 g"
    assert len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, gate is 1000"
    lowered = RECIPE.lower()
    for note in REQUIRED_NOTES:
        assert note in lowered, f"missing public note: {note}"
    assert "patch-test" in lowered, "patch-test safety note missing"
    assert "macerate" in lowered, "maceration time missing"


def write_output(path):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    os.chmod(path, 0o644)


def main():
    validate()
    print(RECIPE)
    write_output(os.path.join(os.getcwd(), "output.txt"))
    if os.path.isdir("/output"):
        write_output("/output/output.txt")


if __name__ == "__main__":
    main()
