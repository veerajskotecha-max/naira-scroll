# 13 Dec: redraws the bracelet size cards whose titles carry an em dash, which printed as a missing-glyph box (Velista has
# no dash; ../../size-cards/build/title.py now draws it). Same calls as build.py, confetti_carre.py and the 12 Dec Rivière
# cards; the script checks that nothing outside the title band changes before it writes a card.
# The four 4 mm Rivière cards of 12 Dec also lacked the house line "Measurements are approximate, give or take 1 mm." in
# their note, so they are redrawn with it (only their title and note bands may change).
# Usage: python3 -I recard_dash.py [--write]
import importlib.util, json, os, sys
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); SH = os.path.join(H, "../shopify")
s = importlib.util.spec_from_file_location("sg", os.path.join(H, "../../aditya-bracelets/build/sizeguide.py")); SG = importlib.util.module_from_spec(s); s.loader.exec_module(SG)
P = json.load(open(f"{SH}/listing.json"))["drafts"]
R4 = "Round stones about 4 mm. Measurements are approximate, give or take 1 mm."
CARDS = [(p["handle"], p["title"], 17.5, None, p["size_note"]) for p in P if "—" in p["title"]]
CARDS += [("confetti-carre-bracelet-silver", "Confetti Carré Bracelet — Silver", 16, (16, 19), "Square stones about 4 mm. Measurements are approximate, give or take 1 mm."),
          ("noir-riviere-bracelet-silver", "Noir Rivière Bracelet — Silver", 17.5, None, R4),
          ("amethyst-riviere-bracelet", "Amethyst Rivière Bracelet", 17.5, None, R4), ("rouge-riviere-bracelet", "Rouge Rivière Bracelet", 17.5, None, R4),
          ("vert-riviere-bracelet", "Vert Rivière Bracelet", 17.5, None, R4)]
NOTE_BAND = {"noir-riviere-bracelet-silver", "amethyst-riviere-bracelet", "rouge-riviere-bracelet", "vert-riviere-bracelet"}
for handle, title, length, adj, note in CARDS:
    dst = os.path.join(SH, f"{handle}-size-guide.jpg"); new = SG.card(title, length, adjust=adj, note=note)
    a = np.asarray(Image.open(dst).convert("RGB"), dtype=np.int16); b = np.asarray(new, dtype=np.int16)
    diff = np.abs(a - b).max(axis=2); diff[120:225] = 0                      # the title band is the only place allowed to change
    if handle in NOTE_BAND: diff[1405:1460] = 0                               # and, on the 4 mm Rivière cards, the note line
    ys, xs = np.nonzero(diff > 40)
    ok = len(ys) < 50
    print(f"{handle:45} outside-title changed px: {len(ys):5}  {'OK' if ok else 'MISMATCH'}")
    if ok and "--write" in sys.argv: new.save(dst, quality=93, subsampling=0)
