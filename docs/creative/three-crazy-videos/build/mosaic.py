# Builds one n x n chequer plate (1080x1920) from two stills of the same piece: tile (r, c) takes plate A when
# r + c is even and plate B when it is odd. Nothing is mirrored. Each plate can be cropped first, and can be given
# extra wall at its sides and top (smeared from its own edge pixels) so no piece sits hard against a tile seam.
# Usage: python3 -I mosaic.py out.png n a.png b.png [cropa=x:y:w:h] [cropb=x:y:w:h] [pad=0] [first=a|b]
#   crop is in source pixels and should be 9:16; pad is the wall added at each side, in source pixels (the top gets
#   what keeps the plate 9:16). first=b starts the chequer on plate B.
import sys
from PIL import Image
import numpy as np

out, n, fa, fb = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
opt = dict(a.split("=", 1) for a in sys.argv[5:])
pad = int(opt.get("pad", 0))
W, H = 1080, 1920


def plate(path, crop):
    im = Image.open(path).convert("RGB")
    if crop:
        x, y, w, h = (int(v) for v in crop.split(":"))
        im = im.crop((x, y, x + w, y + h))
    if pad:
        a = np.asarray(im)
        h, w = a.shape[:2]
        top = round((w + 2 * pad) * 16 / 9) - h          # wall added above, so the padded plate is 9:16 again
        a = np.concatenate([np.repeat(a[:, :1], pad, 1), a, np.repeat(a[:, -1:], pad, 1)], 1)
        if top > 0:
            a = np.concatenate([np.repeat(a[:1], top, 0), a], 0)
        im = Image.fromarray(a)
    return im


pa, pb = plate(fa, opt.get("cropa")), plate(fb, opt.get("cropb"))
if opt.get("first") == "b":
    pa, pb = pb, pa
tw, th = W // n, H // n
ta, tb = pa.resize((tw, th), Image.LANCZOS), pb.resize((tw, th), Image.LANCZOS)
sheet = Image.new("RGB", (W, H))
for r in range(n):
    for c in range(n):
        sheet.paste(tb if (r + c) % 2 else ta, (c * tw, r * th))
sheet.save(out)
print(out, f"{n}x{n}", f"tile {tw}x{th}")
