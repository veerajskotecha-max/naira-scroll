# Baguette Huggies worn photo: earring 30% smaller (waiting for Higgsfield credits)

Owner, 27 Dec, with a screenshot of the Baguette Huggies page on nairaflore.com (opened from Instagram) showing the worn photo:
"Reduce size by 30%".

The photo is media `gid://shopify/MediaImage/46458293452962` on Baguette Huggies (`gid://shopify/Product/10344381251746`,
ACTIVE), alt "Baguette Huggies, Ruby — worn on the model", 1288 x 1600. Its original is
`docs/creative/edition-two-listings/exports/baguette-huggies-02.jpg` (331,632 bytes, the size Shopify has stored).

## Why the owner is right

Measured on the original (full resolution): the hoop runs from row 399 to row 527, about 128 px tall; the ear runs from the top
of the helix (row 147) to the bottom of the lobe (row 430), about 283 px. With an ear of about 60 mm the hoop reads about 27 mm.
The listing says "About 18mm across", so the photo draws it about 1.5 times too big. 30% smaller makes it about 19 mm, close to
the real piece (target: the hoop about a third of the ear's height, about 90 px of 283).

Also: the full photo shows the tip of the nose and a nostril (rows 0 to about 175). The product page happens to crop it out,
but the picture itself breaks the rule "crop at the upper lip, no nose". The new version gets cut below the nose in the same pass.

## Plan

1. One edit on Higgsfield, the same settings as the 15 Dec edits (`request.json`): gpt_image_2_6, high, 2k, 4:5, IMAGE 1 = the
   original, two tries. Quote on 27 Dec: 4 credits for the two. Balance on 27 Dec: 0.15 credits, so nothing can run until the
   owner tops up (never buy credits or change the plan from here).
2. Check each try at full size: the hoop about a third of the ear's height, the same design (one row of crosswise ruby
   baguettes on the lower half, plain gold upper half), same model, skin texture, camisole and light, no painted look.
3. Cut below the nose (crop only, no retouching), export, then put it on the listing in place with `fileUpdate`
   (same media id, alt text and gallery position), read it back with its `?v=` and log it here.
