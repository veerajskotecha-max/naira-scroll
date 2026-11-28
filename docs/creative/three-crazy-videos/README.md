# Three crazy videos (28 Nov 2026) - work in progress

Three new 9:16 video ads on deep-stock pieces, shot on Higgsfield and edited here. Concepts: [CONCEPTS.md](CONCEPTS.md).

| Film | Piece | Draft | Length | Status |
|---|---|---|---|---|
| 1 CHOODIWALA | Triple Coil Wrap Bangle, ₹1,149 | `build/edit/v1_draft2.mp4` | 9.4 s | in hard review |
| 2 GHADI | Marquise Drop Choker, ₹999 | `build/edit/v2_draft2.mp4` | 8.2 s | in hard review |
| 3 CARROM | Monochrome Enamel Hoops, ₹999 | `build/edit/v3_draft2.mp4` | 7.4 s | in hard review |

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

About 190 Higgsfield credits across the three films so far (balance 623.76 at the start, 433.41 after the V3 takes).
