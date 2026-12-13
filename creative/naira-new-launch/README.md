# NAIRA PETITE — The New Edit, 66 new pieces (13 December 2026 prices)

`naira-petite-the-new-edit-66-pieces.pdf` is the launch catalogue for friends: every piece added since
13 November 2026, on 34 pages at 1920 × 1080, small enough (11 MB) to send on WhatsApp. The WhatsApp number and
nairaflore.com on the "To Order" page are live links in the PDF.

The same deck is a Slides artifact: https://claude.ai/artifact/L8ZSMnuYFBWszb2KNySrfV. `deck/project/` holds its
files as published (index, shared stylesheet, one file per slide); photographs and artwork are uploaded to the deck
and referenced as `/_blob/<id>` (map in `build/blobs.json`).

## What is in it

| Pages | Content |
| --- | --- |
| 1–2 | Cover (Marquise Rivière Necklace, Pear Baguette Duet Studs, Confetti Carré Bracelet) and a note from the studio with the contents |
| 3–11 | I · Earrings, N° 01–14 |
| 12–18 | II · Rings, N° 15–25 |
| 19–23 | III · Necklaces & Sets, N° 26–34 |
| 24–30 | IV · Bracelets, N° 35–66, as five colour bands |
| 31–32 | The edit at a glance: every N°, name and price |
| 33–34 | To order, and the back cover ("made to stay gold.") |

- Photos per piece: two (a macro or plinth shot and a worn shot) on the paired pages; the hero pieces (Pear Tusk
  Earrings, Fish Drop Earrings, Triad Two-Finger Ring) get a full-height photograph and their other shots as discs;
  a plinth and a macro for every bracelet colour and bezel set.
- Status comes from Shopify on 13 December 2026: 44 ACTIVE products are marked "Available now", 22 DRAFT products
  are marked "Launching soon", with a note that their prices may change before release.
- Copy: names, ledes, sizes and styling tips are taken from the Shopify product descriptions. No scarcity or
  unverified claims; no exclamation marks.

## Design

One system across all 34 pages, so the catalogue reads as one piece:

- Ground: cream on every page, the cover, chapter openers and back cover included. No colour per chapter.
- One ornament: the Naira flower from the design system, cut in paper. Its stem-and-leaves piece and four petals
  are separate layers with soft shadows, in one colourway everywhere: sage stems, and blush, pale pink and
  paper-white petals. It appears as a bouquet on the cover, the chapter openers and the back cover, and as one
  small posy between the two pieces on paired pages, under the 66 on the letter and under the "To Order" heading.
- Photographs: straight white-matted prints and discs with one soft shadow; the disc overlaps its print.
- Type and colour: Naira Flore Design System (tokens, Velista, the sage wordmark), Cormorant
  Garamond and Jost. Jost has no ₹, so the rupee sign falls back to Poppins.

## Photo corrections (13 December 2026)

- Triad Two-Finger Ring: the worn photo showed three separate rings, not the Triad. It is out of the deck, and it
  was detached from the product's media on Shopify (the file is still in Shopify Files, so it can be re-attached).
  The hero image is now a crop of the macro of the three stones on plaster.
- Marquise Baguette Open Ring: both worn photos made the stone look oversized. The deck shows the piece on its
  plaster block instead, and the Rings opener no longer uses a photograph.

## Build

- `build/plan.py` and `build/crop.py`: choose the photos per slot and crop them from the Shopify images (the
  downloaded originals were kept in a scratch folder and are not committed).
- `build/pieces.json`: every piece with its N°, title, price, status, lede and the photo per slot with its alt text.
- `build/blobs.json`: crop or artwork file name → deck asset id. `build/slots.json`: crop sizes.
- `build/art/`: the paper-cut artwork. `flora.py` is the engine (pieces laid like cut paper: ambient and contact
  shadow, lit edge, grain); `nflower.py` splits the Naira flower glyph (`glyph_mask.png`, cut from the design
  system's `flower-white.png`) into stem and petals and places a flower by where its bloom should sit;
  `compose.py` draws the opener bouquets, the cover, the back and the posy backdrops
  (`python3 compose.py --scale 1.5`).
- `build/restyle.py`: rebuilds every slide in this design from the previous version's slide files and swaps each
  artwork file for its deck asset id (`build/flora-blobs.json`).
- `build/render.js`: renders `deck/project` with local copies of the fonts and images to PNG for checking, and to
  the PDF (`node render.js --pdf out.pdf`, Playwright; `IMGDIR=` points it at lighter copies of the images).
  `build/margins.js` checks every pinned box against the 128 px margins. `build/measure.js` measures names in the
  real fonts.
- The scripts keep the absolute paths of the working folders they were run from.
