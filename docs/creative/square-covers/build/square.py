# Cuts a square cover from a tall listing photo for Meta catalogue ads (Meta puts white bars beside a cover that is not
# square). The full width is kept and nothing is resized: the square is rows y0 .. y0+W of the original, with y0 chosen by
# eye per photo (covers.json) so the whole piece sits in the middle of the tile. A PNG original is saved as PNG (the cut is
# lossless). A JPEG original is cut on a 16 px row boundary and saved with its own quantisation tables and chroma
# subsampling, so its 8x8 blocks land where they were and the picture is not degraded a second time.
# Usage: python3 -I square.py SRC_DIR OUT_DIR   (reads ../covers.json; SRC_DIR holds <key>.png|jpg, the untouched originals)
#   -> OUT_DIR/<key>.<ext> and OUT_DIR/sheet_<n>.jpg (original with the cut drawn on it, beside the square)
import json, os, sys
from PIL import Image, ImageDraw, JpegImagePlugin
H = os.path.dirname(os.path.abspath(__file__)); SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
L = json.load(open(os.path.join(H, "../covers.json")))
pairs = []
for c in L:
    ext = "png" if c["mime"] == "image/png" else "jpg"
    im = Image.open(os.path.join(SRC, f"{c['key']}.{ext}")); W, Ht = im.size; y0 = c["y0"]
    assert (W, Ht) == (c["w"], c["h"]) and Ht > W and 0 <= y0 <= Ht - W, c["key"]
    sq = im.crop((0, y0, W, y0 + W)); dst = os.path.join(OUT, f"{c['key']}.{ext}"); icc = im.info.get("icc_profile")
    if ext == "png":
        sq.save(dst, optimize=True, **({"icc_profile": icc} if icc else {}))
    else:
        assert y0 % 16 == 0, f"{c['key']}: a JPEG is cut on a 16 px row"
        sq.save(dst, "JPEG", qtables=im.quantization, subsampling=JpegImagePlugin.get_sampling(im), optimize=True,
                **({"icc_profile": icc} if icc else {}))
    out = Image.open(dst); assert out.size == (W, W)
    print(f"{c['key']:40s} {W}x{Ht} -> {W}x{W} y0={y0:4d} {os.path.getsize(dst) // 1024:5d} KB  {c['role']}")
    a = im.convert("RGB").copy(); d = ImageDraw.Draw(a); d.rectangle((4, y0, W - 5, y0 + W - 1), outline=(0, 150, 255), width=max(6, W // 230))
    a.thumbnail((400, 500)); b = out.convert("RGB").resize((500, 500), Image.LANCZOS); pairs.append((c, a, b))
for k in range(0, len(pairs), 6):
    sheet = Image.new("RGB", (3 * 930, 2 * 540), "white"); d = ImageDraw.Draw(sheet)
    for i, (c, a, b) in enumerate(pairs[k:k + 6]):
        x, y = (i % 3) * 930 + 8, (i // 3) * 540 + 8
        d.text((x, y), f"{c['title']} ({c['role']})", fill="black"); sheet.paste(a, (x, y + 22)); sheet.paste(b, (x + 410, y + 22))
    sheet.save(os.path.join(OUT, f"sheet_{k // 6 + 1}.jpg"), quality=88)
