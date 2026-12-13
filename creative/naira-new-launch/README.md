# NAIRA PETITE — The New Edit, 66 new pieces (13 December 2026 prices)

`naira-petite-the-new-edit-66-pieces.pdf` is the launch catalogue for friends: every piece added since
13 November 2026, on 34 pages at 1920 × 1080, small enough (9.2 MB) to send on WhatsApp. The WhatsApp number and
nairaflore.com on the "To Order" page are live links in the PDF.

The same deck is a Slides artifact: https://claude.ai/artifact/L8ZSMnuYFBWszb2KNySrfV. `deck/project/` holds its
files as published (index, shared stylesheet, one file per slide); the photographs are uploaded to the deck and
referenced as `/_blob/<id>` (map in `build/blobs.json`).

## What is in it

| Pages | Content |
| --- | --- |
| 1–2 | Cover (nine bracelets up close) and a note from the studio with the contents |
| 3–11 | I · Earrings, N° 01–14 |
| 12–18 | II · Rings, N° 15–25 |
| 19–23 | III · Necklaces & Sets, N° 26–34 |
| 24–30 | IV · Bracelets, N° 35–66, as five colour bands |
| 31–32 | The edit at a glance: every N°, name and price |
| 33–34 | To order, and the back cover ("made to stay gold.") |

- Photos per piece: two (a macro or plinth shot and a worn shot) on the paired pages; three or four for the hero
  pieces (Pear Tusk Earrings, Fish Drop Earrings, Triad Two-Finger Ring); a plinth and a macro for every bracelet
  colour and bezel set.
- Status comes from Shopify on 13 December 2026: 44 ACTIVE products are marked "Available now", 22 DRAFT products
  are marked "Launching soon", with a note that their prices may change before release.
- Copy: names, ledes, sizes and styling tips are taken from the Shopify product descriptions. No scarcity or
  unverified claims; no exclamation marks.
- Brand: Naira Flore Design System (colour tokens, Velista, the sage wordmark), Cormorant Garamond and Jost.
  Jost has no ₹, so the rupee sign falls back to Poppins.

## Build

- `build/plan.py` and `build/crop.py`: choose the photos per slot and crop them from the Shopify images (the
  downloaded originals were kept in a scratch folder and are not committed).
- `build/pieces.json`: every piece with its N°, title, price, status, lede and the photo per slot with its alt text.
- `build/blobs.json`: crop file name → deck asset id. `build/slots.json`: crop sizes.
- `build/render.js`: renders `deck/project` with local copies of the fonts and crops to PNG for checking, and to the
  PDF (`node render.js --pdf out.pdf`, Playwright). `build/measure.js` measures names in the real fonts.
