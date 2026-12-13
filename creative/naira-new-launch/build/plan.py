"""Print, slide by slide, everything needed to hand-write the slides.

usage: python3 -I plan.py products.json build_dir
"""
import json, re, sys
from pathlib import Path

P = json.load(open(sys.argv[1])); B = Path(sys.argv[2])
blobs = json.load(open(B / 'blobs.json')); slots = json.load(open(B / 'slots.json'))
H = {n['handle']: i for i, n in enumerate(P)}

# deck order of pieces (product index), numbered N° 01..66 in this order
ORDER = [53, 57, 58, 51, 55, 56, 49, 50, 40, 9, 13, 12, 11, 10,          # earrings 01-14
         61, 65, 64, 63, 52, 54, 47, 46, 45, 62, 42,                      # rings 15-25
         59, 60, 48, 41, 8, 7, 6, 5, 4,                                   # necklaces & sets 26-34
         43, 44, 33, 34, 35, 36, 37, 38, 39, 30, 32, 29, 31,              # bracelets 35-47
         26, 1, 2, 3, 0, 24, 25, 23, 22, 21, 28, 27,                      # 48-59
         18, 19, 20, 14, 15, 16, 17]                                      # 60-66
assert len(ORDER) == 66 and len(set(ORDER)) == 66
NO = {p: i + 1 for i, p in enumerate(ORDER)}

def lede(p):
    d = re.sub(r'\s+', ' ', P[p]['description'] or '').strip()
    d = d.split('STYLING TIP')[0]
    m = re.match(r'(.+?[.])\s', d + ' ')
    return m.group(1) if m else d[:80]

def tip(p):
    d = re.sub(r'\s+', ' ', P[p]['description'] or '')
    m = re.search(r'STYLING TIP:\s*(.+?)(?:Details|$)', d)
    return m.group(1).strip() if m else ''

def price(p):
    v = float(P[p]['priceRangeV2']['minVariantPrice']['amount'])
    return f"₹{v:,.0f}"

def status(p):
    return 'live' if P[p]['status'] == 'ACTIVE' else 'soon'

out = []
for p in ORDER:
    h = P[p]['handle']
    imgs = {s['role']: (n, blobs[n], s['alt']) for n, s in slots.items() if s['p'] == p}
    out.append({'no': NO[p], 'p': p, 'title': P[p]['title'], 'price': price(p), 'status': status(p),
                'lede': lede(p), 'tip': tip(p), 'imgs': imgs})
json.dump(out, open(B / 'pieces.json', 'w'), ensure_ascii=False, indent=1)
for r in out:
    print(f"N°{r['no']:02d} [{r['status']}] {r['title']} {r['price']} | {r['lede']}")
    for role, (n, url, alt) in sorted(r['imgs'].items()):
        print(f"     {role:4s} {url}  alt: {alt}")
    if r['no'] in (7, 10, 15):
        print('     TIP:', r['tip'])
live = sum(r['status'] == 'live' for r in out)
print('live', live, 'soon', 66 - live)
for rng, name in [((1, 14), 'earrings'), ((15, 25), 'rings'), ((26, 34), 'neck+sets'), ((35, 66), 'bracelets')]:
    sub = [r for r in out if rng[0] <= r['no'] <= rng[1]]
    print(name, len(sub), 'live', sum(r['status'] == 'live' for r in sub))
