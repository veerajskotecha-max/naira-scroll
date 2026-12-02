# Four crazy videos (28-29 Nov 2026)

Three new 9:16 video ads on deep-stock pieces, shot on Higgsfield and edited here. Concepts: [CONCEPTS.md](CONCEPTS.md).

| Film | Piece | Finished film | Length |
|---|---|---|---|
| 1 CHOODIWALA | Triple Coil Wrap Bangle, ₹1,149 | `build/edit/v1_final.mp4` | 9.7 s |
| 2 GHADI | Marquise Drop Choker, ₹999 | `build/edit/v2_final.mp4` | 10.0 s |
| 3 CARROM | Monochrome Enamel Hoops, ₹999 | `build/edit/v3_final.mp4` | 7.0 s |
| 4 MOR NAACHA | Droplet Open Ring (gold tone), ₹899 | `build/edit/v4_final.mp4` | 10.8 s |

Review page with all four films: https://claude.ai/artifact/76u4hEmB1wNwZ8TPNiwvwZ (private to the owner).
The owner asked for no further Higgsfield spend on these films (29 Nov); later fixes are edit-only.
Round-2 review (`review_round2.json`, scored on the drafts): Choodiwala 6, Ghadi 5, Carrom 6, Mor Naacha 7 out of 10. Its edit fixes are in the finals; what it still
marks down needs new footage (Carrom's hoops slowly turn in the close-up; Ghadi's pendulum disc tears for a frame at each right-hand swing and its collar ribbing is
uneven; Choodiwala never shows the coil being one piece on screen).

Nothing here has gone to Meta. Nothing uploads without the owner's go-ahead.

## Product-only films (30 Nov 2026)

The owner said the four scene films "look AI" and asked for two product-only films with the background colour-coded
to the piece, then for those to be elegant, classic, slower and captioned in English.

| Film | Piece | Finished film | Length |
|---|---|---|---|
| BLACK? WHITE? BOTH. | Monochrome Enamel Hoops, ₹999 | `build/edit/pA_final.mp4` | 13.3 s |
| ONLY THE HEARTS ARE BLUE | Aqua Heart Drops, ₹1,299 | `build/edit/pB_final.mp4` | 10.2 s |

Review page: https://claude.ai/artifact/MnTQNFxmec6CFTqQW3scFP (private to the owner).

- The finals are the "crazy edit": the owner found the slow classic cuts too slow and plain, liked the edit of the
  first cut but found it fast, so these bring the effects back at a pace in between, with the English captions.
- Hoops: half-frame colour panels (Black? / White?), "Both." split on the measured seam with a zoom pulse, a wipe made
  of the hoop's own stripes, three detail punch-ins with plaques (Black enamel / White enamel / Gold-tone rails), the
  chequered floor ("With a crisp white shirt, or all black."), a 2x2 / 3x3 / 4x4 mosaic whose alternate tiles swap
  halves (no mirrored hoop), price card.
- Aqua: deep grey set with only the hearts in colour, two heartbeats and a blue bloom ("Only the hearts are blue, /
  until everything is."), one heart-shaped wipe out of the stone, zoom pulses on the macro with "Heart-cut." then
  "Pale blue." in one slot, the arc detail ("Clear cubic zirconia."), a chequer mosaic of the grey and blue plates
  ending all blue, price card. Every line is backed by the listing.
- Round 4 review, on the first crazy-edit cut: hoops 7.5 to 8.5 (ship), aqua 6.5 to 7.5 (not yet). Its fixes are in
  the finals: the composited-looking light sweep is gone (hook is the sharp still with zoom pulses), plaques moved off
  the hoop, larger card small print, hearts fully blue in the grey opening (mask taken from the ungraded still), heart
  wipe used once and anchored on the stones, a caption that hit the stones on the heartbeat moved to one slot.
- Build: `build/edit/pA4_overlay.html` + `pA4_spec.json` (+ `pA4_seam.js`, the measured seam of the set), and
  `pB4_overlay.html` + `pB4_spec.json`, cut with `build/compose3.py` (24 fps; zoompan punches, pulses and slow zooms
  about a stated centre; mosaic; fine grain; `body` pass for measuring the picture before type is drawn).
  `build/flood.py` makes the grey-to-colour opening from a still; `build/grade.py` brings the aqua pictures to the
  real stone's colour.
- Earlier cuts kept for the record: the fast Hinglish cuts `pA_cut1.mp4` / `pB_cut1.mp4` (`pA_overlay.html`,
  `pB_overlay.html`), whose captions the owner rejected ("Dil hilta hai" in particular), and the slow classic
  overlays and specs `pA2_*` / `pB2_*` / `pA3_*` / `pB3_*`, which the owner found too slow and plain.
- Reviews (`review_product_films.json`): three rounds of independent lenses (AI tells, product fidelity, craft).
  Round 1 on the fast cuts: hoops 7, aqua 5. Round 2 on the first slow cuts: hoops 6.5 to 7.5, aqua 6 to 8.
  Round 3 on the next cut: hoops 7 to 7.5, aqua 6 to 6.5; no fidelity fault in any round. Every edit fix they
  asked for is in the finals: type cut by the seam, split price card, stepped zooms, long dissolves that doubled the
  piece (now 6-frame soft cuts or hard cuts), captions too brief, dust on the enamel, a heart paler than its set.
  Rounds 1 to 3 were of earlier cuts; the crazy-edit finals carry round 4's fixes and have not been re-scored.
- Credits: 42 (6 stills at 2, 6 Kling O3 takes at 5; `mode: "pro"`, `sound: "off"`, 4 s). Balance 215.31. The slow
  recuts cost nothing.

Lessons from this round:

- Product-only studio sets pass as real where the scene films did not. Stills from GPT Image 2.6 at 2K are the most
  convincing frames; slow pushes and 1.4x crops on them hold up.
- Kling keeps rigid metal rigid when only the light moves. Anything that hangs free (the heart stones) goes soft and
  trembles; a review caught the left heart melting for a quarter of a second. Use the still for hanging stones.
- The image model drew the pale blue heart as turquoise (hue 189, saturation 0.6) and built the set in the same
  colour. The listing photos measure hue 209, saturation 0.2 to 0.25. `grade.py` shifts the cyan-blue range only.
- Mirrored tiles show an earring of the opposite hand, which the pair does not contain. Never flip the piece.
- A caption on a two-colour set breaks at a word space on the seam (white words on the black side, ink on the white
  side). Splitting letters on the seam only works for one large word, and only with the seam measured per frame.
- Captions need their own clock: 36 or more frames fully visible for a sentence, clear of every dissolve.
- A zoom on a still done at output size moves in whole-pixel steps and reads as a slideshow; do it at 3x and scale down.
- ffmpeg `scale` with `eval=frame` followed by `crop` anchors the zoom at the top-left corner whatever centre is
  asked for (crop keeps its first-frame size). compose3 now zooms with `zoompan`; check a zoom by measuring a fixed
  edge in the picture.
- A long cross-dissolve between two scales of the same piece shows it doubled. Use a 6-frame soft cut or a hard cut.

## Four more product films (1 Dec 2026)

The owner approved the two crazy-edit films ("These 2 were good") and asked for two more on other in-stock pieces, then
for the same two pieces as black-background reels "where we disassemble and assemble it", like the Prism Rivière reel.

| Film | Piece | Finished film | Length |
|---|---|---|---|
| C. IN ONE WAVE (deep green set) | Verdant Eternity Band, ₹1,049 | `build/edit/pC_final.mp4` | 13.3 s |
| D. THEN ONE OF MINT (ivory and mint sets) | Mint Pear Drop Earrings, ₹1,049 | `build/edit/pD_final.mp4` | 13.0 s |
| E. EVERY STONE, ITS OWN SEAT (black, take-apart) | Verdant Eternity Band | `build/edit/pE_final.mp4` | 12.8 s |
| F. FOUR STONES, ONE FINE FRAME (black, take-apart) | Mint Pear Drop Earrings | `build/edit/pF_final.mp4` | 13.8 s |

Review page (all six product films): https://claude.ai/artifact/MnTQNFxmec6CFTqQW3scFP (private to the owner).

- **C** is all stills. A wave-edged band, scalloped with a row of pavé dots, carries "Green." / "And clear." / "In one
  wave." (the second beat cuts closer on the wave), then rolls down the frame as the wipe; three close-ups with
  plaques, a tag, a chequer mosaic of the block and gloss set-ups, price card. `pC_overlay.html` + `pC_spec.json`.
- **D** counts "One. Two. Three." over the clear stones on an ivory plate, then the mint plate blooms out of the mint
  stone through a pear-shaped mask (`build/bloom.py`: two pixel-aligned stills, nothing painted), "Then one of mint.";
  pear wipe, heartbeat on the stone, claws, the pair with the listing's styling tip, a chequer of both plates
  (`build/mosaic.py`), price card. The ivory plate is an edit of the mint plate with one change (the set).
- **E and F** follow the Prism Rivière reel's grammar on pure black: hook sentence with the live price, a close beat,
  the piece comes apart, punch-ins with dot-and-line callouts name the parts, it goes back together, price card.
  How the take-apart is made: a whole still on black; a taken-apart still that is an edit of it with one change (the
  stones lifted out, the metal on the same pixels); one Kling O3 take with the whole still as first frame and the
  taken-apart still as last frame; the reassembly is that take reversed. Stills that sit next to the take are scaled
  to its geometry (`scale=1080:1910,pad=1080:1912:0:1`) so cuts do not jump. Black lets the edit move and resize the
  piece with plain black padding. `pE_overlay.html` + `pE_spec.json`, `pF_overlay.html` + `pF_spec.json`.
- New tools: `build/bloom.py`, `build/mosaic.py`, `build/padfill.py` (adds wall beside a still with real texture,
  not a smear). `build/compose3.py` now turns every overlay frame to RGBA before laying it on: a mixed sequence made
  ffmpeg drop one frame and double the next at every full-screen wipe (the approved films carry that hitch).

Lessons from this round:

- An "edit image 1, the one change that matters" prompt keeps a piece on the same pixels (0 px shift measured), which
  makes two-plate devices possible: a set-colour change, and a whole / taken-apart pair for a first-and-last-frame take.
- Kling O3 moves rigid stones cleanly between a first and last frame when the prompt says the metal does not move and
  each stone "keeps its shape, facets, size and colour"; no morphing in either take.
- Light-pass takes are a gamble: one grew small glints (replaced by the still after review), one grew star flares,
  one grew stars and a light shaft. Prefer the still with an edit zoom.
- A pair generated straight onto black came out with a glow twice. Editing the verified pair still ("replace the set
  with pure black") gave a clean edge first time.
- On black, check the post or clasp position against the listing before building the taken-apart view: the first
  single earring had its post under the wrong stone.
- ffmpeg's `pad` silently centres the picture when the offset does not fit; crop first if the piece has to sit low.
- Credits on 1 Dec: 24 for C and D (7 stills, 2 takes), 47 off the balance for E and F (9 stills and 3 takes, 33 at
  quoted prices; the two first-and-last-frame takes seem to be charged 12 each). Balance 144.31.

### Second cuts of E and F (after six independent reviews)

Three reviewers per reel (real or AI, fidelity to the listing, edit craft) read the first cuts frame by frame; all six
are in `review_product_films.json` under `round5_takeapart_reels_first_cuts` (real 6.5, fidelity 6.5, craft 6 for both).
The second cuts are `build/edit/pE2_final.mp4` (12.75 s) and `build/edit/pF2_final.mp4` (13.4 s), with
`pE2_overlay.html` / `pE2_spec.json` and `pF2_overlay.html` / `pF2_spec.json`. The `pE_*` and `pF_*` files are the
first cuts the reviews describe.

- **The AI tell was the model-made motion, not the stills.** On the band two stones fused on the way out and one split
  on the way back; on the earring the stones shrank and softened in flight and the cut back to the still redrew them.
  The take-apart is now built in the edit from the two stills: `build/explode.py` lifts each loose part off the black
  of the taken-apart still, paints it out of the plate and moves it in a straight line from its seat to where it
  hovers, rippled one after another; the reassembly is a second, faster build played backwards. Nothing is redrawn,
  so a stone cannot fuse, shrink or soften. `build/glide.py` eases one still between two placements (the band's move
  into the price card). No model-made motion is left in either reel.
- **Counts have to agree.** The band has 11 ovals (7 on the wave, 1 under the loop-side claws, 3 on the far side) but
  the taken-apart still showed 9 loose stones; two were added by copying loose stones (`copy_of` in the spec).
- **Mint earring pictures corrected** (8 credits): the top clear stone was drawn too large in both close-ups and
  their twins (`p4_still_513/514`, `p6_still_721/722` replace 503/504 and 711/712). The post was drawn in the plane of
  the stones, so it is matted to black in the single-earring shots (`721m`, `722m`) and its callout dropped.
- **Film D recut** on the corrected stills: the count punches in on each stone, the bloom runs longer, the colour
  line and the tag hold longer, the second wipe opens on a stone.
- **Edit-craft notes still open on the second cuts** (none needs a new picture): a hook that moves before the first
  cut, fewer small-capital sublines (several are on for under 24 frames), the mint stone clear of the right edge in
  its callout shot, lining figures for the hook price, the piece a little higher on both price cards.
- Open questions for the owner: the listing packshot shows two same-hand earrings while the supplier photo shows a
  mirrored pair; the reels are silent while the Prism Rivière reel was cut to music.

## What is where

- `refs/` - listing photos used as references.
- `build/out/` - every 9:16 still generated (GPT Image 2.6, 2K), approved and rejected.
- `build/jobs.json`, `build/ref_ids.json` - Higgsfield job and media ids (no signed links). Raw takes in `build/takes/` are not
  committed; re-download them from these job ids.
- `build/overlay.cjs` - renders an overlay page (`build/edit/v*_overlay.html`) to transparent 30 fps PNG frames with Playwright.
- `build/compose.py` - cuts a film from a spec (`build/edit/v*_spec.json`): segments, optional speed and crop, held last frame,
  overlay, 1080x1920 30 fps H.264.
- `build/motion.py` - measures how much the background and the piece move in a take (the jewellery must stay rigid).

## What the first round of takes taught (V1)

- The same still as both start and end frame freezes the world. Start-only at 6 s drifts the camera and morphs the piece.
- Best: start-only, 4 s, pro, with a strict "static tripod shot, only the background moves" prompt. Even then the piece can rotate
  slightly as a rigid body.
- Foreground events give impossible physics; stray hands appear late in a clip, so cut before them.
- Stills: asking for "no face" with headroom gives cut-off or twisted necks; a natural chin-to-waist crop works.
- The coil's caps need "TALL NARROW rectangle, EXACTLY 8 stones in 2 columns of 4, caps FAR APART" spelled out.

## Credits

366.45 Higgsfield credits in all (623.76 at the start, 257.31 left): round 1 first drafts of films 1-3, 190.35;
round 2, 176.10 (Kling 4.0 test 15.00, Choodiwala reshoot 45.25, Ghadi reshoot 35.00, Carrom reshoot 50.75,
Mor Naacha 30.00). Nine round-2 takes came out at 720p because `resolution: "pro"` was passed instead of
`mode: "pro"`; the two used in the films were upscaled to 2k (bytedance_video_upscale, 2 credits each).

## Round 2 lessons

- Kling O3 start-frame takes at a busy stall summon strangers' hands and passers-by late in the clip; the handheld
  take stayed clean.
- "Flick the striker" makes Kling lift the striker toward the camera; a first-and-last-frame take pins the hoops,
  and the edit uses only the clean 0.7 s of the break before cutting to a close-up.
- GPT Image 2.6 keeps drawing 6 stones per cap; a crop-then-edit pass ("the one change that matters") gets 8.
- Asking for a clock dial high in frame with no face gives a headless neck; a chin-at-the-top crop fixes it.
- compose2.py cuts at the takes' native 24 fps and plays the take backwards under the price card instead of
  freezing.
