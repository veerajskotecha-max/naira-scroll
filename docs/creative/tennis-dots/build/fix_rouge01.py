# 13 Dec: rouge-riviere-bracelet-01 has one stone (right side, x 1005-1060, y 495-585) with a violet cast, the tint the owner rejected.
# Shift that stone's violet pixels (HSV hue 280-350) to the crimson of its neighbours (hue ~355), keeping saturation and value,
# with a feathered spatial mask so nothing outside the stone moves. Writes the fixed file over the export; keeps the original as *_orig.jpg.
import sys, os
import numpy as np
from PIL import Image, ImageFilter
p = sys.argv[1]; orig = p.replace(".jpg", "_orig.jpg")
if not os.path.exists(orig): os.rename(p, orig)   # moved afterwards to build/superseded/rouge-riviere-bracelet-01_violet_stone.jpg
im = Image.open(orig).convert("RGB")
hsv = np.asarray(im.convert("HSV")).astype(float)
H = hsv[..., 0] * 360 / 255; S = hsv[..., 1] / 255; V = hsv[..., 2] / 255
box = Image.new("L", im.size, 0); box.paste(255, (995, 485, 1068, 595))
spatial = np.asarray(box.filter(ImageFilter.GaussianBlur(6))).astype(float) / 255
hue_w = np.clip((350 - H) / 10, 0, 1) * (H >= 280)          # full shift below 340, fading out by 350
w = spatial * hue_w * (S > 0.2)
target = 355.0
Hn = H + w * (target - H)
hsv2 = hsv.copy(); hsv2[..., 0] = np.round(Hn % 360 * 255 / 360)
out = Image.fromarray(hsv2.astype(np.uint8), "HSV").convert("RGB")
# outside the feathered box, keep the original bytes exactly
a0 = np.asarray(im); a1 = np.asarray(out); m = (w > 0)[..., None]
res = np.where(m, a1, a0)
Image.fromarray(res).save(p, quality=95, subsampling=0)
print("pixels changed:", int(m.sum()), "max weight", round(float(w.max()), 2))
