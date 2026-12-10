"""Write the donut recipe entry (gate: 1-1000 characters)."""

from pathlib import Path

ENTRY = """Tangzhong brown-butter vanilla donuts (12 rings, ~2h15)
Dough: 500 g bread flour, 260 g milk, 60 g sugar, 7 g instant yeast, 1 egg (50 g)+1 yolk (18 g), 8 g salt, 10 ml vanilla, 1 lemon's zest, 60 g soft butter. Glaze: 240 g icing sugar, 45 g milk, 30 g butter, 5 ml vanilla, 5 g lemon juice, pinch salt. Fry: 1.5 L neutral oil.
1) Tangzhong: whisk 25 g flour + 125 g milk in a pan to 65C, thick; cool 10 min. 2) Add rest of flour and milk (35C), sugar, yeast, egg, yolk, vanilla, zest; mix 3 min, rest 15 min. Add salt, knead 5 min, then butter spoon by spoon; knead 6-8 min till windowpane-thin. 3) Proof at 24-26C, 60-75 min, till doubled. Roll 1.2 cm thick; cut 12 rings (8 cm, 3 cm holes) on parchment. Proof 30-40 min till puffy; a poke springs back slowly. 4) Brown glaze butter till nutty, cool 5 min, whisk glaze smooth. 5) Oil 5 cm deep at 175C; fry 3-4 at a time, 60-75 sec/side, deep golden with pale middle ring, oil back to 175C between batches. Drain 2 min, dip tops, set 10 min.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): verified tangzhong ratio,
# proof cues (poke test), fry temperature and per-side timing all fit the
# 1000-char gate with exact gram amounts. Recipe kept as written.
