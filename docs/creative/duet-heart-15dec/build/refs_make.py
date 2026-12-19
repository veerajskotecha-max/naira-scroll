# Reference crops for the 15 Dec Oval Duet Ring reshoot, cut from the owner's own photos (refs/): one ring per crop from the four-ring
# table shot (IMG_8775) and the three worn rings from the size reference (IMG_8776). Crops only; nothing is painted or composited.
# Upscaled 2x (LANCZOS) so each ring reaches the generator at a usable size.
import os
from PIL import Image
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
four = Image.open(f"{H}/refs/duet-rings-four-colours.jpg"); worn = Image.open(f"{H}/refs/duet-rings-worn-size-ref.jpg")
CUT = {"olive": (four, (140, 425, 400, 685)), "sapphire": (four, (280, 310, 525, 555)), "citrine": (four, (445, 245, 665, 505)),
       "emerald": (four, (605, 180, 795, 465)), "worn_three": (worn, (150, 200, 560, 600))}
for k, (im, box) in CUT.items():
    c = im.crop(box); c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS)
    c.save(f"{H}/refs/crops/{k}.jpg", quality=95); print(k, c.size)
