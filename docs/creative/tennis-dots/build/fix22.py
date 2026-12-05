# 5 Dec 2026, after the owner's correction ("stones difference only: small round, square, oval, baguette"):
# - the black, dark red and lilac dotted packs are the square Carré line in new colours -> Noir, Bordeaux, Lilac Carré
#   (photos: carre/<colour>-0N.jpg, the Emerald Carré frames with only the stones recoloured, carre_new.py);
# - the green, red and navy oval packs keep their Ovale listings (photos: ovale/<colour>_<frame>.png, the navy master
#   edits recoloured, ovale_defocus.py for the close-ups).
# Writes ../exports/<handle>-01..04.jpg (01 a square cover cut from the packshot), the size cards and fix22.json.
import json, os, sys, importlib.util
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
spec = importlib.util.spec_from_file_location("bld", os.path.join(H, "build.py")); B = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], "__none__"]; spec.loader.exec_module(B)      # helpers only (square_cover, bracelet_box, tall, SG)
EXP = os.path.join(H, "../exports"); SH = os.path.join(H, "../shopify")
CARRE_NOTE = "Square stones about 4 mm. Measurements are approximate, give or take 1 mm."
L = [
 dict(key="noircarre", draft="noirtw", title="Noir Carré Bracelet", handle="noir-carre-bracelet", sku="ADT03-NR", units=12, pack="D1",
      words="black", tip="Stack it beside a clear line bracelet for black against light.", src=("carre", "noir"), note=CARRE_NOTE),
 dict(key="bordeauxcarre", draft="bordeauxtw", title="Bordeaux Carré Bracelet", handle="bordeaux-carre-bracelet", sku="ADT03-BX", units=7, pack="D2",
      words="deep wine red", tip="Wear it with cream or black for a deep, warm line of colour.", src=("carre", "bordeaux"), note=CARRE_NOTE),
 dict(key="lilaccarre", draft="lilactw", title="Lilac Carré Bracelet", handle="lilac-carre-bracelet", sku="ADT03-LV", units=12, pack="D3",
      words="soft lilac", tip="Wear it with white linen or soft pastels.", src=("carre", "lilac"), note=CARRE_NOTE),
 dict(key="verdantoval", draft="verdantoval", title="Verdant Ovale Bracelet", handle="verdant-ovale-bracelet", pack="C1", src=("ovale", "green")),
 dict(key="rougeoval", draft="rougeoval", title="Rouge Ovale Bracelet", handle="rouge-ovale-bracelet", pack="C2", src=("ovale", "red")),
 dict(key="navyoval", draft="navyoval", title="Navy Ovale Bracelet", handle="navy-ovale-bracelet", pack="C4", src=("ovale", "navy")),
]
def frames(src):
    kind, c = src
    if kind == "carre": return [os.path.join(H, f"carre/{c}-0{i}.jpg") for i in range(1, 5)]
    return [os.path.join(H, f"ovale/{c}_{f}.png") for f in ("H", "W1", "W2", "M")]
if __name__ == "__main__":
    for p in L:
        fs = frames(p["src"])
        im = Image.open(fs[0]).convert("RGB")
        if im.width != 1288: im = im.resize((1288, round(im.height * 1288 / im.width)), Image.LANCZOS)
        tmp = os.path.join(H, "_h.png"); im.save(tmp)
        sq, y0 = B.square_cover(im, B.bracelet_box(tmp)); os.remove(tmp)
        sq.save(f"{EXP}/{p['handle']}-01.jpg", quality=93, subsampling=0)
        for n, f in enumerate(fs[1:], 2):
            B.tall(Image.open(f).convert("RGB")).save(f"{EXP}/{p['handle']}-0{n}.jpg", quality=93, subsampling=0)
        if p.get("note"):
            B.SG.card(p["title"], 17.5, note=p["note"]).save(f"{SH}/{p['handle']}-size-guide.jpg", quality=93, subsampling=0)
        p["cover_y0"] = int(y0); print(p["title"], "cover y0", y0)
    json.dump(L, open(os.path.join(H, "fix22.json"), "w"), indent=1, ensure_ascii=False)
