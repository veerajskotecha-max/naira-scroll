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
