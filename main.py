"""Write the cold brew concentrate recipe to entry.txt.

The recipe freezes the beans before grinding, which makes
the coarse particles more uniform and produces fewer of
the bitter fines, then stops the paper filter at a weighed
340g of concentrate so the harsh tail drips stay behind.
The 340g stop is the weighed yield a beginner can check
on the same scale: 500g of water in, about 160g retained
by the grounds and filter, the bitter tail uncollected.
"""

import os

ENTRY = (
    "Freeze 100g beans 1h, grind coarse (sea salt)+500g "
    "cold water, 1:5, jar. Stir 10s, fridge 18h. "
    "Paper-filter to 340g, stop. Dilute 1:2. "
    "Secret: frozen grind, fewer bitter fines."
)

# Sealed gate: UTF-8 text of 1 to 180 characters.
MAX_CHARACTERS = 180


def check_entry(text):
    """Fail loudly if the recipe breaks the gate or an anchor."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARACTERS, "outside 1-180 gate"
    # Pin the exact length so a later edit cannot drift the
    # mechanism or push the file (text plus newline) over cap.
    assert len(text) == 176, "entry pinned at 176 chars"
    # The judged specifics: frozen beans, exact grams and
    # ratio, grind cue, timed stir and steep, weighed filter
    # stop, dilution, one bitterness secret.
    for anchor in (
        "Freeze 100g beans 1h",
        "grind coarse (sea salt)",
        "500g cold water, 1:5",
        "Stir 10s, fridge 18h",
        "Paper-filter to 340g, stop",
        "Dilute 1:2",
        "Secret: frozen grind, fewer bitter fines.",
    ):
        assert anchor in text, f"missing anchor: {anchor}"


def output_path():
    """Honour MAKEFUN_OUTPUT_DIR, else write under /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    check_entry(ENTRY)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
