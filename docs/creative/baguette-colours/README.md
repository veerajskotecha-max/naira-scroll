# Slim baguette bracelets in seven colours (3 Dec 2026)

The owner sent the supplier's photos of one bracelet in several stone colours and asked for them listed, with the shade
and the baguette size checked properly: `refs/supplier_*.jpg` (amethyst, navy, pink, red, clear on gold tone, clear on
silver tone; black is the seventh, named by the owner and read from the pack visible behind the red one,
`refs/supplier_black_glimpse.jpg`). Answers from the owner: 26 units of each colour, ₹1,299, a separate listing per colour.

## Size (this is not the 6 mm Clarté)

- **The supplier's own label** on the packs reads `KJ-…-17.5-2.5*5-…`: 17.5 cm long, stones 2.5 × 5 mm.
- **Measured on the photos:** the stones repeat every 17.6 px where the band is 30 px across, so the pitch is about 3.0 mm
  for a 5 mm stone (2.5 mm of stone and about 0.5 mm of frame). End loop to clasp is about 47 stones: 47 × 3.0 mm = 14 cm of
  stones, plus the fold-over clasp and the end loop, gives 17 to 17.5 cm. Label and count agree.
- **Finger:** the band is about a quarter of the width of the thumb holding the pack (thumb about 20 mm), so 5 to 6 mm.
- The live Clarté Baguette Bracelet (gold tone) is the Classic size, about 6 × 3 mm; these are slimmer, with more stones.

## Photos

The house set for a bracelet colour: packshot on the plaster cube (square, the cover), worn, worn close, close-up, then the
size card. Higgsfield had 37 credits, so nothing was shot from scratch:

1. **Master set, gold tone with purple stones** (`build/out/master_*.png`, `build/jobs.json`). Four one-change edits (GPT
   Image 2.6, 2K, 4:5, 2 credits each) of the approved slim clear silver tone frames (`../aditya-bracelets`, 28 Oct), which
   were already sized as a 5 mm line: "the bracelet changes colour only". Each edit sits within 1.4 px of its base.
2. **Packshot corrected for stone size** (1 more edit, 2 credits): the first packshot drew about 60 narrow stones round the
   loop; the real bracelet has about 47. The second take has wider baguettes, each in its own frame, about 50 round the loop
   (`build/superseded/` keeps the first).
3. **Every colour from the masters, no credits** (`build/recolour.py`, the Carré method): only the stones are re-coloured
   in CIELab, keeping each pixel's shading, so facets and glints stay put. The silver tone packshot also turns the gold
   settings and clasp neutral inside a mask grown from the stones; its worn and close-up frames are the original slim
   silver tone frames themselves.
4. **Shades** (`build/supplier_colours.json`, `build/targets.json`): each stone colour is measured on the supplier photo
   against the white display card (white balance and exposure), and lifted to the listing's light by the same amount the
   gold tone metal lifts. Amethyst is a blue violet (hue 303 to 313), not a pink purple; navy an ink navy; pink a warm
   dusty rose, mid-light rather than pale; red a deep crimson.
5. `build/export.py` writes `exports/<handle>-01..04.jpg`, the size cards (`shopify/<handle>-size-guide.jpg`: 17.5 cm,
   "Baguettes about 5 × 2.5 mm, set crosswise") and `board.jpg` (each row: the supplier's photo, then the four listing photos).

Credits: 10 (5 edits). 27.31 left.

## Listings

`build/listing.py` (copy and data) and `build/ship.py` (one request, seven drafts): Amethyst, Navy, Pink, Rouge (red), Noir
(black), Crystal (clear, gold tone) and Crystal — Silver. SKU `ADT12-…`, ₹1,299, 26 units each, tags and feed fields as the
Carré colour bracelets, plain care line, no plating or tarnish claims, no compare-at price. Shopify pulls the photos from this
repository's raw file addresses.

Known limits: black had no photo of its own; the worn frames show about 18 stones across the wrist, right for a 3 mm pitch;
the existing drafts Clarté Baguette Bracelet (gold tone, described as 6 × 3 mm) and Clarté Baguette Bracelet — Silver
(Classic 6mm and Slim 5mm) overlap the two Crystal listings and were left as they are.

## On Shopify (3 Dec 2026, 22:39 UTC)

One request created all seven as drafts; read back and checked afterwards (`shopify/pushed.json`). Each: status DRAFT,
₹1,299.00, no compare-at price, 26 units at the store's one location, stock tracked, no overselling, five pictures in order
(1288 × 1288 cover, three 1288 × 1600, 1600 × 1600 size card), the cover as the variant's picture, description identical to
`shopify/ship.json`. Attached to all six sales channels, so one switch to Active shows them everywhere; nothing is visible
while they are drafts, and nothing was sent to Meta.

| Listing | Handle | SKU | Shopify product |
|---|---|---|---|
| Amethyst Baguette Bracelet | `amethyst-baguette-bracelet` | ADT12-AM | 10439847411874 |
| Navy Baguette Bracelet | `navy-baguette-bracelet` | ADT12-NV | 10439847510178 |
| Pink Baguette Bracelet | `pink-baguette-bracelet` | ADT12-PK | 10439847608482 |
| Rouge Baguette Bracelet | `rouge-baguette-bracelet` | ADT12-RG | 10439847674018 |
| Noir Baguette Bracelet | `noir-baguette-bracelet` | ADT12-NR | 10439847772322 |
| Crystal Baguette Bracelet | `crystal-baguette-bracelet` | ADT12-CL | 10439847805090 |
| Crystal Baguette Bracelet — Silver | `crystal-baguette-bracelet-silver` | ADT12-CL-SV | 10439847870626 |

The plain SKU `ADT12` already belongs to the draft Clover Station Bracelet; the seven new SKUs carry a colour suffix and
collide with nothing.
