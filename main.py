#!/usr/bin/env python3
"""Carbonara Wok Fried Rice — make.fun one-line recipe entry.

Writes the original one-line recipe to /output/entry.txt. Deterministic,
no network, no input, no secrets. The recipe is one line of plain text:
a complete fried-rice upgrade (sauce, protein, vegetables, egg, aromatics,
timed steps with heat levels, two variations, three anti-soggy tips).
"""
import os

ENTRY = "Carbonara Wok Fried Rice: whisk 2 egg yolks, 30g pecorino and 1 tsp cracked black pepper into a thick golden paste; crisp 80g diced guanciale in 1 tbsp oil over medium-high heat for 3 minutes, lift it out and keep the fat; fry 2 minced garlic cloves, 3 sliced spring onions and 100g peas for 1 minute; add 300g cold day-old rice, press it flat and leave it untouched on high heat for 2 minutes to catch smoky wok hei, then toss for 2 minutes; take the pan OFF the heat and fold in the yolk paste, the guanciale and 2 tbsp hot water until glossy and creamy; finish with lemon zest, extra pecorino and chilli flakes. Variations: swap guanciale for smoked bacon with a pinch of smoked paprika, or go meat-free with chestnut mushrooms and smoked tofu. Tips: always start with cold day-old rice, never crowd the wok, and never add the egg over direct heat — or you get scrambled egg, not carbonara."


def main() -> None:
    if "\n" in ENTRY:
        raise SystemExit("ENTRY GATE VIOLATION: entry must be a single line.")
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
