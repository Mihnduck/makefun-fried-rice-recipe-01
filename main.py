#!/usr/bin/env python3
"""Carbonara Wok Fried Rice — make.fun one-line recipe entry.

Writes the original one-line recipe to /output/entry.txt. Deterministic,
no network, no input, no secrets.

The entry is one line of plain text that carries the whole brief: exact
amounts for the sauce (yolk-pecorino paste), the protein (guanciale), the
vegetables (spring onions, peas), the egg and the aromatics (garlic);
step-by-step cooking with times and heat levels; two variation ideas; and
three tips for grains that stay separate, smoky and never soggy.

The recipe text is assembled from named sections so each part of the brief
can be checked on its own; the joined output is byte-identical to the
original single-line entry.
"""
import os

# --- Recipe sections (joined with single spaces into one line) ---

TITLE = "Carbonara Wok Fried Rice:"

SAUCE = (
    "whisk 2 egg yolks, 30g pecorino and 1 tsp cracked black pepper "
    "into a thick golden paste;"
)

PROTEIN = (
    "crisp 80g diced guanciale in 1 tbsp oil over medium-high heat "
    "for 3 minutes, lift it out and keep the fat;"
)

AROMATICS_AND_VEG = (
    "fry 2 minced garlic cloves, 3 sliced spring onions and 100g peas "
    "for 1 minute;"
)

RICE_AND_HEAT = (
    "add 300g cold day-old rice, press it flat and leave it untouched "
    "on high heat for 2 minutes to catch smoky wok hei, then toss "
    "for 2 minutes;"
)

FINISH = (
    "take the pan OFF the heat and fold in the yolk paste, the guanciale "
    "and 2 tbsp hot water until glossy and creamy; finish with lemon "
    "zest, extra pecorino and chilli flakes."
)

VARIATIONS = (
    "Variations: swap guanciale for smoked bacon with a pinch of smoked "
    "paprika, or go meat-free with chestnut mushrooms and smoked tofu."
)

TIPS = (
    "Tips: always start with cold day-old rice, never crowd the wok, "
    "and never add the egg over direct heat — or you get scrambled egg, "
    "not carbonara."
)

ENTRY = " ".join(
    [TITLE, SAUCE, PROTEIN, AROMATICS_AND_VEG, RICE_AND_HEAT, FINISH,
     VARIATIONS, TIPS]
)


def check_entry(text: str) -> None:
    """Runtime self-check: fail loudly if the entry violates the bounty gate."""
    if not text.strip():
        raise SystemExit("ENTRY GATE VIOLATION: entry is empty or only whitespace.")
    if "\n" in text:
        raise SystemExit("ENTRY GATE VIOLATION: entry must be a single line.")
    if len(text) < 100:
        raise SystemExit(
            f"ENTRY GATE VIOLATION: entry is only {len(text)} chars, "
            "too short to carry the full recipe brief."
        )


def main() -> None:
    check_entry(ENTRY)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
