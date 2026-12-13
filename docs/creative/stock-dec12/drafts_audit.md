# Draft bracelets: photo audit (12 Dec 2026)

Read-only audit: nothing was written to Shopify, no images were generated and nothing was committed.

- File paths in the tables are relative to `/home/user/naira-scroll/docs/creative/tennis-dots/`.
- Coordinates are pixels (x, y from the top-left) in that photo's own frame.
- Method:
  - All 32 live photos were downloaded at full size and viewed at 100–300%.
  - Stone colour is the median CIELab LCh (lightness L, chroma C, hue h) of the stone pixels. House targets (GENERATION_QUEUE.md): amethyst L40 C31 h316, rouge L33 C52 h18, green L42–45 C37–38 h138–141.
  - Duplicates were found by comparing grayscale images at 1/8 scale with the live Aquarelle Rivière, Crystal Filament — Silver and Crystal Rivière photos. A difference of 1 or less means the same file; 2–7 means the same framing, edited again.

## Applies to all 8

- **Sizes.** All 32 live photos are the correct size (01 is 1288x1288, 02–04 are 1288x1600, the card is 1600x1600). So is every replacement file below.
- **"Broken pixels".** There is no JPEG blocking at 100%. The live files are Shopify's re-encodes (about q77) of the 4–5 Dec exports. The broken pixels are leftovers from pixel recolouring:
  - hard-edged patches of the source colour (pale lilac, pink or peach) inside stones;
  - end stones that were never recoloured;
  - far-side stones that are flat cut-out blobs.

  Every recoloured set has them: Lilac, Noir, Verdant, Rouge and Confetti. Bordeaux is a clean recolour, but in the wrong colour and shape.
- **Face rule.** Every "worn close" (W2) frame shows the nose at the top (x≈640–800, y≈0–80). That covers the live Verdant p3, Rouge p3 and Crystal p3, and the new `-03` export of every Filament set. All W1 frames, and both worn frames of the Rouge Rivière set, are cropped at the upper lip (OK).
- **Card glyph.** Card titles that contain an em dash show a missing-glyph box "⊠" in its place:
  - Lilac Filament — Silver
  - Noir Filament — Silver
  - Crystal Filament — Rose Tone
  - Confetti Carré — Silver
  - also the live ACTIVE Crystal Filament — Silver card
  - also the new Noir Rivière — Silver card

  Card titles without a dash are fine.

## 1. Lilac Filament Bracelet — Silver (ADT54-LV-SV, stock 12)

Set to draft today (updatedAt 14:38 UTC). It was ACTIVE in the morning snapshot.

| Pos | Media ID | Shows | Size | Verdict |
|---|---|---|---|---|
| 1 | 47226173391010 | Packshot on plaster (Aquarelle Lavender pixel-recoloured, metal recoloured to silver) | 1288x1288 | BAD. The stones are lilac, not amethyst: L53 C27 h307 against the L40 C31 h316 target. Gold/peach is left on the far-side links by the clasp (x370–520, y220–260) and on the right-end links (x920–1020, y270–380). There are copper rims at the claw bases, pale pink patches in the right-end stones (x1000–1080, y480–560) and peach blobs on the clasp. |
| 2 | 47226173423778 | Macro | 1288x1600 | BAD. The far-side stones are flat lilac cut-outs with peach/gold halos (x60–250, y50–560). The middle stones are fused into lilac and peach islands (x100–560, y440–800). The front stones have salmon patches (y800–1030), and there are gold specks along the left edge. |
| 3 | 47226173456546 | Size card | 1600x1600 | BAD. The title reads "LILAC FILAMENT BRACELET ⊠ SILVER". |

**Replace with:** nothing is ready. `exports/lilac-filament-bracelet-silver-01/-02.jpg` and `shopify/lilac-filament-bracelet-silver-size-guide.jpg` are the live files, unchanged since 5 Dec. There is no `stock-dec12/gen/` master.
**Missing:** every slot (packshot, worn, worn close, macro, card).
**Colour decision needed:** stock video 1 (13–14.5 s) shows the pack as lilac/purple with silver metal, but the owner's rule is plain amethyst purple.

## 2. Noir Filament Bracelet — Silver (ADT54-NR-SV, 12)

| Pos | Media ID | Shows | Size | Verdict |
|---|---|---|---|---|
| 1 | 47226172997794 | Packshot (pixel recolour) | 1288x1288 | BAD. Gold/peach is left on the far-side links by the clasp (x300–560, y225–260). The stones read as black holes with copper rims. The right-front stones (x900–1070, y540–620) have pink/mauve patches, with a pink glow on the plaster beside them. |
| 2 | 47226173030562 | Macro | 1288x1600 | BAD. The far-side stones are flat black ink-blot cut-outs with copper rims (x60–250, y50–560). Hard-edged pale pink/beige patches sit in the black stones at (590–640, 810–860), (780–830, 880–930), (980–1040, 920–970), (1240–1288, 960–1000) and (280–320, 640–680). |
| 3 | 47226173063330 | Size card | 1600x1600 | BAD: "⊠" in the title. |

**Replace with:**

| Slot | File | Size | 100% check |
|---|---|---|---|
| 1 | exports/noir-filament-bracelet-silver-01.jpg | 1288x1288 | OK: even silver, crisp black stones, no pink or gold. |
| 2 | exports/noir-filament-bracelet-silver-02.jpg | 1288x1600 | OK: worn shot cropped at the upper lip, bracelet clean. |
| 3 | exports/noir-filament-bracelet-silver-04.jpg | 1288x1600 | OK: macro, clean. |
| (4) | exports/noir-filament-bracelet-silver-03.jpg | 1288x1600 | FAIL: nose at the top. Hold it back, or re-crop it (see the end). |
| card | shopify/noir-filament-bracelet-silver-size-guide.jpg | 1600x1600 | FAIL: identical to the live card (⊠). |

**Missing:** a fixed card.

## 3. Verdant Filament Bracelet (ADT54-GN, 12)

| Pos | Media ID | Shows | Size | Verdict |
|---|---|---|---|---|
| 1 | 47226172440738 | Packshot (pixel recolour) | 1288x1288 | BAD. The far-side stones by the clasp are pale lavender-grey with small green centres (x300–600, y180–330). The right-end stones have pale lilac-pink centres (x955–1045, y510–590), with a lavender caustic on the plaster below them (x925–1005, y595–630). The green itself is on target (L40 C36 h142). |
| 2 | 47226172473506 | Worn, cropped at the upper lip | 1288x1600 | BAD. The stones are mottled green/mint with white blotches. The end stones were left pale lilac-pink (x515–560, y860–900; x845–890, y1040–1110). |
| 3 | 47226172506274 | Worn close | 1288x1600 | BAD. Nose at the top. The end stones are pale lilac-pink (x475–490, y965–990; x645–675, y1085–1115). |
| 4 | 47226172539042 | Macro | 1288x1600 | BAD. The far-side stones are flat green cut-outs (x60–250, y50–560). Pink/lavender patches sit in the middle and front stones at (270–320, 640–690), (400–460, 730–790), (580–640, 810–870), (780–830, 870–940) and (980–1040, 920–980). |
| 5 | 47226172571810 | Size card | 1600x1600 | OK: keep it. |

**Replace with:**

| Slot | File | Size | 100% check |
|---|---|---|---|
| 1 | exports/verdant-filament-bracelet-01.jpg | 1288x1288 | OK: even emerald, L42 C41 h145. Framed wider than the current photo. |
| 2 | exports/verdant-filament-bracelet-02.jpg | 1288x1600 | OK: cropped at the upper lip, bracelet clean. |
| 3 | exports/verdant-filament-bracelet-04.jpg | 1288x1600 | OK: macro, clean. L46 C51 h143, brighter than the house green (C37–38) but reads as emerald. |
| (4) | exports/verdant-filament-bracelet-03.jpg | 1288x1600 | FAIL: nose at the top. |
| card | keep the live 47226172571810 (= shopify/verdant-filament-bracelet-size-guide.jpg) | 1600x1600 | OK. |

**Missing:** nothing, as a 3-photo listing plus card. A fourth photo needs the W2 re-crop.

## 4. Rouge Filament Bracelet (ADT54-RG, 12)

| Pos | Media ID | Shows | Size | Verdict |
|---|---|---|---|---|
| 1 | 47226172244130 | Packshot (pixel recolour) | 1288x1288 | BAD. The far-side stones by the clasp are pale lavender-grey with small red centres (x300–600, y180–330). The right-end stones are raspberry with pale pink centres (x960–1050, y520–590), with a lavender caustic on the plaster below them (x930–1030, y595–630). |
| 2 | 47226172276898 | Worn, cropped at the upper lip | 1288x1600 | BAD. The red stones are mottled with white/pale-pink blotches. The end stones were left pale lilac-pink (x515–545, y860–900; x850–890, y1050–1110). |
| 3 | 47226172309666 | Worn close | 1288x1600 | BAD. Nose at the top. One end stone is pale lilac-pink (x475–500, y965–990). |
| 4 | 47226172342434 | Macro | 1288x1600 | BAD. The far-side stones are flat red cut-outs (x60–250, y50–560). Grey-lilac patches sit in the middle and front stones (e.g. x580–640, y810–870). |
| 5 | 47226172375202 | Size card | 1600x1600 | OK: keep it. |

**Replace with:**

| Slot | File | Size | 100% check |
|---|---|---|---|
| 1 | exports/rouge-filament-bracelet-01.jpg | 1288x1288 | OK: crimson L33 C52 h25 (target L33 C52 h18), no pink or lilac patches. |
| 2 | exports/rouge-filament-bracelet-02.jpg | 1288x1600 | OK: cropped at the upper lip, bracelet clean. |
| 3 | exports/rouge-filament-bracelet-04.jpg | 1288x1600 | OK: macro, L31 C51 h24. |
| (4) | exports/rouge-filament-bracelet-03.jpg | 1288x1600 | FAIL: nose at the top. |
| card | keep the live 47226172375202 (= shopify/rouge-filament-bracelet-size-guide.jpg) | 1600x1600 | OK. |

**Missing:** nothing, as a 3-photo listing plus card. A fourth photo needs the W2 re-crop.

## 5. Crystal Filament Bracelet, gold (ADT54-CL, 12)

| Pos | Media ID | Shows | Size | Verdict |
|---|---|---|---|---|
| 1 | 47226164248738 | Packshot | 1288x1288 | Clean at 100–200%: slight speckled grey in the stones, faint lilac caustic on the plaster at the right. Same framing as the live Crystal Filament — Silver 01 (difference 0.7) and the Aquarelle White packshot (3.1). |
| 2 | 47226164281506 | Worn, cropped at the upper lip | 1288x1600 | Clean. |
| 3 | 47226164314274 | Worn close | 1288x1600 | BAD: nose at the top. This is the same file as Aquarelle Rivière media 46625722892450 (White, worn; RGB difference 0.3). |
| 4 | 47226164347042 | Macro | 1288x1600 | Clean, but the same file as Aquarelle Rivière media 46625722925218 (White close-up; difference 0.25). Same framing as Rose Tone p2 and the Crystal Filament — Silver close-up. |
| 5 | 47226164379810 | Size card | 1600x1600 | OK. |

**Replace with:** nothing new. `exports/crystal-filament-bracelet-01..04.jpg` are the live files, and there is no gen master.
**Missing:** a W2 of its own without the face, and a close-up of its own. With what exists now, the minimum fix is to remove p3, leaving p1, p2, p4 and the card.
The README calls this "likely the same piece" as Aquarelle Rivière White (ADT06-WH, 0 in stock). The owner should confirm it is not a duplicate listing.

## 6. Crystal Filament Bracelet — Rose Tone (ADT54-CL-RS, 18)

| Pos | Media ID | Shows | Size | Verdict |
|---|---|---|---|---|
| 1 | 47226164150434 | Packshot, metal pixel-recoloured to rose | 1288x1288 | Clean at 100–300%, but this is the pixel recolour the owner rejected; commit 5e442f2 replaced it in the repo. Same framing as Crystal Filament — Silver 01 (0.4). Replace it. |
| 2 | 47226164183202 | Macro | 1288x1600 | Clean, but also a pixel recolour, and the same framing as Crystal Filament p4 and the Aquarelle White close-up (0.6). Replace it. |
| 3 | 47226164215970 | Size card | 1600x1600 | BAD: "⊠" in the title. |

**Replace with:**

| Slot | File | Size | 100% check |
|---|---|---|---|
| 1 | exports/crystal-filament-bracelet-rose-tone-01.jpg | 1288x1288 | OK. |
| 2 | exports/crystal-filament-bracelet-rose-tone-02.jpg | 1288x1600 | OK: cropped at the upper lip. |
| 3 | exports/crystal-filament-bracelet-rose-tone-04.jpg | 1288x1600 | OK. Same framing as the live Crystal Filament — Silver close-up (3.3), which is repetition within the line, by design. |
| (4) | exports/crystal-filament-bracelet-rose-tone-03.jpg | 1288x1600 | FAIL: nose at the top. |
| card | shopify/crystal-filament-bracelet-rose-tone-size-guide.jpg | 1600x1600 | FAIL: identical to the live card (⊠). |

**Missing:** a fixed card.

## 7. Bordeaux Carré Bracelet (ADT03-BX, 7)

| Pos | Media ID | Shows | Size | Verdict |
|---|---|---|---|---|
| 1 | 47236453662882 | Packshot, square stones (Emerald Carré recoloured) | 1288x1288 | BAD in colour and shape. The stones are wine, L24 C32 h30, against rouge L33 C52 h18: the rejected bordeaux tint. They are square, but the stock is round. The recolour itself is clean. Same framing as Confetti — Silver p1 (3.2). |
| 2 | 47236453695650 | Worn, cropped at the upper lip | 1288x1600 | BAD. Dull wine stones with a swirly, smeared texture (seen at 250%). |
| 3 | 47236453728418 | Worn close, cropped at the upper lip | 1288x1600 | BAD. Dull wine, blotchy stones. |
| 4 | 47236453761186 | Macro | 1288x1600 | BAD. Wine stones (L23 C33 h30) with large, hard-edged grey mirror facets carried over from the source, plus mottling. |
| 5 | 47236453793954 | Size card | 1600x1600 | BAD in content: it says "Square stones about 4 mm". The title renders fine. |

**Findings:**
- In stock video 1 (46.5–50.7 s), the dark red pack marked "7PCS" is round, about 4 mm, with gold metal. notes_working.md: "= photo-4 'Bordeaux' pack, ROUND not square".
- The draft's stock of 7 matches that pack.
- The owner says there is no bordeaux colour, only crimson.

**Recommendation (the owner decides):** turn this draft into the Rouge Rivière Bracelet (4 mm round, crimson, gold) rather than creating a separate product, so the same 7 units are not listed twice. The files for that:

| Slot | File | Size | 100% check |
|---|---|---|---|
| 1 | exports/rouge-riviere-bracelet-01.jpg | 1288x1288 | OK except one right-end stone with a violet/magenta cast (x1010–1060, y490–580; about 400 px at hue ≥340). It is small, but mauve is the tint the owner rejected, so fix that stone's hue before upload. |
| 2 | exports/rouge-riviere-bracelet-02.jpg | 1288x1600 | OK: arms crossed, cropped at the upper lip, hand looks natural, bracelet clean at 250%. |
| 3 | exports/rouge-riviere-bracelet-03.jpg | 1288x1600 | OK: hand on shoulder, cropped at the upper lip, bracelet clean at 250%. |
| 4 | exports/rouge-riviere-bracelet-04.jpg | 1288x1600 | OK: straight run, four-claw baskets with two rails, L30 C53 h27. The pale pink triangle in each stone is a reflection, not a defect. |
| 5 | shopify/rouge-riviere-bracelet-size-guide.jpg | 1600x1600 | OK: "ROUGE RIVIÈRE BRACELET", 17.5 cm, fits wrists 15–16 cm, "Round stones about 4 mm." |

- **Colour:** crimson, L29–30 C46–53 h26–27, slightly warmer than the house rouge (h18).
- **Framing:** matches the Amethyst, Vert and Noir Rivière sets and the live Crystal Rivière 01. This is repetition within the line, by design.
- **Needed beyond the photos (not done):**
  - new title;
  - new handle (rouge-riviere-bracelet is free);
  - new SKU (the ADT05 family has only ADT05 and ADT05-CL);
  - new description and alt text, which now say "Carré" and "square".

## 8. Confetti Carré Bracelet — Silver (ADT50-MC-SV, 12)

| Pos | Media ID | Shows | Size | Verdict |
|---|---|---|---|---|
| 1 | 47240082063522 | Packshot (Emerald Carré recoloured stone by stone, silver) | 1288x1288 | BAD: split stones. The yellow stone (x920–985, y545–620) spills a yellow wedge into the setting of the next, green stone (x985–1000, y570–596). The red stone (x262–320, y525–605) is two-tone, with a vertical seam at x≈291 and a green-grey top-left corner. |
| 2 | 47240082096290 | Macro | 1288x1600 | BAD. The left third of the violet stone (x1100–1180, y340–460) is pink, cut off by a hard, straight diagonal seam. Nearby claw tips have a peach/gold tint, and hard-edged grey mirror facets come from the source. |
| 3 | 47240082129058 | Size card | 1600x1600 | BAD. The title reads "CONFETTI CARRÉ BRACELET ⊠ SILVER" (16–19 cm, fits 13.5–17.5 cm). |

**Replace with:** nothing is ready. `exports/confetti-carre-bracelet-silver-01/-02.jpg` and the card are the live files. The rebuilt Confetti photos (`exports/confetti-carre-bracelet-01..04.jpg`) are gold only.
**Missing:** every slot.
**Check first:** stock video 1 shows only a gold Confetti pack (77–79.5 s). Confirm that a silver pack exists before new photos are made.

## Do the 4 new Rivière products already exist?

None of the four exists. I searched by title, handle and SKU across all statuses (12 Dec, about 18:45 UTC).

| Product | Title | Handle | SKU | Nearest existing |
|---|---|---|---|---|
| Amethyst Rivière Bracelet | no match | amethyst-riviere-bracelet is free | none planned in the repo; no ADT05-AM | Amethyst Rivière Classique Bracelet (ADT50-AM, ACTIVE, 12) |
| Rouge Rivière Bracelet | no match | rouge-riviere-bracelet is free | no ADT05-RG | Rouge Rivière Classique Bracelet (ADT50-RG, ACTIVE, 11) |
| Vert Rivière Bracelet | no match | vert-riviere-bracelet is free | no ADT05-GN | Verdant Rivière Bracelet (JDB201210-GN, UNLISTED) |
| Noir Rivière Bracelet — Silver | no match | noir-riviere-bracelet-silver and noir-riviere-bracelet are free | no ADT05-NR | none |

- The only product created since 5 Dec is Toggle Link Chain — Free Gift (11 Dec).
- The ADT05 family today is Midnight (navy) and Crystal (clear) only.
- **Names:** Amethyst Rivière and Rouge Rivière Bracelet would sit next to the live Amethyst Rivière Classique and Rouge Rivière Classique Bracelets.
- **Stock overlap (the same issue as Bordeaux):** notes_working.md says the photo-4 packs listed as Carré (black, dark red, lilac, green) are these round 4 mm packs.
  - Noir Carré (ADT03-NR, ACTIVE 12) may be the same units as Noir Rivière — Silver.
  - Lilac Carré (ADT03-LV, ACTIVE 12) may be the same units as Amethyst Rivière.
  - Emerald Carré took +12 from the green pack on 5 Dec (Vert Rivière).
- **Not ready:**
  - The Noir Rivière — Silver card has the "⊠" title defect.
  - I did not check the Amethyst, Vert and Noir Rivière photo sets at 100% here; they replace none of the 8 drafts.

## W2 re-crop (optional; not done here, no generation needed)

- **Source:** `/home/user/naira-scroll/docs/creative/stock-dec12/gen/<handle>/W2.jpg` (1792x2240), for these handles: rouge-filament-bracelet, verdant-filament-bracelet, noir-filament-bracelet-silver, crystal-filament-bracelet-rose-tone.
- **Crop:** the top of the upper lip is at y≈150. Crop the box (55, 150, 1737, 2240), then resize to 1288x1600.
- **Result:** the top edge sits at the upper lip, as in the W1 frames, with no upscaling (scale 0.77).

## Summary

| Draft | Remove | Add | Ready | Blockers |
|---|---|---|---|---|
| Lilac Filament — Silver | 1, 2, 3 | nothing ready | No | No replacement photos or card. Lilac vs amethyst decision. |
| Noir Filament — Silver | 1, 2, 3 | noir-filament-bracelet-silver-01, -02, -04 | Photos yes, card no | The card needs a re-render without the ⊠. 03 shows the nose (hold it back or re-crop). |
| Verdant Filament | 1, 2, 3, 4 (keep 5) | verdant-filament-bracelet-01, -02, -04 | Yes | 03 shows the nose (hold it back or re-crop). |
| Rouge Filament | 1, 2, 3, 4 (keep 5) | rouge-filament-bracelet-01, -02, -04 | Yes | 03 shows the nose (hold it back or re-crop). |
| Crystal Filament (gold) | 3 | nothing | Owner's call | The remaining photos are Aquarelle Rivière White's. Possible duplicate listing. |
| Crystal Filament — Rose Tone | 1, 2, 3 | crystal-filament-bracelet-rose-tone-01, -02, -04 | Photos yes, card no | Card ⊠. 03 shows the nose. |
| Bordeaux Carré | 1–5 | rouge-riviere-bracelet-01..04 + shopify/rouge-riviere-bracelet-size-guide.jpg | After the owner's OK | Convert to Rouge Rivière (title, handle, SKU, copy). Fix the hue of one stone in 01. |
| Confetti Carré — Silver | 1, 2, 3 | nothing ready | No | No replacement photos or card. No silver pack seen in the video. |

## 13 Dec follow-up

- **Worn-close photos.** The four Filament `-03` exports (Noir — Silver, Verdant, Rouge, Rose Tone) are re-cropped at the
  upper lip from their masters (`tennis-dots/build/recrop_w2.py`; the old files are in `build/superseded/*-03_nose.jpg`).
  Checked: no nose, bracelet clean at 100%.
- **Cards.** The "⊠" cards were redrawn on 13 Dec (`recard_dash.py`). All titles with a dash now print it.
- **Lilac Filament — Silver.** The pack is plain amethyst purple on silver, so there is a new set:
  `exports/amethyst-filament-bracelet-silver-01..04` and `shopify/amethyst-filament-bracelet-silver-size-guide.jpg`.
  The proposed name is Amethyst Filament Bracelet — Silver (handle and SKU ADT54-AM-SV are free). The rename needs the owner's yes.
- **Status read 13 Dec.** All 8 are DRAFT, with no channel changes and none of the photos changed in Shopify. Lilac Filament — Silver is DRAFT, not active.
  - The live Crystal Filament — Silver now opens on its close-up rather than its packshot. The photo order was changed outside this session at 02:41 UTC on 13 Dec, and has not been touched here.
- **Ready to run after a yes:** `tennis-dots/build/swap_dec13.py <sha>` writes `tennis-dots/shopify/swap_dec13.json`, which holds the swaps for Rouge, Verdant, Noir — Silver, Rose Tone and Amethyst, plus the other changes listed there.
- **Still the owner's call:**
  - Crystal Filament (gold): a possible duplicate of Aquarelle White.
  - Confetti Carré — Silver: no silver pack was seen in the video.
  - Bordeaux Carré: archive it, because its 7 units are the Rouge Rivière draft.

## 13 Dec — applied (owner's go-ahead)

Full record: `tennis-dots/shopify/swap_dec13_done.json`.

- **Rouge, Verdant, Noir — Silver and Rose Tone Filament.** New photos are in. Noir and Rose Tone gained their worn and worn-close photos. All four now run packshot, worn, worn close, macro, card, and the cards print the dash.
- **Lilac Filament — Silver.** This draft is now Amethyst Filament Bracelet — Silver (ADT54-AM-SV), with its new set and card. The old address redirects to the new one.
- **Crystal Filament (gold).** The photo showing the nose is off; four photos are left. It is still a draft and still a possible duplicate of Aquarelle White.
- **Bordeaux Carré.** Archived. Its 7 units are the Rouge Rivière draft.
- **The 14 new drafts.** All are on the six channels, and the ten stainless pieces have rounded prices.
  - Vert Rivière was set live by the owner from the Shopify iPhone app at 09:15 UTC.
- **Live listings.**
  - Crystal Filament — Silver has the fixed card and opens on its packshot again.
  - Midnight Rivière and Crystal Rivière have their new close-ups.
  - Cascade Pear Drop Earrings are at 16 and Pear Point Open Cuff at 10.
- **CDN note.** After an in-place card swap, the plain card address in a description can keep serving the old card from the CDN cache. That happened on Rose Tone. The three swapped cards' descriptions now load the card with its `?v=` version.
- **Untouched, the owner's call:**
  - Confetti Carré — Silver
  - the Carré stock counts
  - the Pear Tusk and butterfly stud counts
  - the "260" card sheet
