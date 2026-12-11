"""Swap the price-list tile images in place: same slots, same size, everything else in the PDF untouched."""
import json, re, sys
from pathlib import Path
import pymupdf
S = Path('/tmp/claude-0/s/896510294742/scratchpad/cat')
src, dst = sys.argv[1], sys.argv[2]
tiles = {t['name']: t for t in json.load(open(S / 'tiles' / 'tiles_named.json'))}
doc = pymupdf.open(src)
done = []
for img in sorted((S / 'new').glob('*.jpg')):
    name = next(n for n in tiles if re.sub(r'[^a-z0-9]+', '-', n.lower()).strip('-') == img.stem)
    t = tiles[name]; page = doc[t['page'] - 1]
    page.replace_image(t['xref'], filename=str(img))
    done.append((t['page'], name))
doc.save(dst, garbage=3, deflate=True, deflate_images=False)
for p, n in sorted(done): print(p, n)
print(len(done), 'tiles replaced ->', dst)
