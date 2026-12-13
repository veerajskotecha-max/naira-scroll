"""Rebuild the deck's slides from the old slide files: one cream ground, sage chapter pages, one paper-flower motif.
New pictures are referenced as asset:<file> until uploaded (publish swaps in /_blob ids)."""
import html
import os
import re
from bs4 import BeautifulSoup

L = '/tmp/claude-0/s/896510294742/scratchpad/launch/'
OLD = L + 'old-slides/'
NEW = L + 'deck/project/slides/'
E = html.escape


def soup(id_):
    return BeautifulSoup(open(OLD + id_ + '.html').read(), 'html.parser').section


def txt(el):
    return E(el.get_text().strip()) if el else ''


def inner(el):
    """Inner HTML (keeps <br>, spans), escaped."""
    return el.decode_contents().replace('<br/>', '<br>').strip()


def img(el):
    return el['src'], E(el.get('alt', ''), quote=True)


def meta_html(m):
    return str(m)


def foot(hero=False):
    return f'<div class="foot{" foot-hero" if hero else ""}"><p>NAIRA PETITE · THE NEW EDIT</p><p class="pg"></p></div>'



# photos replaced in this revision: (slide, old src) -> (new src, new alt)
SWAP = {
    ('r-03', '/_blob/1bc6f46d96913dfe052af3b49b8bf121'): ('asset:marquise-baguette-plinth.jpg', 'Marquise Baguette Open Ring — lying on a cream plaster block, the full piece'),
}

out = {}

# ------------------------------------------------------------------ duo
duo_ids = ['e-01', 'e-02', 'e-03', 'e-04', 'e-05', 'e-06', 'r-01', 'r-02', 'r-03', 'r-04', 'r-05', 'n-01', 'n-02', 'n-03', 'b-01']
for n, sid in enumerate(duo_ids):
    s = soup(sid)
    var = 'a' if n % 2 == 0 else 'b'
    rh = s.select('.runhead p')
    imgs = s.select('.duo-imgs')
    names = s.select('.name')
    ledes = s.select('.lede')
    metas = s.select('.meta')
    phs = []
    for k in range(2):
        sq = imgs[k].select_one('.sq')
        ww = imgs[k].select_one('.ww')
        sq_src, sq_alt = img(sq)
        ww_src, ww_alt = img(ww)
        if (sid, ww_src) in SWAP:
            ww_src, ww_alt = SWAP[(sid, ww_src)]
        no = metas[k].select_one('.no').get_text().replace('N°', '').strip()
        phs.append(f'''    <div class="ph{' ph-r' if k == 1 else ''}">
      <img class="card" src="{ww_src}" alt="{ww_alt}">
      <img class="disc" src="{sq_src}" alt="{sq_alt}">
    </div>''')
    out[sid] = f'''<section id="{sid}" class="duo" data-transition="fade">
  <img class="bg" src="asset:bg2-duo-{var}.jpg" alt="">
  <div class="runhead"><p class="eyebrow">{txt(rh[0])}</p><p class="eyebrow">{txt(rh[1])}</p></div>
  <div class="duo-grid">
{phs[0]}
{phs[1]}
    <h2 class="name">{txt(names[0])}</h2>
    <h2 class="name">{txt(names[1])}</h2>
    <p class="lede">{txt(ledes[0])}</p>
    <p class="lede">{txt(ledes[1])}</p>
    {metas[0]}
    {metas[1]}
  </div>
  {foot()}
  {s.aside}
</section>'''

# ------------------------------------------------------------------ hero
for sid in ('e-tusk', 'e-fish', 'r-triad'):
    s = soup(sid)
    big_src, big_alt = img(s.select_one('.hero-img'))
    thumbs = [img(t) for t in s.select('.thumbs img')]
    if sid == 'r-triad':
        big_src, big_alt = 'asset:triad-hero.jpg', 'Triad Two-Finger Ring — macro detail of the three stones on a cream plaster block'
        thumbs = [t for t in thumbs if 'plinth' in t[1] or 'plaster block, the full ring' in t[1]]
    no = s.select_one('.meta .no').get_text().replace('N°', '').strip()
    discs = '\n'.join(f'      <img class="tdisc td{i + 1}" src="{a}" alt="{b}">' for i, (a, b) in enumerate(thumbs))
    nthumb = len(thumbs)
    out[sid] = f'''<section id="{sid}" class="hero" data-transition="fade">
  <img class="hero-img" src="{big_src}" alt="{big_alt}">
  <div class="hero-body">
    <div>
      <p class="eyebrow">{txt(s.select_one('.eyebrow'))}</p>
      <h2 class="hero-name">{txt(s.select_one('.hero-name'))}</h2>
      <p class="hero-lede">{txt(s.select_one('.hero-lede'))}</p>
      {s.select_one('.meta')}
      <p class="hero-detail">{txt(s.select_one('.hero-detail'))}</p>
    </div>
    <div class="thumbs n{nthumb}">
{discs}
    </div>
  </div>
  {foot(True)}
  {s.aside}
</section>'''

# ------------------------------------------------------------------ openers
_OPALT = 'Three Naira flowers in cut paper, cream and blush on sage stems, rising from the lower right'
_OPART = 'The artwork: the Naira flower, cut in paper.'
OPN = {
    'ch-earrings': ('op2-earrings.jpg', _OPALT, _OPART, ''),
    'ch-rings': ('op2-rings.jpg', _OPALT, _OPART, ''),
    'ch-necklaces': ('op2-necklaces.jpg', _OPALT, _OPART, ''),
    'ch-bracelets': ('op2-bracelets.jpg', _OPALT, _OPART, ''),
}
for sid, (bg, alt, art, dark) in OPN.items():
    s = soup(sid)
    aside = s.aside.get_text().strip()
    aside = re.sub(r'\s*Pictured:.*$', '', aside) + ' ' + art
    ps = s.select('.op-text p, .op-text h2')
    eyebrow, title, dek, num, numlab = [txt(p) for p in ps]
    title = inner(s.select_one('.op-title'))
    out[sid] = f'''<section id="{sid}" class="opener sage" data-transition="fade">
  <img class="bg" src="asset:{bg}" alt="{E(alt, quote=True)}">
  <div class="op-text">
    <div>
      <p class="eyebrow ink">{eyebrow}</p>
      <h2 class="op-title">{title}</h2>
      <p class="op-dek">{dek}</p>
    </div>
    <div>
      <p class="op-num">{num}</p>
      <p class="eyebrow ink">{numlab}</p>
    </div>
  </div>
  <aside>{E(aside)}</aside>
</section>'''

# ------------------------------------------------------------------ sets
s = soup('n-sets')
cols = []
for i, c in enumerate(s.select('.set-col')):
    w_src, w_alt = img(c.select_one('.set-w'))
    p_src, p_alt = img(c.select_one('.set-p'))
    no = c.select_one('.no').get_text().replace('N°', '').strip()
    cols.append((w_src, w_alt, p_src, p_alt, str(c.select_one('.meta')), txt(c.select_one('.name')), txt(c.select_one('.lede')), no))
phs = '\n'.join(f'''    <div class="sph s{i + 1}">
      <img class="card scw" src="{c[0]}" alt="{c[1]}">
      <img class="card scp" src="{c[2]}" alt="{c[3]}">
    </div>''' for i, c in enumerate(cols))
names = '\n'.join(f'    <h2 class="name sname">{c[5]}</h2>' for c in cols)
ledes = '\n'.join(f'    <p class="lede">{c[6]}</p>' for c in cols)
metas = '\n'.join(f'    {c[4]}' for c in cols)
out['n-sets'] = f'''<section id="n-sets" class="sets" data-transition="fade">
  <div class="runhead"><p class="eyebrow">III · NECKLACES &amp; SETS</p><p class="eyebrow">N° 32 — 34 · THE BEZEL SETS</p></div>
  <div class="sets-grid">
{phs}
{names}
{ledes}
{metas}
  </div>
  {foot()}
  {s.aside}
</section>'''

# ------------------------------------------------------------------ bands
for n, sid in enumerate(('b-baguette', 'b-classique', 'b-riviere', 'b-ovale-carre', 'b-filament')):
    s = soup(sid)
    bcols = s.select('.bcol')
    k = len(bcols)
    cards = []
    for c in bcols:
        a, b = c.select('.bimg')
        a_src, a_alt = img(a)
        b_src, b_alt = img(b)
        lab = c.select_one('.blabel')
        cards.append(f'''    <div class="bcard">
      <img class="bimg" src="{a_src}" alt="{a_alt}">
      <img class="bimg" src="{b_src}" alt="{b_alt}">
      {lab}
    </div>''')
    out[sid] = f'''<section id="{sid}" class="band k{k}" data-transition="fade">
  <div class="band-head">
    <div>
      <p class="eyebrow">{txt(s.select_one('.band-head .eyebrow'))}</p>
      <h2 class="band-title">{txt(s.select_one('.band-title'))}</h2>
    </div>
    <p class="band-note">{txt(s.select_one('.band-note'))}</p>
  </div>
  <div class="band-row">
{chr(10).join(cards)}
  </div>
  {foot()}
  {s.aside}
</section>'''

# ------------------------------------------------------------------ index: keep the lists, add the backdrop
for sid, bg in (('index-1', 'bg-index-1.jpg'), ('index-2', 'bg-index-2.jpg')):
    raw = open(OLD + sid + '.html').read()
    raw = raw.replace('class="index"', 'class="index"', 1)
    out[sid] = raw.strip()

# ------------------------------------------------------------------ cover, letter, order, back
out['cover'] = '''<section id="cover" class="cover sage" data-transition="fade">
  <img class="bg" src="asset:bg2-cover.jpg" alt="">
  <div class="cover-text">
    <img class="logo-s" src="project/ds/naira/assets/logo-naira-white.png" alt="Naira logo">
    <div>
      <p class="eyebrow">NAIRA PETITE · DECEMBER 2026</p>
      <h1 class="cover-title">The<br><span class="cover-new">New</span><br>Edit</h1>
    </div>
    <div>
      <p class="cover-dek">Sixty-six new pieces, in one place.</p>
      <p class="eyebrow cover-url">NAIRAFLORE.COM</p>
    </div>
  </div>
  <div class="cover-art">
    <img class="card cv1" src="/_blob/49a83aca19672978bdf75ba4f5f26cd4" alt="Marquise Rivière Necklace — worn at the collarbone">
    <img class="card cv2" src="/_blob/86a6619c8efbddd64dce326b3a7b526f" alt="Pear Baguette Duet Studs — worn, closer on the ear">
    <img class="disc cv3" src="/_blob/7695253a2ad8ba9f94e523a325f6f0c5" alt="Confetti Carré Bracelet — macro detail: square stones in mixed colours in square gold tone claw settings">
  </div>
  <aside>Naira Petite, The New Edit: sixty-six pieces added since 13 November 2026. Forty-four are available now on nairaflore.com and twenty-two are launching soon. On the cover: the Marquise Rivière Necklace, the Pear Baguette Duet Studs and the Confetti Carré Bracelet, with Naira flowers cut in paper.</aside>
</section>'''

s = soup('letter')
out['letter'] = f'''<section id="letter" class="letter" data-transition="fade">
  <img class="bg" src="asset:bg2-letter.jpg" alt="">
  <div class="letter-num">
    <p class="big-num">66</p>
    <p class="eyebrow">NEW PIECES SINCE<br>13 NOVEMBER 2026</p>
  </div>
  <div class="letter-body">
    <div>
      <p class="eyebrow">A NOTE FROM THE STUDIO</p>
      <p class="letter-note">{txt(s.select_one('.letter-note'))}</p>
    </div>
    {s.select_one('.toc')}
  </div>
  {foot()}
  {s.aside}
</section>'''

s = soup('order')
out['order'] = f'''<section id="order" class="order" data-transition="fade">
  <img class="bg" src="asset:bg2-order.jpg" alt="">
  <div class="order-left">
    <img class="logo-s" src="project/ds/naira/assets/logo-naira-sage.png" alt="Naira logo">
    <h2 class="order-title">To Order</h2>
    <p class="order-dek">Note the N° of every piece you love, then write to us.</p>
  </div>
  {s.select_one('.order-steps')}
  <div class="foot"><p>PRICES AS LISTED ON 13 DECEMBER 2026, IN INDIAN RUPEES</p><p class="pg"></p></div>
  {s.aside}
</section>'''

out['back'] = '''<section id="back" class="back sage" data-transition="fade">
  <img class="bg" src="asset:bg2-back.jpg" alt="">
  <img class="back-logo" src="project/ds/naira/assets/logo-naira-white.png" alt="Naira logo">
  <p class="back-line">made to stay gold.</p>
  <div class="foot foot-c"><p>NAIRAFLORE.COM</p></div>
  <aside>Thank you for looking through the new edit. made to stay gold.</aside>
</section>'''

# Uploaded pictures: swap asset:<file> for the artifact's /_blob url.
import json, os
_fb = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flora-blobs.json')
BLOBS = json.load(open(_fb)) if os.path.exists(_fb) else {}
left = set()
for sid, h in out.items():
    h = re.sub(r'asset:([\w.-]+)', lambda m: BLOBS.get(m.group(1), m.group(0)), h)
    left |= set(re.findall(r'asset:([\w.-]+)', h))
    open(NEW + sid + '.html', 'w').write(h + '\n')
print('wrote', len(out), 'slides', '| not uploaded yet:', sorted(left) or 'none')
