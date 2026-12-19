# Size-guide cards, 15 Dec 2026, in the house formats (../../size-cards/build/cards.py, ../../aditya-jewellery/build/sizeguide.py).
#   Oval Duet Ring: a closed band now stocked in US 6, 7 and 8 (4 of each per colour), so only those three boxes are shaded and the
#   "to confirm" of the 31 Oct card goes.
#   Two-Tone Heart Snake Chain: the hearts are about 10 mm (0.107 of the neck's width on the owner's worn photo), not the 7 mm of the
#   7 Nov card; 16 Dec: the owner had the necklace made 15% smaller on the worn photos, so the card says about 8.5 mm (10 x 0.85);
#   the length stays "about 42 cm" (the supplier gives none; the footnote says it is approximate).
# Usage: python3 -I -B cards.py -> ../cards/<handle>-size-guide.jpg
import importlib.util, os
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "../cards"); os.makedirs(OUT, exist_ok=True)
s = importlib.util.spec_from_file_location("cards", os.path.join(H, "../../size-cards/build/cards.py"))
C = importlib.util.module_from_spec(s); s.loader.exec_module(C)
CARDS = {
    "oval-duet-ring": lambda: C.SGJ.ring("Oval Duet Ring", {"fit": ("6", "8"), "sizes": ["6", "7", "8"],
                                                            "line": "Closed band · US 6, 7 or 8"}),
    "two-tone-heart-snake-chain": lambda: C.necklace("Two-Tone Heart Snake Chain", [42], "About 42 cm · eleven hearts of about 8.5 mm",
                                                     "Chain length is approximate."),
}
if __name__ == "__main__":
    for h, f in CARDS.items():
        dst = os.path.join(OUT, f"{h}-size-guide.jpg"); f().convert("RGB").save(dst, quality=92); print(dst)
