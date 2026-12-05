# Listing photos for the new drafts (../shopify/listing.json): <handle>-01 a SQUARE 1288 cover cut from the packshot,
# then worn, worn close and close-up at 1288 x 1600 (silver and rose tone pieces: cover and close-up only, since turning
# the metal silver or rose in a worn frame would also tint the skin), and the house size card. Drafts whose design could
# not be seen clearly in the supplier photos (spaced ovals, twisted, chain) get the size card only until a clear photo of
# the piece is in hand. Usage: python3 -I build.py [key ...]
import json, os, sys, importlib.util
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import recolour as R
H = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.join(H, "../exports"); SH = os.path.join(H, "../shopify")
A = os.path.join(H, "../../aditya-bracelets/exports/")
s = importlib.util.spec_from_file_location("sg", os.path.join(H, "../../aditya-bracelets/build/sizeguide.py")); SG = importlib.util.module_from_spec(s); s.loader.exec_module(SG)
P = json.load(open(f"{SH}/listing.json"))["drafts"]
NAVY = {"lo": 262, "hi": 318, "cmin": 6, "dark": True}; LAV = {"lo": 300, "hi": 355, "cmin": 6}
SRC = {  # frames H, W1, W2, M
 "rc": ({"H": f"{H}/masters/rcnavy_H.png", "W1": f"{H}/masters/rcnavy_W1.png", "W2": f"{H}/masters/rcnavy_W2.png", "M": f"{H}/masters/rcnavy_M.png"}, NAVY),
 "midnight": ({k: A + f"midnight-riviere-bracelet-0{i}.jpg" for i, k in enumerate(("H", "W1", "W2", "M"), 1)}, NAVY),
 "aqlav": ({k: A + f"aquarelle-riviere-bracelet-{i:02d}.jpg" for i, k in zip((4, 5, 6, 7), ("H", "W1", "W2", "M"))}, LAV),
 "aqwhite": ({k: A + f"aquarelle-riviere-bracelet-{i:02d}.jpg" for i, k in zip((8, 9, 10, 11), ("H", "W1", "W2", "M"))}, None),
 "clear4": ({k: f"{H}/masters/clear4_{k}.png" for k in ("H", "W1", "M")}, None),   # Midnight frames edited to clear stones (3 paid edits)
}
T = {  # target stone body in the listing's light, and facet contrast for this source
 ("rc", "soft pink"): dict(L=56, C=26, hue=12, k_lo=1.7, k_hi=1.5), ("rc", "deep navy blue"): dict(L=20, C=24, hue=284, k_lo=1.0, k_hi=1.2),
 ("rc", "deep red"): dict(L=33, C=54, hue=18, k_lo=1.4, k_hi=1.3), ("rc", "violet purple"): dict(L=40, C=34, hue=312, k_lo=1.6, k_hi=1.4),
 ("rc", "multicolour"): dict(multi=True, k_lo=1.5, k_hi=1.3),
 ("midnight", "clear"): dict(L=82, C=2.5, hue=85, k_lo=1.6, k_hi=0.9, chroma_keep=0.3),
 ("aqlav", "deep red"): dict(L=33, C=54, hue=18, k_lo=0.9, k_hi=0.9), ("aqlav", "deep green"): dict(L=38, C=40, hue=142, k_lo=0.9, k_hi=0.9),
 ("aqlav", "black"): dict(L=10, C=2, hue=280, k_lo=0.45, k_hi=1.1, chroma_keep=0.3), ("aqlav", "lilac purple"): dict(L=52, C=28, hue=305, k_lo=0.9, k_hi=0.9),
}
def plan(p):
    src = p["photo_source"]
    if src == "pending": return None
    base, metal = src.split("-")[0], ("silver" if src.endswith("silver") else "rose" if src.endswith("rose") else None)
    multi = "multi" in src
    key = {"rc": "rc", "midnight": "midnight", "clear4": "clear4", "aq": "aqlav" if "lav" in src else "aqwhite"}[base]
    frames = ("H", "M") if metal else ("H", "W1") if key == "clear4" else ("H", "W1", "W2", "M")   # clear4 close-up dropped: the owner said it looks AI
    return key, metal, multi, frames
def square_cover(im, mask_box=None):
    W, Ht = im.size
    if mask_box is not None:
        y0 = int(np.clip((mask_box[1] + mask_box[3]) / 2 - W / 2, 0, Ht - W))
    else: y0 = (Ht - W) // 2
    return im.crop((0, y0, W, y0 + W)).resize((1288, 1288), Image.LANCZOS), y0
def bracelet_box(path):
    lab, L, C, h = R.lab_of(path); g = (h > 50) & (h < 100) & (C > 20)
    ys, xs = np.nonzero(g); return (xs.min(), np.percentile(ys, 1), xs.max(), np.percentile(ys, 99)) if len(ys) else None
def tall(im): 
    W, Ht = im.size; im = im.resize((1288, round(Ht * 1288 / W)), Image.LANCZOS); t = (im.height - 1600) // 2
    return im.crop((0, t, 1288, t + 1600))
if __name__ == "__main__":
    want = set(sys.argv[1:]); os.makedirs(EXP, exist_ok=True); log = {}
    for p in P:
        if want and p["key"] not in want: continue
        SG.card(p["title"], 17.5, note=p["size_note"]).save(f"{SH}/{p['handle']}-size-guide.jpg", quality=93, subsampling=0)
        pl = plan(p)
        if pl is None: log[p["key"]] = {"photos": 0}; print("card only", p["title"]); continue
        key, metal, multi, frames = pl; files, srcmask = SRC[key]
        outs = []
        for f in frames:
            path = files[f]
            if srcmask is None:   # clear stones as they are; only the metal may change
                im = Image.open(path).convert("RGB")
                if metal: im = R.recolour(path, {"lo": 0, "hi": 0, "cmin": 999}, {"L": 0, "C": 0, "hue": 0}, metal="whole-" + metal)
            else:
                tg = T[(key, "multicolour" if multi else p["words"])]
                orig = {"H": A + "riviere-classique-bracelet-01.jpg", "W1": A + "riviere-classique-bracelet-02.jpg",
                        "W2": A + "riviere-classique-bracelet-03.jpg", "M": A + "riviere-classique-bracelet-04.jpg"}[f] if key == "rc" else None
                im = R.recolour(path, srcmask, tg, metal=metal, frame=f, orig=orig)
            outs.append((f, im))
        n = 1
        for f, im in outs:
            path = files[f]
            dst = f"{EXP}/{p['handle']}-0{n}.jpg"
            if f == "H":
                tmp = f"/tmp/claude-0/-home-user-naira-scroll/81f6e48f-a340-5398-99b2-f7e22fb69d37/scratchpad/_h.png"; im.save(tmp)
                sq, y0 = square_cover(im, bracelet_box(path if metal else tmp)); sq.save(dst, quality=93, subsampling=0)   # silver or rose: no gold left to find, so frame on the gold source
            else: tall(im).save(dst, quality=93, subsampling=0)
            n += 1
        log[p["key"]] = {"photos": len(outs), "frames": [f for f, _ in outs]}
        print(p["title"], len(outs), "photos")
    json.dump(log, open(f"{H}/build_log.json", "w"), indent=1)
