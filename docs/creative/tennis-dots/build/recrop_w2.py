# Re-crop the "worn close" (W2) frame of four Filament sets so the top edge sits at the upper lip, as in the W1 frames.
# The 12 Dec -03 exports showed the nose at the top (drafts_audit.md, "Face rule"). No generation: the same masters, cropped.
# Usage: python3 -I recrop_w2.py   -> exports/<handle>-03.jpg (1288 x 1600); the old file goes to superseded/<handle>-03_nose.jpg
import os, shutil
from PIL import Image

H = os.path.dirname(os.path.abspath(__file__))
TD = os.path.dirname(H)
GEN = os.path.join(TD, "..", "stock-dec12", "gen")
EXP = os.path.join(TD, "exports")
BOX = (55, 150, 1737, 2240)   # the upper lip's top edge is at y = 150 in all four masters (checked); 1682 x 2090 is 1288:1600
HANDLES = ("noir-filament-bracelet-silver", "verdant-filament-bracelet", "rouge-filament-bracelet", "crystal-filament-bracelet-rose-tone")

for h in HANDLES:
    src = os.path.join(GEN, h, "W2.jpg")
    dst = os.path.join(EXP, f"{h}-03.jpg")
    old = os.path.join(H, "superseded", f"{h}-03_nose.jpg")
    im = Image.open(src).convert("RGB")
    assert im.size == (1792, 2240), (h, im.size)
    if not os.path.exists(old):
        shutil.copy2(dst, old)
    out = im.crop(BOX).resize((1288, 1600), Image.LANCZOS)
    out.save(dst, quality=93, subsampling=0)
    print(h, out.size, os.path.getsize(dst))
