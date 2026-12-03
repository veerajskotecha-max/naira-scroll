# Listing exports for the seven colours: <handle>-01 the packshot as a SQUARE 1288 cover (Meta pads a tall cover with white
# bars), -02 worn, -03 worn close, -04 close-up at 1288x1600, and the 1600x1600 size card drawn by the house drawer
# (../aditya-bracelets/build/sizeguide.py). The silver tone bracelet's worn and close-up frames are the earlier shoot of the
# slim clear silver tone bracelet itself (../aditya-bracelets/exports/clarte-baguette-bracelet-silver-06..08.jpg, the frames
# every other colour was derived from); its packshot is the corrected packshot with the metal turned silver tone.
# Usage: python3 -I export.py -> ../exports/, ../shopify/<handle>-size-guide.jpg, ../board.jpg
import importlib.util, json, os, shutil
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "out"); EXP = os.path.join(H, "../exports"); SH = os.path.join(H, "../shopify")
os.makedirs(EXP, exist_ok=True)
L = json.load(open(f"{SH}/listing.json"))
s = importlib.util.spec_from_file_location("sg", os.path.join(H, "../../aditya-bracelets/build/sizeguide.py")); SG = importlib.util.module_from_spec(s); s.loader.exec_module(SG)
Y0 = 210      # top row of the square cut of the 1792x2240 packshot: the loop sits in the middle of the tile
rows = []
for p in L:
    k, h = p["key"], p["handle"]; tiles = []
    for i, f in enumerate(("H", "W1", "W2", "M"), 1):
        dst = f"{EXP}/{h}-0{i}.jpg"
        if k == "crystal-silver" and f != "H":
            shutil.copyfile(os.path.join(H, f"../../aditya-bracelets/exports/clarte-baguette-bracelet-silver-0{i + 4}.jpg"), dst)
        else:
            im = Image.open(f"{OUT}/{k}_{f}.png").convert("RGB"); W, Ht = im.size
            if f == "H": im = im.crop((0, Y0, W, Y0 + W)).resize((1288, 1288), Image.LANCZOS)
            else:
                im = im.resize((1288, round(Ht * 1288 / W)), Image.LANCZOS); t = (im.height - 1600) // 2; im = im.crop((0, t, 1288, t + 1600))
            im.save(dst, quality=93, subsampling=0)
        tiles.append(Image.open(dst))
    SG.card(p["title"], 17.5, note="Baguettes about 5 × 2.5 mm, set crosswise. Measurements are approximate, give or take 1 mm.").save(f"{SH}/{h}-size-guide.jpg", quality=93, subsampling=0)
    rows.append((p, tiles))
ref = {"amethyst": "amethyst", "navy": "navy", "pink": "pink", "rouge": "red", "noir": "black_glimpse", "crystal": "clear_gold", "crystal-silver": "clear_silver"}
board = Image.new("RGB", (5 * 330 + 10, len(rows) * 420 + 10), "white"); d = ImageDraw.Draw(board)
for r, (p, tiles) in enumerate(rows):
    sup = Image.open(os.path.join(H, f"../refs/supplier_{ref[p['key']]}.jpg")).convert("RGB"); sup.thumbnail((320, 400)); board.paste(sup, (10, r * 420 + 14))
    for i, t in enumerate(tiles):
        t = t.copy(); t.thumbnail((320, 400)); board.paste(t, ((i + 1) * 330 + 10, r * 420 + 14))
    d.text((12, r * 420 + 1), p["title"], fill="black")
board.save(os.path.join(H, "../board.jpg"), quality=86)
print("exports", len(os.listdir(EXP)), "cards", len([f for f in os.listdir(SH) if f.endswith("size-guide.jpg")]))
