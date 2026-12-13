# 13 Dec: listing exports for the ten stainless pieces (eleven SKUs) from the approved frames in approved.json.
# Usage: export.py SRC_DIR  -> ../exports/<handle>-NN.jpg
#   SRC_DIR holds KEY.png for every key in approved.json (each is the Higgsfield result named in approved_files.json).
# House format (as tennis-dots/build/build.py): photo 01 (and each further colour's packshot) is a 1288 x 1288 square,
# the rest 1288 x 1600, JPEG q93, no
# chroma subsampling. Every frame first loses 1.5% on each edge (generated frames can carry a faint border), is then cut
# to 4:5 about its centre and resized; nothing inside the frame is moved, pasted or rescaled on its own.
# Photo 01 is the square about the piece: the median height of its gold pixels, so a thin chain does not pull it up.
import json, os, sys
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "..", "exports")
ORDER = {   # house ladder: cover, worn, worn close, (studs alone), macro, (pendant)
    "molten-heart-studs": ["MHS_H", "MHS_W1", "MHS_W2", "MHS_M"],
    "framed-marquise-studs": ["FMS_H", "FMS_W1", "FMS_W2", "FMS_M"],
    "emerald-cut-solitaire-studs": ["ECS_H", "ECS_W1", "ECS_W2", "ECS_M"],
    "quartet-round-drop-earrings": ["FLD_H", "FLD_W1", "FLD_W2", "FLD_M"],
    "fish-drop-earrings": ["FDB_H", "FDB_W1", "FDB_W2", "FDB_M", "FDW_H", "FDW_W1", "FDW_W2", "FDW_M"],
    "pear-fringe-wave-necklace": ["WPN_H", "WPN_W1", "WPN_W2", "WPN_M"],
    "molten-crystal-pendant-petite": ["MCP_H", "MCP_W1", "MCP_W2", "MCP_M"],
    "cushion-bezel-set": ["CBS_H", "CBS_W1", "CBS_W2", "CBS_E", "CBS_M", "CBS_MN"],
    "round-bezel-set": ["RBS_H", "RBS_W1", "RBS_W2", "RBS_E", "RBS_M", "RBS_MN"],
    "trillion-bezel-set": ["TBS_H", "TBS_W1", "TBS_W2", "TBS_E", "TBS_M", "TBS_MN"],
}
TOP = {"TBS_W1": 60}   # extra px off the top: the far eye's lashes reach the top-left edge in this frame
# 13 Dec QA: the nose still showed at the top of these worn frames (house rule: crop at the upper lip, no nose).
# Each is cut tighter to a 4:5 window given on the 1288 x 1600 export as (left, top, right): the window ends before
# the nose on that side (so the ear stays whole), or for the necklace frames starts below it. Nothing inside the frame
# moves; it is only a tighter cut of the same photo.
NOSE = {"MHS_W1": (0, 0, 1085), "FMS_W1": (0, 0, 1075), "ECS_W1": (0, 0, 1095), "FLD_W1": (0, 0, 1085),
        "FDB_W1": (0, 0, 1025), "FDW_W1": (0, 0, 1085),
        "MHS_W2": (130, 0, 1288), "ECS_W2": (130, 0, 1288), "FLD_W2": (125, 0, 1288), "FDB_W2": (130, 0, 1288),
        "FDW_W2": (130, 0, 1288), "TBS_W1": (56, 130, 1232),
        "FMS_W2": (0, 0, 890), "CBS_W1": (58, 135, 1230), "CBS_W2": (0, 0, 905), "RBS_W1": (56, 130, 1232),
        "RBS_W2": (0, 0, 905), "TBS_W2": (0, 0, 1090),
        "WPN_W2": (25, 50, 1263), "MCP_W1": (28, 55, 1260), "MCP_W2": (14, 25, 1274)}
SQUARE = {"FDW_H"}   # each colour's packshot is square, as on the live Aquarelle Rivière (it is the variant image)
# 13 Dec, owner: the Round set "is not so small, it's 20-40% bigger". On the shared cream block the round pieces sat about a
# fifth smaller than the trillion and cushion pieces (studs 170 px against 200-220 px on photo 01, 255 against 290-320 px on
# the studs-alone photo), while the supplier's card photos show the round studs at least as large as the trillion ones. These
# two are cut closer about the gold so the pieces read at the size of their sister sets; nothing is moved or redrawn.
ZOOM = {"RBS_H": 1.22, "RBS_E": 1.15}
INSET = 0.015
def gold_rows(im):
    a = np.asarray(im, dtype=float) / 255.0
    lin = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    M = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]])
    xyz = (lin @ M.T) / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    L = 116 * f[..., 1] - 16; A = 500 * (f[..., 0] - f[..., 1]); B = 200 * (f[..., 1] - f[..., 2])
    C = np.hypot(A, B); h = (np.degrees(np.arctan2(B, A)) + 360) % 360
    ys, xs = np.nonzero((C >= 30) & (h > 60) & (h < 95) & (L > 30))
    return ys, xs
def inset(im, top=0):
    W, Ht = im.size; i = round(W * INSET)
    return im.crop((i, i + top, W - i, Ht - i))
def zoom(im, z):
    # a window 1/z the size, same shape, about the median of the gold pixels, kept inside the frame
    W, Ht = im.size; ys, xs = gold_rows(im)
    xc = float(np.median(xs)) if len(xs) else W / 2; yc = float(np.median(ys)) if len(ys) else Ht / 2
    w = round(W / z); h = round(w * Ht / W)
    x0 = int(np.clip(round(xc - w / 2), 0, W - w)); y0 = int(np.clip(round(yc - h / 2), 0, Ht - h))
    return im.crop((x0, y0, x0 + w, y0 + h))
def tall(im, top=0, cut=None, z=None):
    im = inset(im, top); W, Ht = im.size
    if W / Ht > 0.8: w = round(Ht * 0.8); x0 = (W - w) // 2; im = im.crop((x0, 0, x0 + w, Ht))
    else: h = round(W * 1.25); y0 = (Ht - h) // 2; im = im.crop((0, y0, W, y0 + h))
    if cut:
        x0, y0, x1 = cut; k = im.width / 1288; h = (x1 - x0) * 1.25
        assert y0 + h <= 1600.5, cut
        im = im.crop((round(x0 * k), round(y0 * k), round(x1 * k), round((y0 + h) * k)))
    if z: im = zoom(im, z)
    return im.resize((1288, 1600), Image.LANCZOS)
def square(im, z=None):
    im = inset(im); W, Ht = im.size; ys, _ = gold_rows(im)
    yc = float(np.median(ys)) if len(ys) else Ht / 2
    y0 = int(np.clip(yc - W / 2, 0, Ht - W))
    im = im.crop((0, y0, W, y0 + W))
    if z: im = zoom(im, z)
    return im.resize((1288, 1288), Image.LANCZOS)
if __name__ == "__main__":
    src = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
    keys = json.load(open(os.path.join(H, "approved.json")))
    used = [k for ks in ORDER.values() for k in ks]
    assert sorted(used) == sorted(keys), (set(keys) ^ set(used))
    for handle, ks in ORDER.items():
        for n, k in enumerate(ks, 1):
            im = Image.open(os.path.join(src, k + ".png")).convert("RGB")
            out = square(im, ZOOM.get(k)) if n == 1 or k in SQUARE else tall(im, TOP.get(k, 0), NOSE.get(k), ZOOM.get(k))
            out.save(os.path.join(OUT, f"{handle}-{n:02d}.jpg"), quality=93, subsampling=0)
            print(f"{handle}-{n:02d}.jpg", k, out.size)
