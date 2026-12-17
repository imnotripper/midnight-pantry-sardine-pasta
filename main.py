"""Midnight Pantry Rescue Recipe Cards entry.

Writes one 914-character recipe card to /output/entry.txt: a sardine-tomato
pasta built entirely from cupboard staples, with exact ratios, a five-step
method and one pro tip. Stdlib only; no network, no input.
"""
import os

CARD = 'Midnight Sardine-Tomato Pasta — 1 pan, 12 min, serves 1\nYou need: 90g spaghetti; 1 tin sardines in oil (100g drained; save oil); 1 tbsp tomato paste; 2 garlic cloves, sliced; 1/2 tsp chilli flakes; 1 tsp lemon juice or vinegar; 2 tbsp breadcrumbs; salt, pepper.\nRatio: pasta : sardine : tomato paste = 90 : 100 : 15g.\n1. Boil pasta in salted water, 1 minute under packet time. Save 120ml pasta water.\n2. Medium heat: 1 tbsp sardine oil + breadcrumbs, stir 2 min until golden; set aside.\n3. Same pan, low-medium: rest of the oil, garlic, chilli 45 seconds; tomato paste 90 seconds until brick-red.\n4. Add sardines in big flakes, 1 minute. Add pasta + 80ml pasta water; toss 60-90 seconds until glossy, more splashes if dry.\n5. Off heat: lemon, pepper, taste for salt. Top with crisp crumbs.\nPro tip: dark-fried tomato paste gives sauce depth, crumbs fried in sardine oil give crunch — one pan, nothing extra to buy.'


def main() -> None:
    """Write the recipe card (914 chars, inside the 600-950 band)."""
    assert 600 <= len(CARD) <= 950, len(CARD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CARD + "\n")


if __name__ == "__main__":
    main()
