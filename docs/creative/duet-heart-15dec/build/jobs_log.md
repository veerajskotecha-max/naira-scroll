# Jobs log: duet ring + heart chain, 15 Dec

All generation on Higgsfield, nano_banana_pro or gpt_image_2_6, 2k, 4:5, 2 credits each.

## Oval Duet Ring: packshots (req_0.json)

| idx | colour | job id | verdict |
|---|---|---|---|
| 0 | sapphire | 902c0c21-98bd-4c76-8bbb-1b15ea98c987 | pending |
| 1 | emerald | e0552a9e-0907-4dd2-8f1f-0cc0a812b11a | pending |
| 2 | olive | 285cbbba-1f1d-4b3e-9e55-5280f4d2c40c | pending |
| 3 | citrine | af5f3dd2-e377-4b1d-bc2a-a754378bc022 | pending |

(The first submission of the same four failed with "Media input not found" because
the 16 Oct plate had expired; nothing was charged. Plates now come from live exports,
see ref_ids.json.)

Packshot verdicts (checked at 2k against the supplier crops and the owner's worn photo):
- sapphire 902c0c21: PASS. Royal-blue oval, clear pear about 3/4 its length, claws touching, slim closed band.
- emerald e0552a9e: PASS. Bright emerald oval, small clear stone tucked behind it, as in the supplier photo.
- citrine af5f3dd2: PASS. Yellow pear and clear pear, head to tail, nearly the same length.
- olive 285cbbba: design PASS, colour too light and lime next to the supplier's dark olive; sent for a colour-only edit.

## Batch 2

| idx | what | job id | verdict |
|---|---|---|---|
| 4 | sapphire macro | 07b31984-1d4f-4fe8-acfc-867ce349a508 | pending |
| 5 | emerald macro | 984d06cc-8fb9-4ee3-9b38-989f431c216c | pending |
| 6 | citrine macro | 9e8157c1-6c85-4dc2-9be1-637866ca695f | pending |
| 7 | olive packshot, colour-only edit of 285cbbba | 6a53edc0-2f96-4372-97bd-eccabf5b9133 | pending |

Batch 2 verdicts:
- 4 sapphire macro 07b31984: FAIL. The pear is parallel to the oval and as long as it. The owner's worn photo and the supplier photo
  show the pear lying along the band at a right angle to the oval, its point tucked against it (an offset L), about 4/5 its length.
- 5 emerald macro 984d06cc: PASS. Emerald oval with a small round clear stone beside it, as in the supplier photo.
- 6 citrine macro 9e8157c1: FAIL. Both pears point the same way; the supplier's run head to tail.
- 7 olive colour edit 6a53edc0: the colour now matches the supplier's dark olive and nothing else moved, but the packshot has the same
  parallel-pear layout as the sapphire, so the olive packshot is redone with the sapphire (8, 9).
- Re-check of the packshots against the worn photo: sapphire 902c0c21 and olive 285cbbba have the pear parallel to the oval, so both are
  redone with an explicit L layout (build.py lock, 15 Dec note). Citrine af5f3dd2 (head to tail) and emerald e0552a9e stand.

## Batch 3

| idx | what | job id | verdict |
|---|---|---|---|
| 8 | sapphire packshot, L layout | 8578f4c2-5669-4409-924c-5718b1c464f4 | pending |
| 9 | olive packshot, L layout, darker olive | 606b9240-382e-4d52-8e8d-309242f4119e | pending |
| 10 | emerald W1, gpt edit of the 31 Oct worn photo 02 | f6e53474-c404-455d-8f93-3331151269ee | pending |
| 11 | heart chain 03, gpt edit: hearts a third larger | 7b16b843-563b-4526-a5c2-4d420d14645b | pending |

Batch 3 verdicts:
- 8 sapphire packshot 8578f4c2: FAIL. The pear now points into the oval, but the ring stands edge-on, so its circle does not show.
  Sapphire is redone as a colour-only edit of the approved olive packshot (same supplier design: oval plus clear pear in an offset L).
- 9 olive packshot 606b9240: PASS. Dark olive as in the supplier photo; the pear lies along the band with its point in the oval's side;
  pear about 0.79 of the oval's length; ring seen at three quarters.
- 10 emerald W1 f6e53474: PASS. Slim band; the oval is about 0.33 of the finger's width long (owner's photo: 0.36); small clear stone
  beside it; hand, pose and frame unchanged. Exported from the upper lip down, no nose.
- 11 heart chain 03 7b16b843: PASS. Eleven hearts alternating silver and gold, touching. Against the chain's opening at the base of
  the neck the heart row now spans about 0.83 (owner's worn photo: about 0.81; the old 03: about 0.67), so the hearts are at true size.
  Exported from the upper lip down (y 200 of 2240), no nose.

## Batch 4 (req_12.json; nano 2 credits, gpt 2 credits each)

| idx | what | job id | verdict |
|---|---|---|---|
| 12 | sapphire packshot, colour-only edit of the olive packshot 606b9240 | aebd1955-6085-4de3-bfd7-8add478b6d1f | pending |
| 13 | olive W1, gpt edit of the 31 Oct worn photo 02 | f4d1bb8d-84cb-4b89-9223-fd96091e07ff | pending |
| 14 | emerald W2, gpt edit of the 31 Oct worn photo 03 | a1f681e0-f9d8-4039-9d3b-9395dc92104e | pending |
| 15 | heart chain 04 macro, gpt edit: close the coil gaps so the hearts touch | 7b495937-7d2a-4940-918e-40539fd4808f | pending |

(15 was first refused by the 4-job limit and resubmitted alone; nothing was charged for the refusal.)
| 16 | olive macro (build.py, L lock, IMAGE 2 = olive packshot 606b9240) | 400930cc-6b70-4f25-b9b8-e9ab5a0587eb | pending |
| 17 | citrine macro redo (build.py, head-to-tail lock, IMAGE 2 = citrine packshot af5f3dd2) | c2b762a9-0145-447c-b560-d0f55b22ede7 | pending |

Batch 4 verdicts:
- 12 sapphire packshot aebd1955: PASS. Only the oval's colour changed, to the supplier's royal blue; the ring, the pear (point into the
  oval, along the band), the cube and the light are those of the approved olive packshot.
- 13 olive W1 f4d1bb8d: PASS. Dark olive oval about 0.7 of the old green oval (about 0.31 of the finger's width; owner's photo 0.36);
  clear pear beside it along the band, its point in the oval's shoulder (it sits a little more along the finger than on the owner's
  hand, readable as the same ring at listing size); slim closed band; hand and frame unchanged.
- 14 emerald W2 a1f681e0: PASS. Emerald oval plus a small round clear stone, claws touching, about 0.7 of the old oval; slim band; hand,
  fingers and frame as in the 31 Oct photo 03.

## Batch 5 (req_18.json; gpt 2 credits each)

| idx | what | job id | verdict |
|---|---|---|---|
| 18 | sapphire W1, gpt edit of the 31 Oct worn photo 02 | 134ddca8-ca00-4c54-9c84-895e4354edae | pending |
| 19 | sapphire W2, gpt edit of the 31 Oct worn photo 03 | 9011c1c6-b975-4781-b645-28a34c827fd8 | pending |
| 20 | olive W2, gpt edit of the 31 Oct worn photo 03 | f24f4827-76a5-4019-b248-8bc7e03d9921 | pending |

Batch 4b verdicts:
- 15 heart chain 04 macro 7b495937: PASS. The coil between the hearts is gone and the hearts touch; hearts, pave, cube, framing and
  light unchanged; crisp at 1:1.
- 16 olive macro 400930cc: FAIL. Colour and framing right, but the pear stands upright beside the oval, parallel to it (two eggs). Sent
  for a single edit that turns the pear along the band (24 nano, 25 gpt; the better one is kept).
- 17 citrine macro c2b762a9: PASS. Yellow pear and clear pear head to tail (one points up, one down), both across the band, nearly the
  same length, bright canary yellow.

## Batch 6

| idx | what | job id | verdict |
|---|---|---|---|
| 24 | olive macro, nano edit of 400930cc: pear turned along the band | a1879021-2aee-4f56-b450-348c0ebcff18 | pending |
| 21 | citrine W1, gpt edit of the 31 Oct worn photo 02 | 8f9ab5d5-be37-4a36-bc97-649301672c8d | pending |
| 22 | citrine W2, gpt edit of the 31 Oct worn photo 03 | 8f3a9d00-12f8-4414-9fc6-29cf5ab46aeb | pending |
| 26 | sapphire W1, nano colour-only edit of the approved olive W1 f4d1bb8d | 8742a410-b66c-498e-9667-5bfdc938d11e | pending |

Batch 5 and 6 verdicts:
- 18 sapphire W1 134ddca8: FAIL. The blue stone came out as a pointed marquise and the pear lies parallel to it. Replaced by 26.
- 19 sapphire W2 9011c1c6: PASS. Royal-blue oval with the clear pear above it, point into the oval, along the band; slim band; frame kept.
- 20 olive W2 f24f4827: PASS. Same layout in dark olive.
- 21 citrine W1 8f9ab5d5: PASS. Yellow and clear pears side by side on a diagonal, pointing opposite ways, nearly the same length.
- 22 citrine W2 8f3a9d00: PASS. Same, on the 03 frame.
- 24 olive macro a1879021: PASS. The pear now lies along the band, its point into the oval's side (an offset L); oval, band, cube and
  light unchanged. The pear reads a little shorter than four fifths of the oval (about 0.65), accepted.
| 27 | sapphire macro, nano colour-only edit of the approved olive macro a1879021 | e90c5496-5d88-48e0-b5a6-6f0425959f4a | pending |
- 26 sapphire W1 colour edit 8742a410: FAIL. Nano re-drew the ring: the blue oval larger than the olive one, grainy, and the pear
  turned upright with a pave-like look. Redone as a gpt edit of the 31 Oct photo 02 with the stone shapes spelt out (28).

| 28 | sapphire W1, second gpt edit of the 31 Oct photo 02 (shapes spelt out) | cf9e841b-6a1f-4722-8df0-e0fd4fef03ff | PASS |
- 27 sapphire macro e90c5496: PASS. Only the oval's colour changed (royal blue); pear along the band, cube and light as the olive macro.
- 28 sapphire W1 cf9e841b: PASS. A true royal-blue oval on a slim band, the clear stone tucked beside it along the band, sizes as the
  olive W1. Seen very close the clear stone's point is soft (it reads nearly egg-shaped); at listing size it reads as the small clear
  stone of the design. Accepted rather than use a fourth try.

Credits for this reshoot (15 Dec): batches 1 to 6 = 15 nano or gpt jobs at 2 credits each, plus one nano at 2 = about 56 credits in all
(three earlier batches 24, this stretch 32).

## Batch 7 (15 and 16 Dec; req_29 to req_49; nano or gpt, 2 credits each)

Owner, 15 Dec: "Yellow setting of stones check once" and "Make necklace 15% smaller". Checked against the supplier photo and the
owner's worn photo of the yellow ring: the yellow pear is the larger stone, the clear pear about four fifths of it, set head to tail.
The first citrine worn shots (8f9ab5d5, 8f3a9d00) had two stubby stones of equal size, in mirror image, and the macro (c2b762a9) had
the pears the same size, so all three were redone. The packshot af5f3dd2 stands (right layout, clear 0.83 of the yellow).

| idx | what | job id | verdict |
|---|---|---|---|
| 29 | citrine W1x, gpt edit of the 31 Oct photo 02 | a812362a-413f-444c-b61b-901839a252e6 | FAIL, mirror image |
| 30 | citrine W2x, gpt edit of the 31 Oct photo 03 | 8c551e2c-7583-4334-be87-e2cdfbe1a7f1 | FAIL, mirror image |
| 31 | heart chain 02, gpt edit: the whole necklace to 0.85 | fb1e4548-e269-4590-8200-aacb1ccd1973 | PASS |
| 32 | heart chain 03, gpt edit of 7b16b843: the whole necklace to 0.85 | fa95cb0e-f7ce-437c-9f5b-f96491285ed2 | PASS |
| 33 | citrine macro, nano edit of c2b762a9: clear pear smaller | a0108631-2e67-4592-874e-318b443d690c | FAIL, clear only 0.98 to 0.92 |
| 34 | citrine W1y, layout B (the supplier's own layout) | 82cb19d0-dd22-4a35-b663-f3fcd240c52d | FAIL, both pears point the same way |
| 35 | citrine W2y, layout B | ebe946f0-4359-41a5-94a0-24cccb9e577b | FAIL, both pears point the same way |
| 36 | citrine macro Ms2, edit of a0108631 (ran on nano_banana_2) | bdb6c891-4c0c-462c-a0e9-7e89dc7f17f9 | FAIL, clear still about 0.9 |
| 37 | citrine W1z_n, nano: turn the wrong stone round | a858c924-65ef-42cb-8796-a401eec79b4e | FAIL, stones 1.3x too big, grainy |
| 38 | citrine W2z_n, nano: turn the wrong stone round | 49b29150-0e32-41bc-8ab2-cfe530a56c85 | FAIL, stones twice too big |
| 39 | citrine W2z_g, gpt: turn the wrong stone round | 80f60d31-ebab-4427-a583-42472ed2700c | FAIL, clear 1.07 of the yellow |
| 40 | citrine W1z_g, gpt: turn the wrong stone round | 9805a657-8379-4726-92fd-89ba6132b97c | FAIL, yellow still points like the clear |
| 41 | citrine macro Ms3, gpt edit of bdb6c891 | 0e68e53f-1a79-480b-a7b0-af9c2f54d22e | FAIL, clear overshot to 0.67 |
| 42 | citrine W1f, gpt edit of a858c924 | 38abc79b-3732-4cfd-8702-b20e941503f2 | FAIL, both pears point to the lower right |
| 43 | citrine W2f, gpt edit of 80f60d31 | ac3af70d-f55c-40ee-9e9e-1a9bfbfbcc98 | USED, flagged (below) |
| 44 | citrine macro Ms4, gpt edit of bdb6c891 | 9758a767-ab97-4f77-bd13-f3ec4677e0ef | PASS |
| 45 | studs worn, gpt edit of the 7 Nov export 02, stud scaled to about 0.6 | 830fcff6-b794-4fe2-931a-2aef82028ca0 | PASS, note (below) |
| 46 | studs worn 2, gpt edit of the 7 Nov export 03 | none | refused: "Out of credits" |
| 47 | studs packshot, gpt edit of the 7 Nov export 01 | 7b35d1f2-fa0e-4d83-86d2-77d457b9c871 | PASS |
| 48 | studs macro, gpt edit of the 7 Nov export 04 | 9765032a-38ac-4ec1-ba06-78d1b3ecca6f | PASS |
| 49, 50 | citrine W1g, W2g: one last edit of 38abc79b and ac3af70d | none | not sent, no credits |

Batch 7 notes:
- 31 and 32 (heart chain, 15% smaller): 02 hearts about 0.84 of their old size, the row about 0.89; 03 mean heart width 73.6 to 62.6 px
  (0.85), the row 0.90 (the centre heart reads about 8% wider than its neighbours, perspective). Eleven hearts alternating silver and
  gold in both; model, hand and frame unchanged. Exports: 02 = crop (5, 28, 1786, 2240) of fb1e4548, 03 = crop (75, 200, 1717, 2240) of
  fa95cb0e, both to 1288x1600, both starting at the upper lip with no nose.
- 43 citrine W2f: pears head to tail and the real ring's handedness (centre-to-centre vector x clear pointing direction negative), on
  the ring finger, crop at the upper lip with no nose; but the clear pear reads about as long as the yellow (supplier 0.76 to 0.83).
  Used as citrine worn 2 (oval-duet-ring-11) with that flag; worn 1 had no frame that passed, so oval-duet-ring-10 was dropped.
- 44 citrine Ms4: yellow points up, clear points down, clear 0.83 of the yellow, handedness right (cross -357), crisp. Now
  oval-duet-ring-12.
- Studs colour: CIELCh of the stone pixels, owner photo L 61.8 C 17.7 h 330, supplier L04 crop 60.1 / 15.8 / 327, 7 Nov exports
  57.7 to 63.2 / 16.7 to 17.5 / 325 to 330. The colour already matched, so the edits only remove the painted star flares.
- 45 studs worn: stud 88 px wide against an ear about 470 px tall (0.19, about 12 mm; the owner's display-ear photo gives about 0.23,
  15 mm), so it reads a little small. The nose showed at the right edge: cropped to (0, 0, 1585, 1981), then 1288x1600.
- 47 and 48: star flares gone, design intact (two equal marquise on top, two pears below, gold tone bead), crisp at 1:1.

Credits: the account had 0.15 credits left on 16 Dec (job 46 refused) and still 0.15 on 19 Dec, so citrine worn 1 and 2 and the
second stud worn shot wait for a top up.

## Shopify, 16 to 19 Dec (all three DRAFT, on all six channels, isPublished false until the owner sets them live)

- Oval Duet Ring (10375501480098): media 11 to 16 and the size card replaced in place with fileUpdate (same URLs, new ?v); media 10
  (old citrine worn 1) taken off the product, the file kept. Media 11 alt now "worn on the ring finger, the hand at the collarbone".
  Eight variants added with productVariantsBulkCreate: sizes 7 and 8 for each colour, ODR-XX-7 and ODR-XX-8, Rs 999 (compare at
  Rs 1,249), 4 each, each on its colour's packshot. Now 12 variants, 48 units. Description rewritten: sizes US 6, 7 and 8, closed
  band not adjustable, the stone layout of each colour, clear pear about 4 x 6 mm (was 3 x 4), the "to confirm" and the birthstone tip
  gone, new tip "Stack two colours on neighbouring fingers", size card with ?v. SEO description updated.
- Two-Tone Heart Snake Chain (10488130437282): new, SKU TTHS, Rs 1,800 (owner, 17 Dec), no compare at, 20 units, Necklace
  (aa-6-8), photos 01 to 04 and the size card, Google and Facebook category metafields as the house drafts.
- Lilac Flutter Studs (10488142954658): new, SKU LFS, Rs 1,550 (owner, 16 Dec: "Lost at 1550 and 6 pcs", read as "list at"),
  6 units, Earrings (aa-6-6), photos 01 to 03 and the size card, tip "Wear them with the Lilac Papillon Ring" (that ring is live).
- Read back 19 Dec: statuses, prices, stock (48, 20, 6), alts, six channels each; every image downloaded with its ?v matches the
  local export (mean difference 0.2 to 1.8 of 255, the CDN's re-compression).
