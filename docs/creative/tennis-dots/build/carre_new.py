# Square-stone (Carré) colours for the dotted 22 packs that are squares, 5 Dec 2026. The owner corrected the "twisted"
# reading: the 22 line differs only in stone shape (small round, square, oval, baguette). Shrinking a known square Carré
# photo to the pack photo's scale gives the same zigzag that was misread as a twist, so the black, dark red and lilac packs
# are this square line in new colours (the green pack matches the live Emerald Carré). Photos are the four Emerald Carré
# listing photos with only the stones recoloured, by ../../aditya-bracelets/build/recolour_carre.py's method (no credits).
# Usage: python3 -I carre_new.py   -> carre/<colour>-0N.jpg (1288 x 1600, the Emerald frames' order: H, W1, W2, M)
import os, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("rc", os.path.join(H, "../../aditya-bracelets/build/recolour_carre.py"))
RC = importlib.util.module_from_spec(s); s.loader.exec_module(RC)
# (L, C, hue, lightness contrast) in the listing's light. Read against the green pack under the same light in the pack
# photo: black as dark as the navy round pack, dark red a little darker than the green and warm, lilac much lighter.
TARGETS = {"noir": (10, 2, 280, 0.55), "bordeaux": (22, 34, 30, 0.8), "lilac": (64, 22, 316, 0.58)}
if __name__ == "__main__":
    out = os.path.join(H, "carre"); os.makedirs(out, exist_ok=True)
    for name, tg in TARGETS.items():
        for i, p in enumerate(RC.SRC, 1):
            RC.recolour(p, tg).save(os.path.join(out, f"{name}-0{i}.jpg"), quality=93, subsampling=0)
        print(name)
