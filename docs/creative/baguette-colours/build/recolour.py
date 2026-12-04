# Every colour of the slim baguette bracelet from one master set: the gold tone, purple frames in out/ (master_H, the
# packshot corrected to about 47 stones, master_W1, master_W2, master_M; Higgsfield jobs in jobs.json), the way ../aditya-bracelets/build/recolour_carre.py made the
# Carré colours. Only the stones are re-coloured: every pixel whose CIELab hue is the stones' purple moves to the target
# colour and keeps its shading (lightness and chroma relative to the stones' median), so facets, glints and shadows stay
# where they are. Gold, skin, the saffron camisole and the plaster sit at other hues and are untouched. The pinkish edge
# pixels where purple meets gold are taken only within a few pixels of a stone, so lips and nails are never touched;
# nothing else in these frames is purple, so the purple hues are taken wherever they are (pale top facets, far blurred stones).
# The silver tone version also turns the gold metal neutral, inside a mask grown from the stones (settings and clasp).
# Usage: python3 -I recolour.py [colour ...]  -> out/<colour>_<H|W1|W2|M>.png   (targets in targets.json)
import json, os, sys
import numpy as np, cv2
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "out")
T = json.load(open(os.path.join(H, "targets.json")))      # colour -> {L, C, hue, k_lo, k_hi, chroma_keep, silver}
SRC = {"H": "master_H.png", "W1": "master_W1.png", "W2": "master_W2.png", "M": "master_M.png"}
def _ramp(x, a, b): return np.clip((x - a) / (b - a), 0, 1)
def lab_of(path):
    rgb = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2Lab); L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    return lab, L, np.hypot(A, B), (np.degrees(np.arctan2(B, A)) + 360) % 360
def stone_mask(L, C, h):
    core = (h > 285) & (h < 335) & (C > 14)
    near = cv2.dilate(core.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))) > 0
    hw = np.where(h < 40, h + 360, h)                                          # hue with the wrap past 360 unrolled
    hue = np.minimum(_ramp(hw, 262, 280), 1 - _ramp(hw, 350, 370))            # purple through mauve (the blurred far stones); gone by hue 10
    edge = ((h >= 335) | (h < 20)).astype(np.float32) + np.where((h >= 20) & (h < 38), 1 - _ramp(h, 20, 38), 0)   # mauve to pink
    t = _ramp(C, 3, 9) * np.maximum(hue, edge * near * 0.92)
    # inside a stone everything that is not gold is stone: the pale top facets pick up a pink cast that sits outside the
    # purple hues, and would stay pink on a black or clear stone
    k = max(5, int(0.006 * L.shape[1]) | 1)
    inner = cv2.erode(cv2.morphologyEx(core.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1))),
                      cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))) > 0
    goldlike = _ramp(h, 50, 62) * (1 - _ramp(h, 100, 112)) * _ramp(C, 20, 28)
    t = np.maximum(t, inner * (1 - goldlike))
    return core, cv2.GaussianBlur(t.astype(np.float32), (0, 0), 0.8)
def recolour(path, tg, frame=""):
    lab, L, C, h = lab_of(path); core, t = stone_mask(L, C, h)
    Lm, Cm = np.median(L[core]), np.median(C[core])
    hm = np.degrees(np.arctan2(np.sin(np.radians(h[core])).mean(), np.cos(np.radians(h[core])).mean())) % 360
    d = L - Lm
    L2 = np.clip(tg["L"] + np.where(d > 0, d * tg["k_hi"], d * tg["k_lo"]), 2, 98)
    C2 = np.clip(tg["C"] * (C / Cm) ** tg.get("chroma_keep", 0.8), 0, 95)
    dh = ((h - hm + 180) % 360) - 180; h2 = np.radians(tg["hue"] + dh * 0.3)
    out = np.stack([L2, C2 * np.cos(h2), C2 * np.sin(h2)], -1)
    lab2 = lab * (1 - t)[..., None] + out * t[..., None]
    if tg.get("wall") and frame in ("H", "M"):
        # The inner walls of the settings carry a rose reflection of the master's purple stones (hue about 28, between pink
        # and gold tone). On a black, clear or navy stone that reads as a pink tint, so there the wall goes back to plain
        # shaded gold tone (or neutral, for silver tone). Only in the packshot and close-up, which hold no skin.
        dist = cv2.distanceTransform((~core).astype(np.uint8), cv2.DIST_L2, 5)
        rose = np.maximum((h >= 335).astype(np.float32), 1 - _ramp(h, 40, 50)) * _ramp(C, 8, 13) * (1 - _ramp(dist, 60, 75)) * (1 - t)
        rose = cv2.GaussianBlur(rose.astype(np.float32), (0, 0), 0.8)
        if tg["wall"] == "silver": wl = np.stack([lab2[..., 0], lab2[..., 1] * 0.05, lab2[..., 2] * 0.05 - 0.8], -1)
        else:
            hw = np.radians(66.0); cw = np.maximum(C * 1.35, 26)
            wl = np.stack([lab2[..., 0], cw * np.cos(hw), cw * np.sin(hw)], -1)
        lab2 = lab2 * (1 - rose)[..., None] + wl * rose[..., None]
    if tg.get("silver"):                                  # gold tone settings and clasp -> silver tone
        k = max(31, int(0.085 * L.shape[1]) | 1)
        region = cv2.morphologyEx((t > 0.3).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5 * k, 5 * k)))
        region = cv2.dilate(cv2.bitwise_and(region, cv2.dilate((t > 0.3).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9 * k, 9 * k)))),
                            cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
        g = _ramp(h, 52, 66) * (1 - _ramp(h, 100, 112)) * _ramp(C, tg["silver"], tg["silver"] + 8) * region * (1 - t)
        g = cv2.GaussianBlur(g.astype(np.float32), (0, 0), 0.8)
        sil = np.stack([np.clip(lab2[..., 0] * 1.04 + 2, 0, 98), lab2[..., 1] * 0.04, lab2[..., 2] * 0.04 - 1.0], -1)
        lab2 = lab2 * (1 - g)[..., None] + sil * g[..., None]
    return Image.fromarray((np.clip(cv2.cvtColor(lab2.astype(np.float32), cv2.COLOR_Lab2RGB), 0, 1) * 255 + 0.5).astype(np.uint8))
if __name__ == "__main__":
    for name in (sys.argv[1:] or [k for k in T if not k.startswith("_")]):
        for k, src in SRC.items():
            recolour(os.path.join(OUT, src), T[name], k).save(os.path.join(OUT, f"{name}_{k}.png"))
        print("done", name, T[name])
