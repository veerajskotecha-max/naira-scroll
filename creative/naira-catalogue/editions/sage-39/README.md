# NAIRA PETITE — The Sage Edition, 39 pieces (11 December 2026)

The 12-page Sage catalogue with every price-list photograph corrected. Each card on pages 07 to 10 now shows the
piece's own plinth photograph from nairaflore.com (a cream plaster block, the same studio set as the rest of the
price list).

| File | What it is |
|---|---|
| `naira-petite-sage-edition-39-pieces.pdf` | The catalogue, A4, 12 pages. Only the photographs in 15 price-list cards changed; text, layout, fonts and every other page are untouched. |
| `tiles-before-after.jpg` | The 15 cards that changed, before and after |
| `build/` | The scripts that found, cropped and swapped the photographs |

## What changed

The earlier build used each product's first Shopify photograph. For 14 pieces that was a blurry crop of a group shot
on grey felt or a supplier photograph on leather, so those cards now use the store's photograph of the piece on the
cream plaster block:

- Earrings (p. 07): Torsade Huggies, Cushion Solitaire Studs, Bold Dome Huggies, Heart Solitaire Huggies,
  Solitaire Charm Huggies, Prism Cluster Studs, Aqua Heart Drops
- Rings (p. 08): Twin Cluster Open Ring, Lilac Papillon Ring, Marquise Molten Bar Ring, Pavé Wrap Ring
- Bracelets (p. 10): Molten Panel Bangle, Pearl Link Bracelet

Two cards list two colours, so each now shows both, one above the other, in the order of the caption:

- Bougainvillea Vine Bracelet: fuchsia, then violet
- Baguette Tennis Bracelet: ruby, then crystal (the crystal frame is the catalogue's earlier plinth photograph; the
  store no longer has a full-size plinth photograph of that colour)

That makes 39 photographs for the 39 pieces in the index.

## Still open

- **Crystal Bezel Studs** (p. 07, "price on request") is not a product on nairaflore.com, even as a draft, and has no
  photograph in the store's Files, so its card is unchanged.
- On 11 December Shopify showed **0 in stock** for the Bougainvillea Vine Bracelet in fuchsia and for the Petite
  Pavé Band, both listed in this edition.

## Rebuild

`tiles.py` lists every price-list image with its position, `crops.py` crops each new photograph to the card's exact
shape (118.4 × 104.2 pt, 740 px wide, about 450 dpi), and `patch_pdf.py` swaps them into the PDF in place with
PyMuPDF. The photographs are downloaded from the Shopify CDN by the file names in `picks.json` and `picks_all.json`.
The scripts read a working folder in the session scratchpad, so they are kept here for reference.
