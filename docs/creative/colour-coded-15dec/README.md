# Colour-coded single-product ads, 15 Dec

Three 4:5 feed ads in the classic single-product style the owner sent as reference: one piece on a seamless paper
backdrop dyed to match it, the NAIRA wordmark set full width across the top, a drop label and the product name under
it, and small `Key : Value` spec lines in the corner. The product is the only thing in the frame.

![contact sheet](ads/00-contact.jpg)

## Why these three

From the pieces with 20+ units in stock, these are the three whose own Meta ads have sold best and that have 30+ units
to sell into. Ad performance figures are kept out of the repo (shared in chat). Stock and prices read live from
Shopify on 15 Dec.

| Ad | Piece | Price (compare-at) | Units | Backdrop | File |
|---|---|---|---|---|---|
| A1 | Prism Rivière Bracelet (B00681C) | ₹2,399 (₹3,999) | 31 | mist blue, matched to the aqua stones | `ads/A1-prism-riviere-mist-1080x1350.jpg` |
| A2 | Woven Gold Hoops (E20267O) | ₹1,049 (₹1,749) | 73 | burnt orange, warm against the gold-tone braid | `ads/A2-woven-gold-hoops-orange-1080x1350.jpg` |
| A3 | Verdant Circlet Studs (FE02847B) | ₹899 (₹1,289) | 31 | bottle green, matched to the green stone | `ads/A3-verdant-circlet-studs-green-1080x1350.jpg` |

## Links

Product pages (recommended: one piece in the picture, one piece on the page):

- A1: https://www.nairaflore.com/products/prism-riviere-bracelet?utm_source=meta&utm_medium=paid&utm_campaign=colour_coded_15dec&utm_content=a1_prism_mist
- A2: https://www.nairaflore.com/products/woven-gold-hoops?utm_source=meta&utm_medium=paid&utm_campaign=colour_coded_15dec&utm_content=a2_woven_orange
- A3: https://www.nairaflore.com/products/verdant-circlet-studs?utm_source=meta&utm_medium=paid&utm_campaign=colour_coded_15dec&utm_content=a3_verdant_green

Shop All, if a broader landing is wanted for any of them (swap the `utm_content`):

- https://nairaflore.com/jewellery?utm_source=meta&utm_medium=paid&utm_campaign=colour_coded_15dec&utm_content=a2_woven_orange

## Copy

Offer lines are the ones running in the 11 Dec ads.

**A1, Prism Rivière Bracelet**
- Headline: Prism Rivière Bracelet · ₹2,399
- Primary text: Aqua, pink and yellow cushion CZ, each in its own pavé halo, on PVD rhodium over surgical steel. Waterproof. 18 cm, fits 15–19 cm wrists.
  Buy 2, get an extra 10% off. Buy 3, get an extra 20% off. Applied in your bag, no code needed.
  Free insured shipping across India. Cash on delivery on most pincodes.

**A2, Woven Gold Hoops**
- Headline: Woven Gold Hoops · ₹1,049
- Primary text: Braided rope hoops, 25 mm across, no stones. 18K gold-tone PVD on surgical steel, waterproof.
  Buy 2, get an extra 10% off. Buy 3, get an extra 20% off. Applied in your bag, no code needed.
  Free insured shipping across India. Cash on delivery on most pincodes.

**A3, Verdant Circlet Studs**
- Headline: Verdant Circlet Studs · ₹899
- Primary text: A 10 mm green CZ above an open circlet of clear CZ, shell pearls and two gold-tone stars. 16.8 mm tall. 18K gold-tone PVD on surgical steel, waterproof.
  Buy 2, get an extra 10% off. Buy 3, get an extra 20% off. Applied in your bag, no code needed.
  Free insured shipping across India. Cash on delivery on most pincodes.

All three: description "Free insured shipping · COD on most pincodes", button "Shop now". No price on the image
itself. "Winter Edit" on the image is a drop label in the reference style; change it in `build/ads.json` (`drop`).

## Photos

Higgsfield, GPT Image 2.6, high quality, 2k, 4:5, each with the listing packshot as the only reference and a fidelity
lock (same stones, counts, clasp or post, metal tone; only the backdrop and light change). Nothing is composited: the
type is laid over one untouched photo.

| Ad | Job | Notes |
|---|---|---|
| A1 | e1736f65-0971-4d84-908a-ec3c576aa634 | retouch of 47865970-021d-4255-9929-2679320d0098 to take out star-shaped sparkles; bracelet unchanged |
| A2 | 0cbed188-915b-4ecf-a377-f861189299c1 | retouch of a0e6b4fe-4594-4eef-9c1e-549e98f26983 to take out one star sparkle on the left hoop |
| A3 | eb2b79de-d1e4-4c6c-a175-ccdae5cd8fd9 | used as generated |

Alternates in `src/` (not retouched, may carry small sparkles): `A1b` bracelet laid in an open line (job
6416bd5f-755a-4433-9611-024bada3f68e), `A2b` one hoop standing, one lying (61150d2d-9a04-455d-883f-c2644a9a59e4),
`A3b` studs lying at an angle (1a351939-60b4-4d5b-a602-ea2e9cf54e5c).

Credits: 6 generations and 2 retouches at 2 credits each, 16 in all.

Checked at full size: stone shapes, colours and halos, the fold-over clasp, the braid and hinged disc posts, the stud
pearls and stars against the listing photos; no star sparkles, no text or logos in the photos, no edge artefacts. Type
contrast: white wordmark and labels on the darker top of each backdrop, dark ink spec lines on the lighter floor.

## Rebuild

From this folder: `python3 -I -B build/make_ads.py` (all three plus `ads/00-contact.jpg`), or pass ids, e.g.
`python3 -I -B build/make_ads.py A2`. Layout and text live in `build/ads.json`; `build/shoot.cjs` screenshots the HTML
with the pre-installed Playwright (Node). Fonts: Inter Medium and SemiBold from `/usr/share/fonts/opentype/inter`;
wordmark: `../finished-ads/brand/logo_white.png`.

Nothing has been created or changed on Meta.
