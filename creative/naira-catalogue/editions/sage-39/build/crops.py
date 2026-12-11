"""Crop each replacement photo to the tile shape (118.4 x 104.2 pt), framing the piece like the catalogue's plinth tiles.
Boxes are the piece's bounds as fractions of the source photo (x0, y0, x1, y1); m is how much room to leave around it."""
from pathlib import Path
from PIL import Image, ImageFilter
S = Path('/tmp/claude-0/s/896510294742/scratchpad/cat')
TILE_A = 118.4 / 104.2                 # tile aspect, from the PDF
GAP_PT, BAND_H = 1.6, (104.2 - 1.6) / 2  # split tiles: two bands with a hairline of page colour between them
BAND_A = 118.4 / BAND_H
OUT_W = 740                            # about 450 dpi at tile size: sharp in print, light for WhatsApp
PAGE_BG = (245, 244, 239)

def crop_to(im, box, aspect, m):
    W, H = im.size
    x0, y0, x1, y1 = box[0] * W, box[1] * H, box[2] * W, box[3] * H
    cx, cy, bw, bh = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0), (y1 - y0)
    ch = max(bh * m, bw * m / aspect); cw = ch * aspect
    if cw > W: cw = W; ch = cw / aspect
    if ch > H: ch = H; cw = ch * aspect
    left = min(max(cx - cw / 2, 0), W - cw); top = min(max(cy - ch / 2, 0), H - ch)
    return im.crop((round(left), round(top), round(left + cw), round(top + ch)))

def single(src, box, m=1.55):
    im = Image.open(src).convert('RGB')
    c = crop_to(im, box, TILE_A, m)
    return c.resize((OUT_W, round(OUT_W / TILE_A)), Image.LANCZOS)

def split(top, bottom):
    """top/bottom: (src, box, m) for two colour variants stacked in one tile."""
    H = round(OUT_W / TILE_A); bh = round(H * BAND_H / 104.2); gap = H - 2 * bh
    canvas = Image.new('RGB', (OUT_W, H), PAGE_BG)
    for k, (src, box, m) in enumerate((top, bottom)):
        im = Image.open(src).convert('RGB')
        band = crop_to(im, box, OUT_W / bh, m).resize((OUT_W, bh), Image.LANCZOS)
        canvas.paste(band, (0, 0 if k == 0 else bh + gap))
    return canvas

shop, tiles = S / 'shop', S / 'tiles'
cur_crystal = sorted(tiles.glob('p10_y321_x172_*'))[0]
JOBS = {   # tile name -> image
 'Torsade Huggies':          lambda: single(shop / 'torsade-huggies__0.jpg', (0.32, 0.29, 0.76, 0.53), 1.75),
 'Cushion Solitaire Studs':  lambda: single(shop / 'cushion-solitaire-studs__0.png', (0.38, 0.35, 0.64, 0.56), 2.1),
 'Bold Dome Huggies':        lambda: single(shop / 'bold-dome-huggies__0.jpg', (0.17, 0.22, 0.81, 0.53), 1.45),
 'Heart Solitaire Huggies':  lambda: single(shop / 'heart-solitaire-huggies__0.jpg', (0.40, 0.29, 0.63, 0.59), 1.7),
 'Solitaire Charm Huggies':  lambda: single(shop / 'solitaire-charm-huggies__0.jpg', (0.28, 0.17, 0.70, 0.64), 1.6),
 'Prism Cluster Studs':      lambda: single(shop / 'prism-cluster-studs__0.jpg', (0.17, 0.41, 0.89, 0.53), 1.13),
 'Aqua Heart Drops':         lambda: single(shop / 'aqua-heart-drops__0.jpg', (0.26, 0.04, 0.74, 0.63), 1.38),
 'Twin Cluster Open Ring':   lambda: single(shop / 'twin-cluster-open-ring__0.jpg', (0.24, 0.27, 0.72, 0.81), 1.55),
 'Lilac Papillon Ring':      lambda: single(shop / 'lilac-papillon-ring__0.jpg', (0.09, 0.30, 0.93, 0.76), 1.3),
 'Marquise Molten Bar Ring': lambda: single(shop / 'marquise-molten-bar-ring__0.jpg', (0.28, 0.11, 0.69, 0.76), 1.35),
 'Pavé Wrap Ring':           lambda: single(shop / 'pav-wrap-ring__0.jpg', (0.37, 0.29, 0.63, 0.73), 1.5),
 'Molten Panel Bangle':      lambda: single(shop / 'molten-panel-bangle__0.jpg', (0.27, 0.14, 0.69, 0.63), 1.4),
 'Pearl Link Bracelet':      lambda: single(shop / 'pearl-link-bracelet__0.png', (0.24, 0.14, 0.81, 0.46), 1.4),
 'Bougainvillea Vine Bracelet (fuchsia + violet)': lambda: split(
        (shop / 'bougainvillea-fuchsia__0.jpg', (0.11, 0.17, 0.93, 0.51), 1.12),
        (shop / 'bougainvillea-violet__0.jpg', (0.11, 0.17, 0.93, 0.51), 1.12)),
 'Baguette Tennis Bracelet (ruby + crystal)': lambda: split(
        (shop / 'baguette-tennis-ruby__0.jpg', (0.13, 0.225, 0.89, 0.655), 1.0),
        (cur_crystal, (0.06, 0.195, 0.97, 0.735), 1.0)),
}

if __name__ == '__main__':
    import json, re
    out = S / 'new'; out.mkdir(exist_ok=True)
    for name, fn in JOBS.items():
        im = fn(); p = out / (re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-') + '.jpg')
        im.save(p, quality=90, subsampling=0, optimize=True); print(f'{im.size[0]}x{im.size[1]}  {p.name}')
