import sys, json
import pymupdf
doc = pymupdf.open(sys.argv[1]); out = sys.argv[2]
res = []
for pno in range(6, 10):                      # pages 07-10
    page = doc[pno]
    for info in page.get_image_info(xrefs=True):
        x0, y0, x1, y1 = info['bbox']
        if (x1 - x0) < 60: continue
        xref = info['xref']
        base = doc.extract_image(xref)
        fn = f"{out}/p{pno+1:02d}_y{int(y0):03d}_x{int(x0):03d}_xref{xref}.{base['ext']}"
        open(fn, 'wb').write(base['image'])
        res.append(dict(page=pno + 1, bbox=[round(v, 2) for v in (x0, y0, x1, y1)], xref=xref, w=base['width'], h=base['height'], file=fn, smask=base.get('smask', 0)))
json.dump(res, open(f"{out}/tiles.json", 'w'), indent=1)
for r in res: print(r['page'], r['bbox'], r['xref'], r['w'], 'x', r['h'], 'smask', r['smask'])
print(len(res), 'images; page size', doc[6].rect)
