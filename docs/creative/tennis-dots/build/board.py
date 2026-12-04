# Check board: each row is a draft, starting with the owner's supplier pack crop, then its listing photos and size card.
import json, os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, "..")
P = json.load(open(f"{B}/shopify/listing.json"))["drafts"]
PK = {p["id"]: p for p in json.load(open(f"{B}/build/packs.json"))["packs"]}; PH = json.load(open(f"{B}/build/packs.json"))["photos"]
def font(sz):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        try: return ImageFont.truetype(f, sz)
        except Exception: pass
    return ImageFont.load_default()
F = font(18); tw, th = 230, 286
rows = [p for p in P]
sheet = Image.new("RGB", (6 * (tw + 8) + 8, len(rows) * (th + 34) + 8), "white"); d = ImageDraw.Draw(sheet)
for r, p in enumerate(rows):
    y = 8 + r * (th + 34); d.text((8, y), f"{p['title']}  ·  {p['sku']}  ·  ₹{p['price']:,}  ·  {p['units']} pcs  ·  pack {p['pack']}", fill="black", font=F)
    pid = p["pack"].split()[0].rstrip(",")
    pk = PK[pid]; im = Image.open(PH[pk["photo"]]).convert("RGB").crop(pk["box"]); im.thumbnail((tw, th))
    tiles = [im] + [Image.open(f"{B}/exports/{f}").convert("RGB") for f in sorted(os.listdir(f"{B}/exports")) if f.startswith(p["handle"] + "-0")]
    tiles.append(Image.open(f"{B}/shopify/{p['handle']}-size-guide.jpg").convert("RGB"))
    for i, t in enumerate(tiles[:6]):
        t = t.copy(); t.thumbnail((tw, th)); sheet.paste(t, (8 + i * (tw + 8), y + 26))
sheet.save(f"{B}/board.jpg", quality=84); print(sheet.size)
