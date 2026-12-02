# Square covers for Meta catalogue ads (2 Dec 2026)

The owner sent a screenshot of an Instagram collection ad with white bars beside two product tiles and asked to find the
listings whose covers are not square and crop them to square on Shopify.

## Why the bars appear

Shopify hands Meta each catalogue picture through an address ending `_1080x1080_pad_ffffff`: the photo is fitted into
1080 x 1080 and the rest is filled with white. A cover that is taller than wide therefore arrives with a white band of
about 105 px down each side. Measured on all 235 distinct pictures in the catalogue (Meta catalogue
`Shopify Product Catalog (nc5eti-gp.myshopify.com)`, 297 items in 198 product groups): exactly 16 had bands.

Which picture Meta takes for an item: the variant's own assigned photo if it has one, otherwise the listing's first
photo. No exceptions in 297 items. Photos further down a gallery are sent unpadded and are not the main picture.

## What needed to become square

Of 198 published listings, 184 already had a square cover. 14 had a tall one, and two more tall photos are assigned to
a variant (`covers.json` lists all 16 with their Shopify ids):

- 13 listings from the 26 to 28 Nov Aditya batch whose cover was the 1856 x 2304 close-up: Cushion Solitaire Studs,
  Lumière Oval Solitaire Pendant, Marquise Solitaire Studs, Marquise Station Bracelet, Mixed Cut Quartet Ring, Open
  Heart Huggie Drops, Pavé Teardrop Dome Earrings, Pear Baguette Duet Studs, Pear Tusk Earrings, Petite Pear Solitaire
  Ring, Petite Pear Solitaire Studs, Petite Rivière Bracelet, Seven Stone Station Necklace.
- Baguette Halo Drops (1288 x 1600).
- Roman Numeral Trio Ring, size 9 only (a 1288 x 1600 photo at position 3 is assigned to that size; sizes 6 to 8 use
  the square cover, so this looks like a stray assignment). All four sizes are out of stock.
- Silk Mesh Cuff, Silver (a 1288 x 1600 photo at position 6 is the Silver variant's picture; 1 in stock).

Not touched: 38 draft listings and one unlisted listing (Verdant Rivière Bracelet) also have tall covers. They are not
in the catalogue, so they do not show in ads; they will need the same before they go live.

## How the squares are cut

`build/square.py` keeps the full width and resizes nothing: the square is rows `y0 .. y0 + W` of the original, with
`y0` chosen by eye per photo so the whole piece sits in the middle of the tile. A PNG is cut losslessly (the 13 squares
are pixel-identical to their source rows). A JPEG is cut on a 16 px row and saved with its own quantisation tables and
chroma subsampling, so its blocks land where they were (58 to 64 dB against the source rows). The originals were taken
untouched: the 13 PNGs by their Higgsfield file names (byte sizes equal to Shopify's stored originals), the 3 JPEGs from
Shopify's stored original (`originals/`), not from the CDN, which hands back a recompressed copy.

Three independent checks ran before any write (`checks.json`): nothing of any piece is lost and every piece sits
between 48 % and 55 % of the tile height; each square reads at 180 px beside twelve existing covers (one change asked
for and made: Marquise Solitaire Studs moved up so the block's back corner does not touch the top edge); the list is
complete against the Meta catalogue. `sheets/sheet_1..3.jpg` show each original with the cut drawn on it, beside the
square.

Putting a square on Shopify without disturbing the listing: `stagedUploadsCreate` (PUT targets), then one `fileUpdate`
with `originalSource` per photo. The file keeps its media id, file name, alt text, gallery position and variant link;
only the content and the `?v=` change.

## What happened on Shopify

While the crops were being prepared another session changed the same listings: at 14:17 UTC (and 14:28 for the last
two) it put a re-drawn 2048 x 2048 cover first on all 14 listings and removed the tall close-up from each gallery
(`sheets/other_session_covers_1..2.jpg`: its covers on the left, the exact crops on the right). The pre-flight read
caught this before the write, so the 12 already-changed listings were left alone.

- Written from here (14:28 UTC): the two variant photos, in place. Roman Numeral Trio Ring size 9 and Silk Mesh Cuff
  Silver now point at 1288 x 1288 pictures; the variant links are intact.
- Also written at 14:28: the squares for Open Heart Huggie Drops and Lumière Oval Solitaire Pendant, which still had
  the tall cover at that moment. The other session replaced those two covers seconds later, so these two squares no
  longer sit on the listings.
- After both: the public product feed shows no catalogue picture that is not square (0 of 297).

The 14 exact crops stay reproducible from `covers.json` and `build/square.py` if the owner prefers the cropped
photographs to the re-drawn covers.

Meta refetches pictures on its own schedule after a Shopify change; nothing was written to Meta.

## Check of the re-drawn covers (read-only)

Two reviewers compared the 14 re-drawn covers with the original close-ups and packshots (`redrawn_cover_check.json`).
Thirteen are the original scaled to about 88 % with roughly 200 px of block and wall added each side and the middle
lightly re-drawn; Open Heart Huggie Drops was generated again as a whole picture. Stone, prong and station counts match
the originals on every piece. All are 20 to 37 % softer in fine detail than the originals (Baguette Halo Drops
excepted), which shows at product-page zoom, not at ad size.

- Fine (9): Marquise Solitaire Studs, Lumière Oval Solitaire Pendant, Petite Pear Solitaire Studs, Pear Baguette Duet
  Studs, Petite Pear Solitaire Ring, Mixed Cut Quartet Ring, Cushion Solitaire Studs, Seven Stone Station Necklace,
  Baguette Halo Drops.
- Caveat (4): Petite Rivière Bracelet (one painted starburst on a stone; runs off the right edge), Marquise Station
  Bracelet (runs off the left edge, no drawing fault), Open Heart Huggie Drops (a sliver of eye, half the lips and the
  orange strap are in frame), Pear Tusk Earrings (hazier stone with painted glow dots).
- Replace (1): Pavé Teardrop Dome Earrings (an invented half eye at the left edge, the pavé smeared, the strap in
  frame, the earring 7 % of the tile wide).

The exact crops of the two worn photos contain no eye, mouth or strap, and the bracelet crop has no starburst.
Nothing was changed on the strength of this check; the choice is the owner's.
