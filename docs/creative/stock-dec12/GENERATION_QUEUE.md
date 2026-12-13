# Photo generation queue, 12 Dec 2026

Owner (12 Dec): "Start image generation and end to end verify for no errors, sizing issues or AI looking - it has to be
exactly how our current listings are done." "The drafts are because it has issues in images ... looks AI, the broken pixels."
Then: "There's no mauve and bordeaux, the lighting effect cancels it out, it's plain colours like the baguette ones."

So every coloured stone is now one of the house's plain colours, matched to a live listing photo:

| colour | colour reference (live listing photo) | Higgsfield media id | target (CIELab, stone median) |
|---|---|---|---|
| amethyst | baguette-colours/exports/amethyst-baguette-bracelet-04.jpg | d5dc0fc3-8cd4-4dcb-bd50-4ba8bdcecec6 | L 40, C 31, hue 316 |
| rouge (crimson) | baguette-colours/exports/rouge-baguette-bracelet-04.jpg | 11b7a4ea-5fe8-4227-b766-98587c8ee0e1 | L 33, C 52, hue 18 |
| green | aditya-bracelets/exports/emerald-carre-bracelet-04.jpg | ca3735e8-299f-467b-a18b-42a6646a2a51 | L 42-45, C 37-38, hue 138-141 |

Pixel recolouring stays dropped (it made the blotches the owner saw). Every photo is a Higgsfield edit of an accepted live
photo (same model, orange slip dress, crop below the nose, cream plaster block) that changes only the stones and, where
needed, the metal. Model: gpt_image_2_6, quality high, 2k, 4:5, medias role image_references, 2 credits per job.
Checked per photo at 100%: every stone recoloured (ends of the strand included), no blotches or halos, no left-over source
colour (hue count), metal even, same stone count and size as the source, skin and dress untouched, no added sparkle,
framing drift 0.9-2.5 L against the source.

Sources (accepted, live): Midnight Rivière H dbcc3f99-7d0a-43f6-8a3f-5ccbc6c73b4c, W1 15778695-a850-43b7-8069-5d3c7b400fea,
W2 f10b5ef9-0db2-4305-b290-4837d57528b1 (4 mm round); Aquarelle Lavender H 3a4c0560-282c-4f26-8927-f5af90223123,
W1 d594a851-0f89-436d-a711-f5cc3097a10f, W2 995ed71e-cb7d-4d80-a4d5-abd46b78b901, M f378d1d9-b2dc-4d67-ab94-626884ae3afb
(3 mm, the Filament line's source).

## Close-ups: one composition per line

Found 12 Dec: the Aquarelle White close-up (aquarelle-riviere-bracelet-11) and the Lavender one (-07) are the same
composition. A 4 mm round close-up made from either would repeat the Filament close-ups. And the live Midnight close-up is
the crossover / Y composition the owner rejected on the Ovales. So the 4 mm round line has its own close-up:

- Master: the Emerald Carré close-up (emerald-carre-bracelet-04, a straight diagonal run in four-claw baskets) edited to
  round navy stones, with the Midnight packshot as the stone reference. Job 8aab996b-c303-42dd-91d6-b9c59892eb1a.
- Each colour is an edit of that master with only the stones (and, for black, the metal) changed, the listing's own new
  packshot as reference.
- The Filament close-ups stay on the Lavender base (the same 3 mm line as Aquarelle).

## Jobs

| listing | photos | jobs (H, W1, W2, close-up) | status |
|---|---|---|---|
| Amethyst Rivière Bracelet (4 mm, gold tone) | 4 + card | c8980629 6f50b0d5 206d991c, close-up 525560ed | done, checked |
| Rouge Rivière Bracelet (4 mm, gold tone) | 4 + card | 9150cfb3 666c1ac7 61f7be3f, close-up a3357e42 | done, checked |
| Vert Rivière Bracelet (4 mm, gold tone) | 4 + card | 9f15f2fc 32c3515f a235d011, close-up b6d03363 | done, checked |
| Noir Rivière Bracelet - Silver (4 mm) | 4 + card | 23462b6a b5d00764 69020974, close-up 6175ec42 | done; close-up replaced (the old one, 039121aa, repeated the Filament close-up) |
| Midnight Rivière (live) | new close-up | 8aab996b | ready; replacing the live Y close-up needs the owner's yes |
| Crystal Rivière (live, 2 photos + card) | added close-up | f67bb4b2 (ref clear4_H upload 698a69ac) | ready; adding it to the live listing needs the owner's yes |
| Rouge Filament (draft) | 4 | 99f9150a 5d63a62b 993709d8 adfdb5ca | redone in rouge, checked |
| Verdant Filament (draft) | 4 | ee30f2c4 1f376724 f95ae08f e5b621fa | redone in Emerald Carré green, checked |
| Noir Filament - Silver, Crystal Filament - Rose Tone (drafts) | 4 each | f75e8e22 eb05cf15 8305560c 457f63d5; 132846aa 949c9bb0 9109a28b bd02457a | unchanged, checked earlier |
| Amethyst Filament Bracelet - Silver (draft, listed as Lilac Filament - Silver) | 4 + card | 3938aafe 1e0231a7 451f6a44 5b2f5dfa (13 Dec) | done, checked; stone colour L / C / hue: packshot 38.5 / 33.5 / 314, worn 38.9 / 26.0 / 318, worn close 47.4 / 28.6 / 315, close-up 42.9 / 41.8 / 314 (a little more vivid than the house amethyst, like the Verdant close-up). The rename from Lilac needs the owner's yes |

Measured stone colour (L / C / hue):

| photo | amethyst | rouge | green |
|---|---|---|---|
| packshot | 37 / 29 / 324 | 28 / 48 / 24 | 40 / 48.5 / 140 |
| close-up | 31 / 37 / 323 | 29 / 54 / 26 | 41 / 54 / 140 |
| Filament packshot | - | 32 / 54 / 24 | 42 / 43 / 145 |

Not used: c8f0958f (Noir close-up from the White base, a duplicate composition) and the earlier mauve, forest and bordeaux
sets (removed from exports, cards and masters).

Exports: tennis-dots/exports/{amethyst,rouge,vert}-riviere-bracelet-01..04, noir-riviere-bracelet-silver-01..04,
midnight-riviere-bracelet-04-new-closeup, crystal-riviere-bracelet-03-closeup, rouge-filament-bracelet-01..04,
verdant-filament-bracelet-01..04. Masters (q95) in stock-dec12/gen/<handle>/. Size cards (house card, 17.5 cm, round
stones about 4 mm): tennis-dots/shopify/{amethyst,rouge,vert}-riviere-bracelet-size-guide.jpg and
noir-riviere-bracelet-silver-size-guide.jpg.

Names are provisional until the owner signs off: Amethyst / Rouge Rivière (4 mm) sit beside Amethyst / Rouge Rivière
Classique (3.5 mm); "Verdant Rivière" is already taken, hence Vert Rivière.

Next: S, the stainless steel designs (Albyluxe, 4 Dec), only those that are not already listed or held from 7 Nov.

Credits this redo: about 40 (20 jobs).

13 Dec: the purple silver Filament pack (stock video 1, 13-14.5 s: fine round stones, medium purple, silver metal) is plain amethyst by the owner's rule, so its four photos were made the same way as Noir - Silver (Aquarelle Lavender sources, amethyst reference d5dc0fc3, stones and metal changed only), 8 credits. Exports: tennis-dots/exports/amethyst-filament-bracelet-silver-01..04, card tennis-dots/shopify/amethyst-filament-bracelet-silver-size-guide.jpg (tennis-dots/build/amethyst_filament.py). The four Filament worn-close photos (-03) were re-cropped at the upper lip with no generation (tennis-dots/build/recrop_w2.py).

## S. Stainless steel designs (Albyluxe, 4 Dec order), 13 Dec

Ten new products (eleven SKUs: the fish drops come in blue and white). Every photo is a Higgsfield frame, checked at 100%
and on a 10 px grid for size (ear height about 60 mm as the scale). Picks are in stainless/build/approved.json (job ids)
and approved_files.json (result files); the full job log with every verdict is stainless/build/jobs_log.md.

| product | photos | sizes checked against |
|---|---|---|
| Molten Heart Studs (MHS) | packshot, worn, worn close, macro + card | stud 14 mm, heart stone 11 mm |
| Framed Marquise Studs (FMS) | 4 + card | stud 18 x 10 mm |
| Emerald-cut Solitaire Studs (ECS) | 4 + card | stud 16 x 12 mm, worn landscape |
| Four-Stone Linear Drops (FLD) | 4 + card | drop about 36 mm, four 6 mm stones |
| Fish Drop Earrings, Blue / White (FDB, FDW) | 4 per colour + card | drop 50 mm, oval 8 x 10 mm |
| Wavy Pear Fringe Necklace (WPN) | 4 + card | owner asked 20-40% smaller: pears now 6-10 mm, span about 4 cm |
| Molten Crystal Pendant Petite (MCP) | 4 + card | owner asked 20-40% smaller: pendant 12 x 9 mm |
| Cushion / Round / Trillion Bezel Sets (CBS, RBS, TBS) | packshot, two worn, studs, macro, necklace + card | pendant and studs 9-10 mm |

Fixes made on the way: the trillion studs point down in every frame now (they pointed up in the packshot, studs and
macro, unlike the owner's video and order photos); the MCP worn frame lost the aged-print border it inherited from its
source plate; every frame's edges were checked for borders, and the top 300 px of every worn frame for eyes (none).

Exports: stainless/exports/<handle>-NN.jpg (photo 01 1288 x 1288, the rest 1288 x 1600), made by stainless/build/export.py
from the picked files. Size cards: stainless/cards/<handle>-size-guide.jpg (1600 x 1600), from stainless/cards.json via
stainless/build/cards.py, which reuses the house card code in size-cards/build/cards.py.

Never ran (kept for the record): req_100/idx_100, idx_115, req_119/idx_119.

Open points for the owner: hands show in several worn frames; the W2 frames made from live plates sit close to live
poses, and many W1 frames share one pose; the WPN waves are drawn a little longer than the real chain; FLD 36 mm and the
45 cm chains are estimates (measure one before publishing); the RBS worn stud reads about 13% small.

Credits for the stainless photos: about 74.

13 Dec, applied in Shopify: the Filament swaps (Rouge, Verdant, Noir — Silver, Rose Tone), the Amethyst Filament — Silver
set (renamed from Lilac), and the Midnight and Crystal Rivière close-ups. See tennis-dots/shopify/swap_dec13_done.json.
No new generations for this step.
