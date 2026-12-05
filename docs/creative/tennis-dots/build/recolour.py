# Free colour variants from one master set (the house method of ../../baguette-colours/build/recolour.py): only the stones
# move, in CIELab, keeping each pixel's shading relative to the stones' median, so facets and highlights stay put.
# Sources: masters/rcnavy_* (Rivière Classique turned navy, 4 paid edits), Midnight Rivière (navy, 4 mm) and Aquarelle
# Lavender (3 mm) exports. "multi" gives each stone its own colour in turn; "metal" turns gold tone silver or rose.
import numpy as np, cv2
from PIL import Image
def _r(x, a, b): return np.clip((x - a) / (b - a), 0, 1)
def lab_of(path):
    rgb = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2Lab); L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
    return lab, L, np.hypot(A, B), (np.degrees(np.arctan2(B, A)) + 360) % 360
def h_unwrap(h, hi):
    return np.where(h >= hi, h - 360, h)   # hues past `hi` (through 360 to about 46) as a run from negative to 46
def hue_in(h, lo, hi):
    return (h >= lo) & (h <= hi) if lo <= hi else (h >= lo) | (h <= hi)
def stone_mask(L, C, h, lo, hi, cmin, dark=False):
    core = hue_in(h, lo, hi) & (C > cmin)
    if dark: core |= (L < 16) & (C > 4) & hue_in(h, (lo - 40) % 360, (hi + 40) % 360)
    W = L.shape[1]; k = max(5, int(0.006 * W) | 1)
    inner = cv2.erode(cv2.morphologyEx(core.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1))),
                      cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))) > 0
    goldlike = _r(h, 50, 62) * (1 - _r(h, 100, 112)) * _r(C, 18, 26)
    near = cv2.dilate(core.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))) > 0
    t = np.maximum(core.astype(np.float32) * _r(C, cmin * 0.5, cmin + 4) + core * 0.0, inner * (1 - goldlike))
    t = np.maximum(t, near * hue_in(h, (lo - 25) % 360, (hi + 25) % 360) * _r(C, 3, 8) * 0.9 * (1 - goldlike))
    if dark:   # the dark rim of a dark stone: nearly black pixels right beside the stone, unless they are shadowed gold tone
        k2 = max(7, int(0.012 * W) | 1)
        ring = cv2.dilate(core.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k2, k2))) > 0
        warm = hue_in(h, 35, 115) & (C > 7)
        rim = ring & (L < 24) & ~warm & ((C < 6) | hue_in(h, (lo - 40) % 360, (hi + 40) % 360))
        t = np.maximum(t, rim * (1 - _r(L, 18, 26)))
        # where a dark stone meets gold tone the pixels blend to a dark mauve or brown (hue past the stone's, up to about 45)
        ring2 = cv2.dilate(core.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k2 + 1, 2 * k2 + 1))) > 0
        blend = ring2 & hue_in(h, hi, 46) & (L < 42)
        t = np.maximum(t, blend * (1 - _r(L, 30, 42)) * (1 - _r(h_unwrap(h, hi), 40 + 360 * 0, 46)) * 0.95)
    return core, cv2.GaussianBlur(t.astype(np.float32), (0, 0), 0.8)
PALETTE = [(34, 56, 17), (70, 60, 88), (40, 40, 140), (26, 34, 284), (40, 32, 314), (56, 30, 355), (66, 30, 67)]  # red, yellow, green, blue, violet, pink, champagne
def recolour(path, src, tg, metal=None, frame="", orig=None):
    lab, L, C, h = lab_of(path); core, t = stone_mask(L, C, h, src["lo"], src["hi"], src["cmin"], src.get("dark", False))
    if core.sum() < 10: core = np.zeros_like(core); core[0, 0] = True
    Lm, Cm = np.median(L[core]), max(np.median(C[core]), 1.0)
    a = np.radians(h[core]); hm = np.degrees(np.arctan2(np.sin(a).mean(), np.cos(a).mean())) % 360
    d = L - Lm; dh = ((h - hm + 180) % 360) - 180
    def body(T):
        L2 = np.clip(T[0] + np.where(d > 0, d * tg.get("k_hi", 1.0), d * tg.get("k_lo", 1.0)), 2, 98)
        C2 = np.clip(T[1] * (C / Cm) ** tg.get("chroma_keep", 0.8), 0, 95); h2 = np.radians(T[2] + dh * 0.3)
        return np.stack([L2, C2 * np.cos(h2), C2 * np.sin(h2)], -1)
    if tg.get("multi"):
        m = (t > 0.45).astype(np.uint8)
        dist = cv2.distanceTransform(m, cv2.DIST_L2, 5)
        r = max(1.5, float(np.percentile(dist[dist > 0], 97)))          # about a stone's radius in this frame
        win = max(3, int(1.3 * r) | 1)
        peak = (dist >= cv2.dilate(dist, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (win, win)))) & (dist > 0.55 * r)
        n, comp, stt, cen = cv2.connectedComponentsWithStats(peak.astype(np.uint8), 8)
        pts = cen[1:]; mu = pts.mean(0)
        if frame == "H": order = np.arctan2(pts[:, 1] - mu[1], pts[:, 0] - mu[0])
        else:
            v = np.linalg.svd(pts - mu, full_matrices=False)[2][0]; order = (pts - mu) @ v
        rank = np.empty(len(pts), int); rank[np.argsort(order)] = np.arange(len(pts))
        seeds = np.zeros(m.shape, np.uint8); seeds[comp > 0] = 1
        _, lbl = cv2.distanceTransformWithLabels(1 - seeds, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
        ys, xs = np.nonzero(seeds); lbl2comp = np.zeros(lbl.max() + 1, int); lbl2comp[lbl[ys, xs]] = comp[ys, xs]
        stone_id = rank[np.clip(lbl2comp[lbl] - 1, 0, len(pts) - 1)] % len(PALETTE)
        out = np.zeros_like(lab)
        for j, T in enumerate(PALETTE):
            mm = stone_id == j
            if mm.any(): out[mm] = body(T)[mm]
    else:
        out = body((tg["L"], tg["C"], tg["hue"]))
    lab2 = lab * (1 - t)[..., None] + out * t[..., None]
    light = tg.get("multi") or tg.get("L", 0) > 35
    if orig and light:
        # a dark source stone sits in a dark ring (its own dark edge and the cup's shadow); a light stone lets the gold
        # cup show there, as in the clear original this master was edited from (aligned within a few pixels)
        o = np.asarray(Image.open(orig).convert("RGB").resize((L.shape[1], L.shape[0]), Image.LANCZOS)).astype(np.float32) / 255
        olab = cv2.cvtColor(o, cv2.COLOR_RGB2Lab)
        W = L.shape[1]; k3 = max(5, int(0.016 * W) | 1)
        st = (t > 0.3).astype(np.uint8)
        zone = (cv2.dilate(st, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k3, k3))) > 0) & (st == 0)
        w = zone * (1 - _r(L, 34, 50)) * _r(olab[..., 0] - L, 2, 10)
        w = cv2.GaussianBlur(w.astype(np.float32), (0, 0), 1.2)
        lab2 = lab2 * (1 - w)[..., None] + olab * w[..., None]
    if not tg.get("multi") and tg.get("L", 50) < 15 and (t > 0.45).sum() > 50:
        # 5 Dec: black stones. The pale facets of the lavender source sit outside the colour mask and stayed pale pink,
        # which the owner rejected; in a black stone they read as dark grey, with only the brightest glints kept white.
        dist = cv2.distanceTransform((t > 0.45).astype(np.uint8), cv2.DIST_L2, 5)
        rk = max(5, int(2 * np.percentile(dist[dist > 0], 97)) | 1)
        near = cv2.dilate((t > 0.3).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (rk, rk))) > 0
        pinkish = (hue_in(h, 270, 360) | hue_in(h, 0, 25)) & (C > 3) & near
        Lc = lab2[..., 0]
        dark = np.stack([np.where(Lc > 88, Lc, 12 + (Lc - 12) * 0.35), lab2[..., 1] * 0.05, lab2[..., 2] * 0.05], -1)
        w = cv2.GaussianBlur(pinkish.astype(np.float32), (0, 0), 0.8)[..., None]
        lab2 = lab2 * (1 - w) + dark * w
    whole = bool(metal) and metal.startswith("whole-")
    if whole: metal = metal[6:]
    if metal in ("silver", "rose"):
        # 5 Dec: the metal is found from the metal itself. Strongly coloured gold (chroma above 30) is only ever the piece,
        # never the plaster (about 10 on top, up to 26 on the shaded face) or the wall (17 to 19); the zone is that gold
        # plus a narrow margin for its paler edges and highlights. The earlier zone (a set distance from detected stones)
        # left the clasp and the blurred far side of the loop gold, which the owner rejected.
        W = L.shape[1]; warm = (h > 52) & (h < 112)
        strong = cv2.morphologyEx((warm & (C > 30)).astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))
        kk = max(9, int(0.02 * W) | 1)
        region = cv2.dilate(strong, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (kk, kk)))
        g = _r(h, 52, 66) * (1 - _r(h, 100, 112)) * _r(C, 18, 26) * region * (1 - t)
        g = cv2.GaussianBlur(g.astype(np.float32), (0, 0), 0.8)
        if metal == "silver":
            new = np.stack([np.clip(lab2[..., 0] * 1.04 + 2, 0, 98), lab2[..., 1] * 0.04, lab2[..., 2] * 0.04 - 1.0], -1)
        else:  # rose gold tone: warmer and pinker, a little less saturated
            Cg = np.hypot(lab2[..., 1], lab2[..., 2]) * 0.72; hr = np.radians(52.0)
            new = np.stack([np.clip(lab2[..., 0] * 1.02, 0, 98), Cg * np.cos(hr), Cg * np.sin(hr)], -1)
        lab2 = lab2 * (1 - g)[..., None] + new * g[..., None]
    return Image.fromarray((np.clip(cv2.cvtColor(lab2.astype(np.float32), cv2.COLOR_Lab2RGB), 0, 1) * 255 + 0.5).astype(np.uint8))
