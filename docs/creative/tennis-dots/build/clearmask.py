# Mask of the clear stones in a gold tone tennis bracelet photo. Gold tone metal is found by hue and chroma; the claw cups
# enclose each stone, so after a small closing every stone is a hole in the gold. Holes up to about three stones in area
# are filled (the open middle of the loop is far larger and stays open); the stones are the filled pixels that are not gold.
import sys, numpy as np, cv2
from PIL import Image
def lab(path):
    rgb = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255
    l = cv2.cvtColor(rgb, cv2.COLOR_RGB2Lab); return rgb, l, np.hypot(l[..., 1], l[..., 2]), (np.degrees(np.arctan2(l[..., 2], l[..., 1])) + 360) % 360
def stones(path, stone_px, close_frac=0.22, roi=None):
    rgb, l, C, h = lab(path); L = l[..., 0]
    gold = ((h > 50) & (h < 102) & (C > 20) & (L > 25)).astype(np.uint8)
    if roi is not None: gold = gold * roi
    k = max(3, int(stone_px * close_frac) | 1)
    g2 = cv2.morphologyEx(gold, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k)))
    inv = (1 - g2).astype(np.uint8)
    n, lab_, st_, _ = cv2.connectedComponentsWithStats(inv, 4)
    area_max = 3.2 * (np.pi / 4) * stone_px ** 2; area_min = 0.08 * (np.pi / 4) * stone_px ** 2
    H, W = inv.shape; keep = np.zeros(n, bool)
    for i in range(1, n):
        x, y, w, hh, a = st_[i]
        if x == 0 or y == 0 or x + w >= W or y + hh >= H: continue
        if area_min <= a <= area_max: keep[i] = True
    st = keep[lab_] & (C < 18)
    return rgb, l, C, h, gold.astype(bool), st
if __name__ == "__main__":
    p, sp, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    rgb, l, C, h, gold, st = stones(p, sp)
    v = (rgb * 255).astype(np.uint8).copy(); v[st] = (v[st] * 0.3 + np.array([255, 0, 255]) * 0.7).astype(np.uint8)
    Image.fromarray(v).save(out, quality=85); print(p, "stone px", int(st.sum()))
