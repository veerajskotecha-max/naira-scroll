"""Crop every deck image slot from the downloaded Shopify photos.

usage: python3 -I crop.py products.json raw_dir out_dir
Writes <out_dir>/<handle>--<role>.jpg and <out_dir>/../slots.json
"""
import json, sys
from pathlib import Path
from PIL import Image

P = json.load(open(sys.argv[1]))
RAW = Path(sys.argv[2]); OUT = Path(sys.argv[3]); OUT.mkdir(parents=True, exist_ok=True)
H = {i: n['handle'] for i, n in enumerate(P)}

S = []  # (product, img, role, w, h, cx, cy, wf)
def add(p, k, role, w, h, cx=.5, cy=.5, wf=None):
    S.append((p, k, role, w, h, cx, cy, wf))

# cover swatch wall, 3 x 3, display 330 x 360
for p, k, cx, cy, role in [
    (24, 0, .42, .52, 'cv'), (37, 0, .35, .64, 'cv'), (21, 0, .45, .50, 'cv'),
    (25, 0, .50, .55, 'cv'), (26, 2, .50, .55, 'cv'), (39, 0, .40, .64, 'cv'),
    (23, 0, .55, .55, 'cv'), (22, 0, .50, .50, 'cv'), (28, 0, .50, .50, 'cv')]:
    add(p, k, role, 660, 720, cx, cy, .5)

# chapter openers, half bleed 960 x 1080
for p, k in [(56, 3), (47, 3), (41, 1), (24, 2)]:
    add(p, k, 'op', 1152, 1296)

# duo slides: plinth square 430, worn 344 x 430
DUO = [(53, 3, 2), (57, 0, 3), (58, 0, 3), (51, 0, 3), (55, 0, 4), (56, 0, 2),
       (50, 3, 0), (40, 1, 0), (13, 3, 2), (12, 3, 1), (11, 3, 2), (10, 0, 2),
       (65, 0, 1), (64, 2, 1), (63, 2, 1), (52, 0, 2), (54, 0, 3), (47, 0, 2),
       (46, 0, 3), (45, 0, 3), (62, 1, 0), (42, 3, 2),
       (59, 0, 2), (60, 0, 3), (48, 0, 3), (41, 0, 2), (8, 3, 1), (7, 0, 1),
       (43, 0, 2), (44, 0, 3)]
ZOOM = {57: (.50, .47, .6), 58: (.47, .42, .6)}
for p, a, b in DUO:
    if p in ZOOM:
        add(p, a, 'sq', 860, 860, *ZOOM[p])
    else:
        add(p, a, 'sq', 860, 860)
    add(p, b, 'ww', 688, 860)

# heroes: big 720 x 1080, small squares
add(49, 2, 'big', 960, 1440); add(49, 1, 's1', 608, 608); add(49, 0, 's2', 608, 608); add(49, 3, 's3', 608, 608)
add(9, 2, 'big', 960, 1440);  add(9, 0, 's1', 608, 608);  add(9, 4, 's2', 608, 608);  add(9, 3, 's3', 608, 608)
add(61, 1, 'big', 960, 1440); add(61, 0, 's1', 840, 840); add(61, 2, 's2', 840, 840)

# bezel sets triptych: worn 640 x 540, set on plinth 640 x 300
for p in (6, 5, 4):
    add(p, 1, 'tw', 1280, 1080)
    add(p, 0, 'tp', 1280, 600, .5, .47)

# colour bands: plinth row + macro row, 274 tall
def band(items, w):
    for p, a, b in items:
        add(p, a, 'bp', w, 548, .5, .45 if w > 548 else .5)
        add(p, b, 'bm', w, 548)
band([(33, 1, 0), (34, 1, 0), (35, 1, 0), (36, 1, 0), (37, 1, 0), (38, 2, 0), (39, 2, 0)], 548)
band([(30, 1, 0), (32, 1, 0), (29, 1, 0), (31, 1, 0)], 960)
band([(26, 0, 2), (1, 0, 3), (2, 0, 3), (3, 0, 3), (0, 0, 3)], 768)
band([(24, 1, 0), (25, 1, 0), (23, 1, 0), (22, 1, 0), (21, 1, 0), (28, 1, 0), (27, 0, 1)], 548)
band([(18, 0, 1), (19, 0, 2), (20, 0, 3), (14, 0, 3), (15, 0, 3), (16, 0, 3), (17, 1, 0)], 548)

slots = {}
for p, k, role, w, h, cx, cy, wf in S:
    src = Image.open(RAW / f"{H[p]}__{k}.jpg").convert('RGB')
    W, Hh = src.size; a = w / h
    if wf is None:
        cw = min(W, Hh * a)
    else:
        cw = W * wf
    ch = cw / a
    x0 = min(max(cx * W - cw / 2, 0), W - cw)
    y0 = min(max(cy * Hh - ch / 2, 0), Hh - ch)
    box = tuple(round(v) for v in (x0, y0, x0 + cw, y0 + ch))
    im = src.crop(box)
    if im.width < w:  # never upscale; keep the crop's own pixels
        w2, h2 = im.width, round(im.width / a)
    else:
        w2, h2 = w, h
    im = im.resize((w2, h2), Image.LANCZOS)
    name = f"{H[p]}--{role}.jpg"
    if name in slots:
        raise SystemExit(f"duplicate slot {name}")
    im.save(OUT / name, quality=82, optimize=True, progressive=True)
    slots[name] = {'p': p, 'k': k, 'role': role, 'size': [w2, h2], 'alt': P[p]['imgs'][k].get('alt') or ''}

json.dump(slots, open(OUT.parent / 'slots.json', 'w'), ensure_ascii=False, indent=1)
tot = sum((OUT / n).stat().st_size for n in slots)
print(len(slots), 'images', round(tot / 1e6, 1), 'MB')
small = [(n, s['size']) for n, s in slots.items() if s['size'][0] < 500]
print('smaller than planned:', [(n, s) for n, s in slots.items() if False])
