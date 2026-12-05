# Close-up frames only. Out of focus, each pixel near a stone is a soft mix of the blurred gold tone and the blurred navy
# stone. The hue mask recolours the stone body but not the mixed fringe, which leaves hard edges and dark rims. In the
# blurred zone each pixel is instead rebuilt in linear light: its stone share f is found from the navy master (projection
# onto the line from the local gold to the navy), and the pixel becomes local gold * (1 - f) + new stone * f, plus the
# part of the pixel the mix does not explain (so grain and soft highlights stay). In focus, the hue-mask recolour is kept.
import sys, os, numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import recolour as R
def lin(x): return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)
def srgb(x): x = np.clip(x, 0, 1); return np.where(x <= 0.0031308, x * 12.92, 1.055 * x ** (1 / 2.4) - 0.055)
def fix(rec_path, navy_path, out_path):
    p = lin(np.asarray(Image.open(navy_path).convert("RGB")).astype(np.float32) / 255)
    q = lin(np.asarray(Image.open(rec_path).convert("RGB")).astype(np.float32) / 255)
    lab, L, C, h = R.lab_of(navy_path)
    g = cv2.GaussianBlur(L.astype(np.float32), (0, 0), 1.0)
    sharp = cv2.GaussianBlur(np.abs(cv2.Laplacian(g, cv2.CV_32F)), (0, 0), 25)
    defocus = 1 - R._r(sharp, 0.15, 0.45)
    navy = R.hue_in(h, 262, 318) & (C > 10)
    goldm = (R.hue_in(h, 50, 100) & (C > 12) & (L > 45)).astype(np.float32)
    # local gold colour: normalised convolution over gold pixels
    k = (0, 0); sg = 18
    den = cv2.GaussianBlur(goldm, k, sg) + 1e-4
    G = np.stack([cv2.GaussianBlur(p[..., i] * goldm, k, sg) / den for i in range(3)], -1)
    # navy body colour in the blurred zone, and the new stone colour where the same pixels sit in the recolour
    sel = navy & (defocus > 0.7)
    if sel.sum() < 50: sel = navy
    N = np.median(p[sel], 0); Nn = np.median(q[sel], 0)
    d = N[None, None, :] - G
    f = np.clip(((p - G) * d).sum(2) / np.maximum((d * d).sum(2), 1e-6), 0, 1)
    resid = p - (G * (1 - f[..., None]) + N[None, None, :] * f[..., None])
    rebuilt = G * (1 - f[..., None]) + Nn[None, None, :] * f[..., None] + resid
    near = cv2.dilate((navy).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))) > 0
    w = cv2.GaussianBlur((near * defocus).astype(np.float32), (0, 0), 4.0)[..., None]
    out = q * (1 - w) + rebuilt * w
    Image.fromarray((srgb(out) * 255 + 0.5).astype(np.uint8)).save(out_path)
if __name__ == "__main__":
    import recolour as RR
    NAVY = {"lo": 262, "hi": 318, "cmin": 6, "dark": True}
    T = {"red": dict(L=33, C=54, hue=18, k_lo=1.4, k_hi=1.3), "green": dict(L=34, C=40, hue=145, k_lo=1.3, k_hi=1.2)}
    for c, tg in T.items():
        RR.recolour("masters2/ovale_M2.png", NAVY, tg, frame="M").save(f"ovale/{c}_M.png")   # fresh hue-mask recolour
        fix(f"ovale/{c}_M.png", "ovale/navy_M.png", f"ovale/{c}_M.png"); print(c)
