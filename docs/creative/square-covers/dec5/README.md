# Square first photos, 5 Dec 2026

After the dotted bracelet listings went live, the public feed showed 2 of 220 live listings with a tall first photo:
Blush Carré Bracelet and Amethyst Carré Bracelet. Their close-up (`-04`, 1288 x 1600) had been moved to the front by hand
on 4 Dec at 14:56 UTC, after the 4 Dec check. That is the same choice the owner made for the baguettes.

As before, the chosen first photo stays first and is cut to a square in place (`fileUpdate`, same media id, alt text and
position) with `build/square.py`: full width, rows 208 .. 1496, cut on a 16 px row and saved with the original's JPEG tables.
The whole bracelet is inside the square, with about 47 px above the top stone and 26 px below the lowest gold (`squares/sheet_1.jpg`).

| Listing | Media | Original | Square | y0 |
|---|---|---|---|---|
| Blush Carré Bracelet | 46571702780066 | 1288 x 1600 | 1288 x 1288 | 208 |
| Amethyst Carré Bracelet | 46571703337122 | 1288 x 1600 | 1288 x 1288 | 208 |

Sources pinned to commit `44bc95f`. Both READY, and both read back at 1288 x 1288 in first position. The public feed afterwards
had 0 of 220 live listings with a first photo that is not square. `originals/` holds the photos as they were on Shopify.
