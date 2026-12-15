# -*- coding: utf-8 -*-
"""Colour-coded single-product ads, 15 Dec.

Style: one piece on a seamless paper cove dyed to match it, the NAIRA wordmark set
full-width across the top, a drop label and the product name under it, and a small
"Key : Value" spec block in the bottom-left corner. The photo is never edited;
only type is laid over it.

Run:  python3 -I -B build/make_ads.py          (from docs/creative/colour-coded-15dec)
Out:  ads/<id>-<product>-<colour>-1080x1350.jpg  and  ads/00-contact.jpg
"""
import html, json, os, subprocess, sys
from PIL import Image

BUILD = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(BUILD)
REPO = os.path.abspath(os.path.join(BASE, "..", "..", ".."))
BRAND = os.path.join(REPO, "docs", "creative", "finished-ads", "brand")
INTER = "/usr/share/fonts/opentype/inter"
W, H = 1080, 1350

CFG = json.load(open(os.path.join(BUILD, "ads.json"), encoding="utf-8"))

CSS = """
@font-face{font-family:'InterL';src:url('file://INTER/Inter-Medium.otf');font-weight:500}
@font-face{font-family:'InterL';src:url('file://INTER/Inter-SemiBold.otf');font-weight:600}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:Wpx;height:Hpx;overflow:hidden;background:#000}
body{font-family:'InterL',sans-serif;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}
.ad{position:relative;width:Wpx;height:Hpx;overflow:hidden}
.photo{position:absolute;display:block}
.mark{position:absolute;left:44px;top:46px;width:992px;height:auto;display:block}
.labels{position:absolute;left:48px;right:48px;top:LABELTOPpx;display:flex;justify-content:space-between;
        align-items:baseline;color:#fff;font-weight:600;font-size:29px;letter-spacing:-.005em;line-height:1}
.spec{position:absolute;left:48px;bottom:42px;font-weight:500;font-size:19px;line-height:1.45;letter-spacing:.002em}
.site{position:absolute;right:48px;bottom:42px;font-weight:500;font-size:19px;line-height:1.45}
"""


def page(ad):
    z = ad.get("zoom", 1.0)
    dy = ad.get("shift_y", 0)
    pw, ph = W * z, H * z
    left = (W - pw) / 2 + ad.get("shift_x", 0)
    top = (H - ph) / 2 + dy
    css = (CSS.replace("INTER", INTER).replace("Wpx", f"{W}px").replace("Hpx", f"{H}px")
              .replace("LABELTOP", str(ad.get("label_top", 292))))
    spec = "<br>".join(html.escape(s) for s in ad["spec"])
    ink = ad["ink"]
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="ad">
  <img class="photo" src="file://{os.path.join(BASE, ad['photo'])}"
       style="left:{left:.1f}px;top:{top:.1f}px;width:{pw:.1f}px;height:{ph:.1f}px">
  <img class="mark" src="file://{os.path.join(BRAND, 'logo_white.png')}">
  <div class="labels"><span>{html.escape(CFG['drop'])}</span><span>{html.escape(ad['name'])}</span></div>
  <div class="spec" style="color:{ink}">{spec}</div>
  <div class="site" style="color:{ink}">{html.escape(CFG['site'])}</div>
</div></body></html>"""


def render(only=None):
    """Write one HTML page per ad, screenshot them all with Playwright (Node), save as JPEG."""
    out = os.path.join(BASE, "ads")
    tmp = os.path.join(BUILD, ".tmp")
    os.makedirs(out, exist_ok=True)
    os.makedirs(tmp, exist_ok=True)
    ads = [a for a in CFG["ads"] if not only or a["id"] in only]
    args = []
    for ad in ads:
        hp = os.path.join(tmp, f"{ad['id']}.html")
        open(hp, "w", encoding="utf-8").write(page(ad))
        args += [hp, os.path.join(tmp, f"{ad['id']}.png")]
    env = dict(os.environ, NODE_PATH="/opt/node-tools/node_modules")
    subprocess.run(["node", os.path.join(BUILD, "shoot.cjs"), str(W), str(H), *args], check=True, env=env)
    made = []
    for ad in ads:
        dst = os.path.join(out, ad["file"])
        Image.open(os.path.join(tmp, f"{ad['id']}.png")).convert("RGB").save(
            dst, "JPEG", quality=93, optimize=True, progressive=True)
        made.append(dst)
        print("wrote", os.path.relpath(dst, BASE))
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)
    return made


def contact(files):
    tw, th, gap = 540, 675, 24
    sheet = Image.new("RGB", (gap + len(files) * (tw + gap), th + 2 * gap), (244, 242, 238))
    for i, f in enumerate(files):
        sheet.paste(Image.open(f).convert("RGB").resize((tw, th), Image.LANCZOS), (gap + i * (tw + gap), gap))
    dst = os.path.join(BASE, "ads", "00-contact.jpg")
    sheet.save(dst, "JPEG", quality=90, optimize=True)
    print("wrote", os.path.relpath(dst, BASE))


if __name__ == "__main__":
    only = set(sys.argv[1:]) or None
    files = render(only)
    if not only:
        contact(files)
