# 13 Dec: photos and card for the silver Filament bracelet from the purple pack (stock video 1, 13-14.5 s: fine round
# stones, medium purple, silver metal, 12 units). Listed since 5 Dec as "Lilac Filament Bracelet — Silver" (ADT54-LV-SV)
# with pixel-recoloured photos that the 12 Dec audit failed. The owner's rule is plain house colours ("like the baguette
# ones": amethyst, crystal, navy, noir, pink, rouge), so the new set is amethyst purple, named Amethyst Filament Bracelet
# — Silver (the rename needs the owner's yes).
# Masters: stock-dec12/gen/amethyst-filament-bracelet-silver/{H,W1,W2,M}.jpg, Higgsfield gpt_image_2_6 edits (2k, high) of
# the Aquarelle Lavender sources (H 3a4c0560, W1 d594a851, W2 995ed71e, M f378d1d9) with the house amethyst reference
# (amethyst-baguette-bracelet-04, d5dc0fc3): jobs 3938aafe, 1e0231a7, 451f6a44, 5b2f5dfa (8 credits).
# Export as for the other Filament sets: 01 is the full-width square at y0 = 448 (same composition as the Noir Filament
# — Silver packshot); 02 and 04 use tall(); 03 is cropped at the upper lip like recrop_w2.py.
# Usage: python3 -I amethyst_filament.py
import importlib.util, os
from PIL import Image

H = os.path.dirname(os.path.abspath(__file__)); TD = os.path.dirname(H)
GEN = os.path.join(TD, "..", "stock-dec12", "gen", "amethyst-filament-bracelet-silver")
EXP = os.path.join(TD, "exports"); SH = os.path.join(TD, "shopify")
HANDLE = "amethyst-filament-bracelet-silver"
TITLE = "Amethyst Filament Bracelet — Silver"
NOTE = "Round stones about 3 mm. Measurements are approximate, give or take 1 mm."

def tall(im):
    W, Ht = im.size; im = im.resize((1288, round(Ht * 1288 / W)), Image.LANCZOS); t = (im.height - 1600) // 2
    return im.crop((0, t, 1288, t + 1600))

m = {k: Image.open(os.path.join(GEN, f"{k}.jpg")).convert("RGB") for k in ("H", "W1", "W2", "M")}
assert all(im.size == (1792, 2240) for im in m.values())
outs = {
    "01": m["H"].crop((0, 448, 1792, 448 + 1792)).resize((1288, 1288), Image.LANCZOS),
    "02": tall(m["W1"]),
    "03": m["W2"].crop((55, 150, 1737, 2240)).resize((1288, 1600), Image.LANCZOS),
    "04": tall(m["M"]),
}
for n, im in outs.items():
    dst = os.path.join(EXP, f"{HANDLE}-{n}.jpg"); im.save(dst, quality=93, subsampling=0); print(dst, im.size)

s = importlib.util.spec_from_file_location("sg", os.path.join(TD, "..", "aditya-bracelets", "build", "sizeguide.py"))
SG = importlib.util.module_from_spec(s); s.loader.exec_module(SG)
card = os.path.join(SH, f"{HANDLE}-size-guide.jpg")
SG.card(TITLE, 17.5, note=NOTE).save(card, quality=93, subsampling=0); print(card)
