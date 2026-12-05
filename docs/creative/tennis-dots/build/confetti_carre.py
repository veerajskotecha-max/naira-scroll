# Confetti Carre (5 Dec 2026). The owner's photo of the Confetti pack shows square stones of about 4 mm in four-claw
# settings, linked edge to edge, gold tone, a fold-over clasp, 16 cm long with a 3 cm extender, in mixed colours (green,
# pink, blush, yellow, blue, violet, red, olive in no fixed order). The listing had been made from the round Riviere
# Classique photos. This is the Carre build, so the photos are the four Emerald Carre listing photos with each stone
# recoloured on its own, by recolour_carre.py's stone and gold shares (no credits).
# Usage: python3 -I confetti_carre.py  -> confetti/<tone>-0N.jpg, ../exports/confetti-carre-bracelet[-silver]-0N.jpg and
#   the size cards (16 cm with a 3 cm extender: adjustable 16-19 cm). Silver: cover and close-up only, as for the other
#   silver pieces (turning the metal in a worn frame would also tint the skin).
import os, random, importlib.util
import numpy as np, cv2
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__))
s = importlib.util.spec_from_file_location("rc", os.path.join(H, "../../aditya-bracelets/build/recolour_carre.py"))
RC = importlib.util.module_from_spec(s); s.loader.exec_module(RC)
# (L, C, hue, lightness contrast) in the listing's light, read against the owner's photo of the pack
PAL = {"green": (40, 44, 148, 0.8), "pink": (58, 36, 10, 0.65), "blush": (76, 18, 12, 0.5), "yellow": (76, 62, 88, 0.55),
       "blue": (28, 38, 280, 0.75), "violet": (40, 34, 310, 0.7), "red": (36, 52, 32, 0.8), "olive": (56, 36, 104, 0.6)}
NAMES = list(PAL)
def sequence(n, seed=7):
    # like the pack: no fixed order, the same colour now and then twice in a row, never three times
    r = random.Random(seed); out = []
    while len(out) < n:
        c = r.choice(NAMES)
        if len(out) >= 2 and out[-1] == out[-2] == c: continue
        out.append(c)
    return out
SEQ = sequence(400)
def recolour_multi(path, frame, silver=False):
    rgb = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2Lab)
    L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    C = np.hypot(A, B); h = (np.degrees(np.arctan2(B, A)) + 360) % 360
    f = RC._ramp(h, 86, 130); fade = 1 - RC._ramp(h, 200, 215)
    cw = np.maximum(RC._ramp(C, 6, 16), RC._ramp(C, 2, 7) * RC._ramp(h, 118, 130) * fade)
    t = cw * f * fade; g = cw * (1 - f) * ((h > 86) & (h < 130))
    t, g = (cv2.GaussianBlur(x.astype(np.float32), (0, 0), 0.8) for x in (t, g))
    gold = np.stack([L, C * np.cos(np.radians(RC.GOLD_HUE)), C * np.sin(np.radians(RC.GOLD_HUE))], -1)
    core = (h > 125) & (h < 200) & (C > 18)
    Lm, Cm = np.median(L[core]), np.median(C[core])
    hm = np.degrees(np.arctan2(np.sin(np.radians(h[core])).mean(), np.cos(np.radians(h[core])).mean())) % 360
    dh = ((h - hm + 180) % 360) - 180
    # one seed per stone: peaks of the distance inside the stone mask, then every pixel goes to its nearest seed
    m = (t > 0.45).astype(np.uint8)
    dist = cv2.distanceTransform(m, cv2.DIST_L2, 5)
    r = max(1.5, float(np.percentile(dist[dist > 0], 97)))
    win = max(3, int(1.3 * r) | 1)
    peak = (dist >= cv2.dilate(dist, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (win, win)))) & (dist > 0.55 * r)
    n, comp, stt, cen = cv2.connectedComponentsWithStats(peak.astype(np.uint8), 8)
    pts = cen[1:]
    # a bright facet can split one stone into two lobes, each with its own peak: merge peaks closer than about half the
    # stone pitch (the 75th percentile of nearest-neighbour distances), so every stone takes one colour
    dd = np.hypot(*(pts[:, None, :] - pts[None, :, :]).transpose(2, 0, 1)); np.fill_diagonal(dd, np.inf)
    P = float(np.percentile(dd.min(1), 75)); par = list(range(len(pts)))
    def root(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for i, j in zip(*np.nonzero(np.triu(dd < 0.55 * P))): par[root(i)] = root(j)
    groups = {}
    for i in range(len(pts)): groups.setdefault(root(i), []).append(i)
    newid = np.zeros(len(pts) + 1, int)
    for gi, members in enumerate(groups.values(), 1):
        for i in members: newid[i + 1] = gi
    comp = newid[comp]; pts = np.array([pts[m].mean(0) for m in groups.values()])
    mu = pts.mean(0)
    if frame == "H": order = np.arctan2(pts[:, 1] - mu[1], pts[:, 0] - mu[0])
    else: v = np.linalg.svd(pts - mu, full_matrices=False)[2][0]; order = (pts - mu) @ v
    rank = np.empty(len(pts), int); rank[np.argsort(order)] = np.arange(len(pts))
    seeds = np.zeros(m.shape, np.uint8); seeds[comp > 0] = 1
    _, lbl = cv2.distanceTransformWithLabels(1 - seeds, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    ys, xs = np.nonzero(seeds); l2c = np.zeros(lbl.max() + 1, int); l2c[lbl[ys, xs]] = comp[ys, xs]
    sid = rank[np.clip(l2c[lbl] - 1, 0, len(pts) - 1)]
    out = np.zeros_like(lab)
    for j in range(len(pts)):
        Lt, Ct, ht, k = PAL[SEQ[j]]
        mm = sid == j
        if not mm.any(): continue
        L2 = np.clip(Lt + (L[mm] - Lm) * k, 4, 97); C2 = np.clip(Ct * (C[mm] / Cm) ** 0.8, 0, 90)
        h2 = np.radians(ht + dh[mm] * 0.3)
        out[mm] = np.stack([L2, C2 * np.cos(h2), C2 * np.sin(h2)], -1)
    lab2 = lab * (1 - t - g)[..., None] + out * t[..., None] + gold * g[..., None]
    if silver:
        # silver tone, as recolour.py does it since 5 Dec: the zone is the strongly coloured gold itself (chroma above 30,
        # never the plaster or the wall) plus a narrow margin, so the clasp and the far side turn too; stones are kept out
        W = L.shape[1]; warm = (h > 52) & (h < 112)
        strong = cv2.morphologyEx((warm & (C > 30)).astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
        kk = max(9, int(0.02 * W) | 1)
        region = cv2.dilate(strong, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kk, kk)))
        gm = RC._ramp(h, 52, 66) * (1 - RC._ramp(h, 100, 112)) * RC._ramp(C, 18, 26) * region * (1 - np.clip(t, 0, 1))
        gm = cv2.GaussianBlur(gm.astype(np.float32), (0, 0), 0.8)
        sv = np.stack([np.clip(lab2[..., 0] * 1.04 + 2, 0, 98), lab2[..., 1] * 0.04, lab2[..., 2] * 0.04 - 1.0], -1)
        lab2 = lab2 * (1 - gm)[..., None] + sv * gm[..., None]
    rgb2 = np.clip(cv2.cvtColor(lab2.astype(np.float32), cv2.COLOR_Lab2RGB), 0, 1)
    return Image.fromarray((rgb2 * 255 + 0.5).astype(np.uint8)), len(pts)
if __name__ == "__main__":
    import sys; sys.path.insert(0, H); import build as B
    out = os.path.join(H, "confetti"); os.makedirs(out, exist_ok=True)
    EXP = os.path.join(H, "..", "exports"); SH = os.path.join(H, "..", "shopify")
    NOTE = "Square stones about 4 mm. Measurements are approximate, give or take 1 mm."
    for tone, handle, title, frames in (("gold", "confetti-carre-bracelet", "Confetti Carré Bracelet", ("H", "W1", "W2", "M")),
                                        ("silver", "confetti-carre-bracelet-silver", "Confetti Carré Bracelet — Silver", ("H", "M"))):
        n = 1
        for i, (p, fr) in enumerate(zip(RC.SRC, ("H", "W1", "W2", "M")), 1):
            if fr not in frames: continue
            im, k = recolour_multi(p, fr, silver=(tone == "silver")); im.save(os.path.join(out, f"{tone}-0{i}.jpg"), quality=93, subsampling=0)
            dst = os.path.join(EXP, f"{handle}-0{n}.jpg")
            if fr == "H": B.square_cover(im, B.bracelet_box(p))[0].save(dst, quality=93, subsampling=0)   # framed on the gold source
            else: B.tall(im).save(dst, quality=93, subsampling=0)
            print(tone, fr, k, "stones ->", os.path.basename(dst)); n += 1
        B.SG.card(title, 16, adjust=(16, 19), note=NOTE).save(os.path.join(SH, f"{handle}-size-guide.jpg"), quality=93, subsampling=0)
