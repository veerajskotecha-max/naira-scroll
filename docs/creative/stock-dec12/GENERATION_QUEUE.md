# Photo generation queue, 12 Dec 2026

Owner (12 Dec): "Start image generation and end to end verify for no errors, sizing issues or AI looking - it has to be
exactly how our current listings are done." "The drafts are because it has issues in images ... looks AI, the broken pixels."
Defects found at 100% in the drafted listings (all from pixel recolouring): Rouge Filament close-up has pale blotchy
stone facets and pale halos by the clasp; Verdant Filament worn photo has a pink stone left at each end; Crystal Filament
Rose Tone metal reads peach. -> Pixel recolouring is dropped. Every new photo is a Higgsfield edit of an accepted listing
photo (same model, orange slip dress, crop below the nose, cream plaster block) changing only the stones and, where
needed, the metal; colour reference = a crop of the real pack from the 12 Dec stock video (refs/).

Model: gpt_image_2_6, quality high, 2k, 4:5, medias role image_references, 2 credits per job, at most 4 at once.
Check per photo at 100% before use: stone colour on every stone (ends of strand included), no blotches or halos, metal
tone even, stone size and count as the source (sizing), skin and dress untouched, no added sparkle, no AI look.

Sources (accepted, live): Aquarelle Lavender aditya-bracelets/exports/aquarelle-riviere-bracelet-04..07 (H, W1, W2, M),
Aquarelle White -08..11, Midnight Riviere midnight-riviere-bracelet-01..04 (4 mm round).

| # | listing | base | change | ref | status |
|---|---|---|---|---|---|
| A | Rouge Filament (ADT54-RG, draft) | Aquarelle Lavender x4 | stones deep red | refs/fine_red.jpg | DONE: jobs b16635cd 712ed7e9 970e97d4 b6f8c033, checked at 100%, exported |
| B | Verdant Filament (ADT54-GN, draft) | Aquarelle Lavender x4 | stones deep green | refs/fine_green.jpg | DONE: jobs 2d143cf1 66d32221 3d44ab94 cf6f5a97, checked at 100%, exported |
| C | Noir Filament - Silver (ADT54-NR-SV, draft) | Aquarelle Lavender x4 | stones black, metal silver | refs/fine_black_silver.jpg | DONE: jobs f75e8e22 eb05cf15 8305560c 457f63d5, checked, exported (4 photos now) |
| D | Crystal Filament - Rose Tone (ADT54-CL-RS, draft) | Aquarelle White x4 | metal rose gold | - | DONE: jobs 132846aa 949c9bb0 9109a28b bd02457a, checked, exported (4 photos now) |
| E | black 4 mm round, silver tone (photo-4 pack D1; now wrongly Noir Carre) | Midnight x4 | stones black, metal silver | refs/round22_black.jpg | DONE as noir-riviere-bracelet-silver: H W1 W2 23462b6a b5d00764 69020974 + M 039121aa (Aquarelle base); checked |
| F | purple 4 mm round (D3; now wrongly Lilac Carre) | Midnight x4 | stones dusky purple | refs/round22_purple.jpg | DONE as mauve-riviere-bracelet: H W1 W2 7f20daf9 d1068f62 b6fe32ae + M 85b1110d (Aquarelle base, purple packshot as colour ref; e0e25817 and 4e23363a rejected); checked |
| G | green 4 mm round (D4; its 12 went to Emerald Carre) | Midnight x4 | stones deep green | refs/round22_green.jpg | DONE as forest-riviere-bracelet: 6081afb1 aee8e961 e0adfca8 + M 316deab5; checked |
| H | dark red 4 mm round, 7 pcs (D2; now wrongly Bordeaux Carre) | Midnight x4 | stones deep wine red | refs/round22_darkred.jpg | DONE as bordeaux-riviere-bracelet: H 66efdb4f, W1 21097aad, W2 7285bea3, M 4fa39f79 (Aquarelle base); checked |
| S | 12 stainless steel designs (Albyluxe 4 Dec) | video 2 frames | new photo sets | video 2 | after A-H |

Higgsfield media ids (imported from commit 5ed354b): lavender H 3a4c0560-282c-4f26-8927-f5af90223123, W1
d594a851-0f89-436d-a711-f5cc3097a10f, W2 995ed71e-cb7d-4d80-a4d5-abd46b78b901, M f378d1d9-b2dc-4d67-ab94-626884ae3afb;
refs fine_red 73227d38-8035-4437-86b5-945963c56fc7, fine_green 1338d685-a588-47d9-8636-121cc08188b3,
fine_black_silver 48068f5f-d980-4b55-8dab-bcad4eccb6ed.
More ids: white H b04c672d-f783-4773-973e-01ffba185bda, W1 821c03c6-ae13-4876-b727-7b25efe170c5, W2
73c891e4-8a6e-413a-9d47-376faf3d07ff, M 72cdbaeb-64be-4ff3-a934-6c6fd19c6515; midnight H dbcc3f99-7d0a-43f6-8a3f-5ccbc6c73b4c,
W1 15778695-a850-43b7-8069-5d3c7b400fea, W2 f10b5ef9-0db2-4305-b290-4837d57528b1, M a8f2a701-9192-4d8d-9856-05c53d26ad53;
refs round22_black 1e90cd1a-1aaa-4a05-b734-bf16980daf3b, purple 04c2ab98-9db4-486d-b585-e284d86536c1, green
555299aa-d52e-4d96-adcb-77f1108f3ae2, darkred 8d5afaa3-8379-4be2-afff-31560263f08f.

Found 12 Dec: the live Midnight Riviere close-up (midnight-riviere-bracelet-04) is the same crossover / Y composition the
owner rejected on the Ovales. All 4 mm round close-ups are made from the Aquarelle close-up (a clean curving run of round
stones in claws) instead, and Midnight's own close-up is replaced the same way (navy). Queue: I = Midnight close-up, navy.
Close-ups from the Aquarelle base: black 039121aa OK, purple e0e25817 too bright vs its own packshot -> redo with the purple packshot as colour ref, green 316deab5 OK, Midnight navy (I) 13bf9ee3 OK. Midnight close-up (I) exported as tennis-dots/exports/midnight-riviere-bracelet-04-new-closeup.jpg (job 13bf9ee3).

Checks, all at 100% against the source (scratchpad vcheck: framing drift 1.0-2.2 L, no leftover source colour on any stone):
every stone on the strand recoloured (ends included), no blotches or halos, metal even, same stone count and size as the
live Midnight photos, skin and dress untouched. Colour family board: purple and dark red read the same in packshot, worn and
close-up as the video pack. Size cards made with the house card (17.5 cm, round stones about 4 mm): tennis-dots/shopify/
{noir-riviere-bracelet-silver, mauve-riviere-bracelet, forest-riviere-bracelet, bordeaux-riviere-bracelet}-size-guide.jpg.
Titles and handles for E-H are provisional until the owner signs off in the stock-check page.
