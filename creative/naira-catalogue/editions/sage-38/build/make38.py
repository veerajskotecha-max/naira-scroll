"""Make the 38-piece Sage Edition: drop Crystal Bezel Studs (card on p.07, row on p.11, close the index gap)
and set every count it changed in the same embedded font, size, colour and alignment as the original line."""
import sys
import pymupdf

src, dst = sys.argv[1], sys.argv[2]
doc = pymupdf.open(src)
FONTS = {'JL': 94, 'JR': 88, 'CI': 110}                      # Jost Light, Jost Regular, Cormorant Light Italic (full embeds)
BUF = {k: doc.extract_font(x)[3] for k, x in FONTS.items()}
F = {k: pymupdf.Font(fontbuffer=b) for k, b in BUF.items()}
rgb = lambda h: tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

# (page, old text, new text, font, size, colour, origin, alignment of the original line)
EDITS = [
    (0, '39 pieces in stock,', '38 pieces in stock,', 'JL', 8.6, 'eef1ea', (260.8, 693.8), 'left'),
    (1, 'sixteen that would rather stay dry say', 'fifteen that would rather stay dry say', 'JL', 8.2, '3d3530', (218.3, 405.0), 'left'),
    (1, '13', '12', 'CI', 25.99, '1c1c1c', (39.7, 696.8), 'left'),
    (1, '39 pieces in stock as this catalogue goes out, from ', '38 pieces in stock as this catalogue goes out, from ', 'JL', 8.2, '3d3530', (39.7, 732.0), 'left'),
    (6, '13 pieces  ·  ', '12 pieces  ·  ', 'JR', 7.6, '3d3530', (461.0, 134.2), 'right'),
    (10, '39 pieces  ·  prices on 11 December 2026', '38 pieces  ·  prices on 11 December 2026', 'JR', 7.6, '3d3530', (417.4, 134.2), 'right'),
    (10, '13  ·  page 07', '12  ·  page 07', 'JR', 6.6, '6b615a', (242.9, 156.0), 'right'),
    (11, 'Prices in Indian rupees as listed on nairaflore.com on 11 December 2026, for the 39 pieces in this edition.',
         'Prices in Indian rupees as listed on nairaflore.com on 11 December 2026, for the 38 pieces in this edition.', 'JL', 6.9, '6b615a', (145.8, 750.0), 'centre'),
]

# an untouched copy of the catalogue to redraw the RINGS block from (identical font streams merge on save)
SRC = pymupdf.open(src)

# 1. remove the old count lines (text only: the cover photo and page art stay)
spans = {}
for pno, old, new, f, size, col, org, al in EDITS:
    page = doc[pno]
    hits = [s for b in page.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans']
            if s['text'] == old and abs(s['origin'][1] - org[1]) < 0.6 and abs(s['origin'][0] - org[0]) < 0.6]
    assert len(hits) == 1, (pno, old, len(hits))
    x0, y0, x1, y1 = hits[0]['bbox']; spans[(pno, old)] = hits[0]
    h = y1 - y0
    page.add_redact_annot(pymupdf.Rect(x0 + 0.2, y0 + h * 0.3, x1 - 0.2, y1 - h * 0.3), fill=False)

# 2. page 07: the Crystal Bezel Studs card (photo, name, materials, "Price on request")
p7 = doc[6]
p7.add_redact_annot(pymupdf.Rect(38, 646, 162, 806.5), fill=False)
p7.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_REMOVE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)

# 3. index: the Crystal Bezel row and the RINGS block (text and rules), then the RINGS block redrawn 12 pt higher
p11 = doc[10]
LEFT = pymupdf.Rect(35, 307.6, 291, 452.6)
p11.add_redact_annot(LEFT, fill=False)
p11.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED)
for pno in (0, 1, 11):
    doc[pno].apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE, graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
CLIP = pymupdf.Rect(35, 319.4, 291, 440.0)
p11.show_pdf_page(CLIP + (0, -12, 0, -12), SRC, 10, clip=CLIP)

# 4. set the new lines
for pno, old, new, f, size, col, org, al in EDITS:
    page = doc[pno]
    name = f + 'n'
    page.insert_font(fontname=name, fontbuffer=BUF[f])
    w_old, w_new = F[f].text_length(old, size), F[f].text_length(new, size)
    x = org[0] + {'left': 0, 'right': w_old - w_new, 'centre': (w_old - w_new) / 2}[al]
    page.insert_text((x, org[1]), new, fontsize=size, fontname=name, color=rgb(col))
    print(f'p{pno+1:02d} {al:6} {old[:28]!r:32} -> {new[:28]!r:32} dx={x - org[0]:+.2f}')

meta = doc.metadata
meta['subject'] = meta['subject'].replace('the 39 pieces', 'the 38 pieces')
doc.set_metadata(meta)
doc.save(dst, garbage=4, deflate=True, deflate_images=False, use_objstms=True)
print('saved', dst)
