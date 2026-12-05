# Dotted bracelet packs (4 Dec 2026)

The owner sent seven photos of supplier packs at Aditya with green dots on the bracelets they are buying (two photos repeat
a scene), and asked: check the stone sizing against the reference, add what is missing, and put everything in draft, 12
pieces each. Price by the red mark on the pack: 27 → ₹1,299, 22 → ₹1,199, 19 → ₹1,099 (owner's answer). A colour that is
already listed gets +12 on the existing listing (owner's answer). First photo always square (owner, same day).

`refs_dotted_packs.jpg` shows the 26 dotted packs with their ids. `build/packs.json` has each pack's photo and box.

## Sizing check

Two measurers worked independently on the 738 × 1600 screenshots (`build/measure_one.json`, `build/measure_two.json`):
one bracelet per pack traced, straightened, stones counted by script and by eye, scaled to 17.5 cm (every legible
Aditya label says 17.5). At about 2 px per mm the counts are the reliable part; millimetre values carry ±15–20 %.

| Packs | Mark | What they are | Evidence |
|---|---|---|---|
| A2 (green) | 27 | **Emerald Carré**, already listed: square, about 4 mm | 38–39 stones (Aditya's earlier Carré photo counts 37) |
| D6 (navy) | 22 | **Midnight Rivière**, already listed: round, about 4 mm | pitch 3.8–4.3 mm, 30–32 counted |
| B1 (clear) | 27 | **Rivière Classique**, already a draft: round, about 3.5 mm, box clasp | the 27 line below |
| A3, B4 pink; B5 navy; B6 red; B2 purple; B3 and A1 multicolour | 27 | The Rivière Classique line in colour: round, about 3.5 mm, box clasp | 43–48 stones, pitch 3.1–3.6 mm: smaller than the Carré, larger than the 3 mm lines |
| D5 (clear) | 22 | The Midnight line in clear: round, about 4 mm | same pixel step as D6 beside it |
| C1 green, C2 red, C4 navy | 22 | A new design: oval stones set crosswise, spaced with short links | 24–26 stones (a touching line would have 38–50) |
| C3 | 6735 / 6795 | ~~A new design: fine rose or champagne tone chain with small stones~~ Small round stones, about 3 mm, rose tone: the Crystal Filament Rose Tone piece (corrected 5 Dec) | |
| D1 black, D2 dark red, D3 lilac, D4 green | 22 | ~~A new design: a twisted, rope-like line~~ Square stones, about 4 mm: the Carré (corrected 5 Dec) | a diagonal repeat; small square stones alias into it at this scale |
| E1–E7 | 19 | A fine round line of about 3 mm (2.5–3.4) in gold, silver and rose tone | 34–39 stones visible; ends partly hidden |

No existing listing's size is contradicted: Carré 4 mm, Midnight 4 mm and Rivière Classique 3.5 mm all hold.

## What was done

Restocks (+12 each, one `inventoryAdjustQuantities` with the read quantities as `changeFromQuantity`, 4 Dec ~08:15 UTC):
Emerald Carré (ADT03, Active) 3 → 15, Midnight Rivière (ADT05, Active) 0 → 12, Rivière Classique (ADT04, Draft) 5 → 17 and
priced ₹1,299 (it was an unpriced draft). Read back: 15, 12, 17; ADT04 at ₹1,299.00 with no compare-at price. 22 new drafts, `shopify/listing.json`:

| SKU | Draft | Pack | ₹ | Pcs | Photos |
|---|---|---|---|---|---|
| ADT50-PK | Pink Rivière Classique Bracelet | A3, B4 | 1,299 | 12 | 4 + card |
| ADT50-NV | Navy Rivière Classique Bracelet | B5 | 1,299 | 12 | 4 + card |
| ADT50-RG | Rouge Rivière Classique Bracelet | B6 | 1,299 | 12 | 4 + card |
| ADT50-AM | Amethyst Rivière Classique Bracelet | B2 | 1,299 | 12 | 4 + card |
| ADT50-MC | Confetti Rivière Bracelet (multicolour) | B3 (318, 11PCS) | 1,299 | 11 | 4 + card |
| ADT50-MC-SV | Confetti Rivière Bracelet — Silver | A1 | 1,299 | 12 | 2 + card |
| ADT05-CL | Crystal Rivière Bracelet (4 mm clear) | D5 | 1,199 | 12 | 2 + card |
| ADT51-GN / RG / NV | Verdant, Rouge, Navy Ovale Bracelet | C1, C2, C4 | 1,199 | 12 each | card only |
| ADT52 | Rosé Scatter Bracelet | C3 | 1,199 | 12 | card only |
| ADT53-NR / BX / LV / GN | Noir, Bordeaux, Lilac, Verdant Torsade Bracelet | D1, D2 (335, 7PCS), D3, D4 | 1,199 | 12, 7, 12, 12 | card only |
| ADT54-CL-RS | Crystal Filament Bracelet — Rose Tone | E1 (336, 6PCS) | 1,099 | 6 | 2 + card |
| ADT54-CL | Crystal Filament Bracelet | E2 | 1,099 | 12 | 4 + card |
| ADT54-CL-SV | Crystal Filament Bracelet — Silver | E3 | 1,099 | 12 | 2 + card |
| ADT54-RG / GN | Rouge, Verdant Filament Bracelet | E4, E5 | 1,099 | 12 each | 4 + card |
| ADT54-NR-SV / LV-SV | Noir, Lilac Filament Bracelet — Silver | E6, E7 | 1,099 | 12 each | 2 + card |

5 Dec: the Torsade and Rosé Scatter rows were wrong. See *Correction: stone shape* below.

Packs marked with a piece count (11PCS, 7PCS, 6PCS) are listed at that count, not 12. The two pink packs (A3 and B4) look
like the same line and are one listing at 12.

### Photos

- **Rivière Classique colours.** Its four clear photos were edited once to navy (Higgsfield, 4 × 2 credits,
  `build/masters/rcnavy_*`, one change only: stone colour), and every other colour was re-coloured from that master at no
  cost (`build/recolour.py`): only the stones move in CIELab, keeping each pixel's shading. For light colours the gold cup
  around each stone is taken from the clear original, since a dark stone sits in a dark ring. Multicolour gives each stone
  its own colour in turn, found from the stone centres.
- **Crystal Rivière (4 mm clear).** Re-colouring navy to clear came out milky, so three Midnight frames were edited to clear
  stones (3 × 2 credits, `build/masters/clear4_*`). The owner said the close-up looks AI, so it is not used
  (`build/superseded/`); the listing has the cover and the worn photo.
- **Filament (19 line).** From the Aquarelle Rivière frames (3 mm): Lavender re-coloured to red, green, black, lilac;
  White as it is for clear. Silver and rose tone pieces have the metal turned in the packshot and close-up only (in a worn
  frame the same change would tint the skin), so they have two photos.
- **Ovale, Torsade, Rosé Scatter: size card only.** These designs cannot be seen clearly enough in the screenshots
  (single stones of the twisted line are not visible; the ovals' setting is uncertain). Making photos from them would mean
  inventing the design. They wait for one clear phone photo of each piece.
- Every first photo is square: the packshot cut to 1288 × 1288, or the 1600 × 1600 size card.
- `board.jpg`: each row starts with the owner's pack crop, then the listing photos and card.

Credits: 14 (7 edits). 1.31 left.

### Open points for the owner

- Crystal Filament Bracelet (E2) may be the same piece as Aquarelle Rivière in White or as Petite Rivière (2 mm, with an
  extender); the screenshots cannot tell. Its photos are Aquarelle White's.
- The Filament sizes rest on partly hidden bracelets (2.5–3.4 mm); 3 mm is stated.
- Navy Rivière Classique (3.5 mm) and Midnight Rivière (4 mm) are both navy; they are told apart by size in the copy.

## On Shopify (5 Dec 2026)

The owner said they will add the rest of the stock (about 400 pieces in all) later and asked for these to go live now.

- **Created:** all 22 listings with `productSet` (`shopify/parts/01`–`04`), files pinned to commit `d001a31`. Read back:
  prices and units as planned, no compare-at price, stock tracked with selling stopped at zero, the variant photo is the
  first photo, the first photo is 1288 × 1288 (or the 1600 × 1600 card), and every card's link matches the one in its description.
  Auto-publish had been left on for all six channels by an earlier, interrupted run. It was switched back off (`99_off`).
  The new products had not been put on any channel.
- **Live (Active, on all six channels):** the 14 with photos (ADT50-PK, NV, RG, AM, MC, MC-SV; ADT05-CL; ADT54-CL-RS,
  CL, CL-SV, RG, GN, NR-SV, LV-SV) and Rivière Classique (ADT04, 17 pieces, its first photo now 1288 × 1288), in one
  call (`shopify/parts/05_live.json`). All 15 appear in the public feed, priced, in stock.
- **Still drafts:** the 8 with only a size card: Verdant, Rouge and Navy Ovale; Rosé Scatter; Noir, Bordeaux, Lilac and
  Verdant Torsade. They are not live because Meta catalogue ads would show the size card as the picture. They need one clear
  phone photo of each piece.
- **Stock:** 252 pieces on the 22 new listings (161 live, 91 in draft) plus 36 restocked (Emerald Carré, Midnight Rivière,
  Rivière Classique) = 288, against the owner's count of about 400.
- `shopify/pushed.json` has every product id, status, units and media count.

### After going live (5 Dec 2026)

- Collections and extra fields match the older Aditya bracelets (Shop All, Bracelets, discount scope; Google and Facebook
  category fields; SEO title and description).
- Meta catalogue (read only): all 15 live listings are in it, eligible for ads, in stock, at the right price, picture
  fetched. Meta still holds the earlier tall close-up for Blush and Amethyst Carré (padded to a square with white). It
  picks up the square version at its next sync.

## Correction: stone shape (5 Dec 2026)

The owner saw the Lilac Torsade photo and said it was completely wrong: the 22 line differs only by stone shape (small
round, square, oval, baguette), and every dotted pack has to be checked for shape and colour. Asked again, they said each
pack holds one design, to check whatever carries a green dot, and that they bought 200–300 pieces across 20–22 designs.
They confirmed the clear pack D5 is round.

At the screenshot's scale (about 2 px per mm) small round and small square stones both read as a zigzag, which is what
looked like a twisted line. Shape was judged against a known piece in the same photo and at higher zoom, never from one
pack alone. `packs_to_confirm.jpg` is the labelled sheet sent to the owner.

| Pack | Mark | Shape | Listing |
|---|---|---|---|
| A1 multicolour, silver tone | 27 | small round | Confetti Rivière — Silver (live, unchanged) |
| A2 green | 27 | square | Emerald Carré (+12 on 4 Dec) |
| A3 pink | 27 | round | Pink Rivière Classique (live, unchanged) |
| B1–B6 | 27 | round | Rivière Classique and its colours (live, unchanged) |
| C1 green, C2 red, C4 navy | 22 | oval, set across the band | Verdant, Rouge, Navy Ovale |
| C3 rose tone | 22 | small round, about 3 mm | Crystal Filament Bracelet — Rose Tone, +12 (6 → 18) |
| D1 black, D2 dark red, D3 lilac | 22 | square, about 4 mm | Noir, Bordeaux, Lilac Carré (were Torsade) |
| D4 green | 22 | square | Emerald Carré, +12 (15 → 27) |
| D5 clear | 22 | round | Crystal Rivière (live, unchanged) |
| D6 navy | 22 | round | Midnight Rivière (+12 on 4 Dec) |
| E1–E7 | 19 | small round | the Filament listings (live, unchanged) |

### Changes on Shopify

- **Torsade → Carré.** The three Torsade drafts for D1–D3 were rewritten in place with `productSet`
  (`shopify/parts/06_fix22.json`, built by `build/fix22_ship.py`, files pinned to commit `ee346ab`): title, handle, SKU
  (ADT53-NR / BX / LV → ADT03-NR / BX / LV), description, details, tags, photos and size card. Stock and price kept:
  12, 7 and 12 pieces at ₹1,199.
- **Ovale.** The three Ovale drafts got four photos each in front of the size card, the first one square.
- **Restock** under the +12 rule, one `inventoryAdjustQuantities` (group 72592740843682): Emerald Carré 15 → 27
  (pack D4), Crystal Filament Bracelet — Rose Tone 6 → 18 (pack C3). Read back: 27 and 18.
- **Live** at 09:51 UTC: all six Active on the six channels. Read back: 6 channels each, a 1288 × 1288 first photo that
  is also the variant photo, 4 photos and the size card, ₹1,199, no compare-at price.
- **Owner set three back to draft.** At 09:53–09:54 UTC the owner moved Bordeaux Carré, Rouge Ovale and Verdant Ovale
  back to draft and off every channel from Shopify Mobile (product event log), and deleted Navy Ovale's close-up (the
  hanging strand that forms a Y), keeping it live with the cover, the two worn photos and the card. Everything was left
  as the owner set it. Noir Carré, Lilac Carré and Navy Ovale stay live.
- **Waiting for the owner's yes to delete:** Verdant Torsade (ADT53-GN, pack D4) and Rosé Scatter (ADT52, pack C3), both
  drafts with 12 pieces, on no channel. Their packs are now counted on Emerald Carré and Crystal Filament Rose Tone.
- **Public feed** (`products.json`, 222 products): no first photo that is not square.
- **Stock:** still 288 pieces from the dotted packs. 228 sit on the 22 new listings once the two redundant drafts' 24
  are left out, and 60 were added to existing listings (Emerald Carré twice, Midnight Rivière, Rivière Classique,
  Crystal Filament Rose Tone). Of the 22 new listings, 197 pieces are live and 31 are in the owner's three drafts.

### Photos

- **Carré** (Noir, Bordeaux, Lilac): the four Emerald Carré photos, re-coloured in CIELab at no cost
  (`build/carre_new.py`, using `recolour_carre.py`; lightness, chroma, hue and strength per colour). After the first
  pass Bordeaux was darkened and Lilac moved off blue.
- **Ovale:** Higgsfield edits of the navy piece (oval stones set across the band; the cover and the close-up were redone
  once each because the first stones ran along the band), then red and green re-coloured from the navy masters
  (`build/recolour.py`, navy mask). In the close-ups the out-of-focus stones are re-mixed in linear light between the
  local gold and the new stone colour (`build/ovale_defocus.py`), since a plain re-colour left dark rims.
- `board_fix22.jpg`: each row starts with the owner's pack crop, then the listing photos and card.
- **Credits:** 28 (14 edits). 4 used in the Ovale photos, 2 Ovale first tries that were redone, and 8 for Torsade and
  Rosé Scatter masters that are not used (`build/masters2/torsade_*`, `rose_*`). 1,189 left.

### Open points for the owner

- What is wrong with Bordeaux Carré, Rouge Ovale and Verdant Ovale (colour, photos, or holding them back)? Rouge and
  Verdant Ovale still carry the Y-shaped close-up that was taken off Navy Ovale.
- Delete Verdant Torsade and Rosé Scatter?
- Price: the new Carré colours are ₹1,199 (the 22 mark), while Emerald, Blush, Sapphire, Champagne and Amethyst Carré
  sell at ₹999 with compare-at prices of ₹1,149–1,429. The same design is at two prices.
