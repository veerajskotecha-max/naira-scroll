# Square first photos, 4 Dec 2026

The owner asked that the first photo of a listing always be square (Meta pads a tall first photo with white bars in
catalogue ads). The public feed then had 11 of 205 live listings with a tall first photo: the seven baguette bracelets,
whose close-up the owner had moved to the front, and Open Heart Layered Bracelet, Marquise Layering Set, Toggle Link
Chain and Pearl Ribbon Ring.

Each listing keeps its chosen first photo; that photo is cut to a square in place (`fileUpdate`, same media id, alt text,
position and variant link). `build/square.py` keeps the full width and resizes nothing: rows `y0 .. y0 + width` of the
untouched original, cut on a 16 px row and saved with the original's JPEG tables (`covers.json` has each `y0`).
`originals/` holds the originals (byte sizes equal to Shopify's stored files), `squares/` the cuts and `sheet_*.jpg`.

| Listing | Original | Square | y0 |
|---|---|---|---|
| Seven baguette bracelets (close-up) | 1288 x 1600 | 1288 x 1288 | 0 |
| Open Heart Layered Bracelet | 1288 x 1600 | 1288 x 1288 | 160 |
| Marquise Layering Set | 1649 x 2048 | 1649 x 1649 | 112 |
| Toggle Link Chain | 1649 x 2048 | 1649 x 1649 | 192 |
| Pearl Ribbon Ring | 896 x 1200 | 896 x 896 | 160 |

Written 07:40 UTC, sources pinned to commit `5f26a8d`; all 11 READY. The public feed afterwards: 0 of 205 live listings
with a first photo that is not square.

Rivière Classique Bracelet (ADT04) was cut the same way later on 4 Dec (y0 160, media `46553571754146`, in `covers.json`)
while it was still a draft. It went live on 5 Dec, and its first photo reads back as 1288 x 1288.
