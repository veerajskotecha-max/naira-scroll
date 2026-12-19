# Single-image edits, 15 Dec 2026 (no hand retouching, no compositing; crops only after).
# Ring worn frames: IMAGE 1 is an approved 31 Oct worn photo (albyluxe-31oct/exports/oval-duet-ring-02 and -03, uploaded again because the
# 31 Oct job ids no longer resolve); its ring becomes the new ring of the approved packshot (IMAGE 2) and nothing else changes, so the model,
# her pose and the true ring size stay. Measured on those frames, the old green oval is about 0.45 of the ring finger's width long; on the
# owner's worn photo (IMG_8776) the oval is about 0.36 of the finger's width long and both stones together about half of it, so the
# coloured stone comes down to about four fifths of the old oval.
# Heart chain (albyluxe-7nov L07): 03 has its hearts about a quarter too small against the neck (0.08 of the neck's width; the owner's
# photo shows about 0.107); 04, the macro, shows the chain between the hearts as a coiled spring, where the real hearts touch.
# Usage: edit.py START KEY,KEY,... > req_START.json   (writes idx_START.json)
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(f"{H}/ref_ids.json")); A = json.load(open(f"{H}/approved.json")) if os.path.exists(f"{H}/approved.json") else {}
END = ("No lettering, no watermark, no logo, no border. The picture runs edge to edge as a crisp, clean, modern digital studio photograph, "
       "shot today on a high-resolution digital camera.")
GOLD = "Metal: warm 18k gold tone, never brassy, orange or greenish. "
KEEP = ("Keep everything else in IMAGE 1 exactly as it is: the model, her lips, her skin, her hand and its pose, her nails, the crop, the "
        "camisole, the hair, the background and the light. Look at IMAGE 2 only for the design of the {what}; ignore its cube, its background "
        "and its size. ")

DESIGN = {
  "sapphire": ("ONE royal-blue OVAL faceted stone in four slim gold claws, lying ACROSS the band with its long axis along her finger, and right "
               "beside it ONE clear PEAR-shaped faceted stone about four fifths as long, lying ALONG the band at a right angle to the oval, its "
               "point tucked against the oval near one end: an offset L, their claws touching"),
  "olive": ("ONE dark olive-green OVAL faceted stone (the colour of a green olive, with small lime glints, never lime, never emerald) in four "
            "slim gold claws, lying ACROSS the band with its long axis along her finger, and right beside it ONE clear PEAR-shaped faceted "
            "stone about four fifths as long, lying ALONG the band at a right angle to the oval, its point tucked against the oval near one "
            "end: an offset L, their claws touching"),
  "emerald": ("ONE bright emerald-green OVAL faceted stone in four slim gold claws, lying ACROSS the band with its long axis along her "
              "finger, and tucked right beside it on the band ONE small clear faceted stone about two thirds as long as the oval, their "
              "claws touching"),
  "citrine": ("ONE canary-yellow PEAR-shaped faceted stone and ONE clear PEAR-shaped faceted stone about four fifths as long, side by side on top of "
              "the band, both long axes along her finger, HEAD TO TAIL: they point in OPPOSITE directions, a little offset on a diagonal, "
              "their claws touching"),
}
RING = ("EDIT IMAGE 1, a finished photograph of a woman with her hand at her collarbone, wearing a gold ring with a green oval stone and a "
        "small clear pear on her ring finger. Make ONE change only: the ring becomes ours, the ring in IMAGE 2: a SLIM TWO-STONE ring, "
        "{design}, on a plain, slim, highly polished gold band about 2mm wide with a softly rounded profile, closed all the way round, with "
        "no stones on the band. SIZE: the new ring sits on the same finger, in the same place and at the same angle as the present ring. "
        "{size} The two stones together cover only about half the width of the top of her finger; each stone is clearly smaller than her "
        "fingernail. The band is a fine gold line, slimmer than the present band. Exactly two stones, never three. ")
SIZE = {
  "pear": "The yellow pear is a little SMALLER than the present green oval, about four fifths of its size, its length only about a third of the width of her finger.",
  "oval": "The coloured oval is a little SMALLER than the present green oval, about four fifths of its size, its length only about a third of the width of her finger.",
}
E = {}
for k in DESIGN:
    p = RING.format(design=DESIGN[k], size=SIZE["pear" if k == "citrine" else "oval"]) + KEEP.format(what="ring") + GOLD + END
    if f"{k}_H" in A:
        E[f"{k}_W1"] = ("gpt", R["odr_old_w1"], [A[f"{k}_H"]], p)
        E[f"{k}_W2"] = ("gpt", R["odr_old_w2"], [A[f"{k}_H"]], p)

HEART = ("EDIT IMAGE 1, a finished photograph of a woman with her hand at her collarbone, wearing a flat silver snake chain necklace with a "
         "row of eleven small puffed hearts at the base of her throat. Make ONE change only: the HEARTS are too small; make every heart ONE "
         "THIRD LARGER, one and a third times its present width and height, so each heart is about as wide as one of her fingernails. The "
         "eleven hearts stay touching side by side in ONE row, centred where the row is now, so the row grows a third wider. Keep their exact "
         "design as IMAGE 2 shows it: ELEVEN puffed hearts, all pointing down, alternating from one end of the row to the other: silver, "
         "gold, silver, gold, silver, gold, silver, gold, silver, gold, silver; six smooth, highly polished silver-tone hearts and five "
         "gold-tone hearts covered in tiny clear pave stones; never two silver or two gold hearts side by side; only their size changes. The "
         "flat, smooth silver snake chain keeps its width and follows the same path round her neck. ")
TT = "Metal: bright silver tone and warm gold tone exactly where IMAGE 2 shows them. "
heart = HEART + KEEP.format(what="hearts") + TT + END
E["TTHS_W2g"] = ("gpt", R["tths_old_w2"], [R["tths_H_plate"]], heart)
E["TTHS_W2s"] = ("seedream", R["tths_old_w2"], [R["tths_H_plate"]], heart)
E["TTHS_Mg"] = ("gpt", R["tths_old_m"], [R["tths_H_plate"]],
  "EDIT IMAGE 1, a finished macro product photograph of a necklace of puffed hearts on a flat silver snake chain, resting on a cream "
  "plaster cube. Change ONE thing only: in the small gaps between the hearts the chain shows as a ribbed coil, like a spring; close those "
  "gaps, so each heart sits snug against the next, touching it, and no chain shows between the hearts, as in IMAGE 2, where the hearts touch "
  "in one continuous row (look only at its hearts; ignore its cube and its framing). Wherever the chain still shows it is a flat, smooth, "
  "bright silver ribbon, never a coil, never a spring. Keep everything else in IMAGE 1 exactly as it is: each heart's shape, size, colour, "
  "polish and pave stones, the order of the hearts, the framing and crop, the cube, the background, the light and the shadows. Never add or "
  "remove a heart. " + TT + END)

# Sapphire packshot: the sapphire and the olive ring are the same supplier design (oval plus clear pear in an offset L), so the sapphire
# packshot is a colour-only edit of the approved olive packshot, the recipe that gave the olive its right colour (job 6a53edc0).
if "olive_H" in A:
    E["sapphire_Hc"] = ("nano", A["olive_H"], [R["sapphire"]],
      "EDIT IMAGE 1. Change ONE thing only: the colour of the oval stone. It becomes the rich royal blue of the oval stone in IMAGE 2 (the "
      "supplier's own photograph of this exact ring in blue): a deep, saturated royal blue with darker navy depths and bright blue glints "
      "inside; never black, never purple, never pale sky blue, never teal, never green. The stone keeps its facets, its sparkle and its hard "
      "white highlight points; only its colour changes. Keep everything else in IMAGE 1 exactly as it is: the ring, its gold band and claws, "
      "the clear pear and where it sits, the size and position of the ring, the plaster cube, the background, the framing and the light. "
      "Same aspect ratio, same composition, nothing added, nothing removed.")

# Olive macro: build.py's olive macro (400930cc) came out with the pear standing upright beside the oval, parallel to it, like two eggs;
# everything else in it is right (colour, size, light, framing). Single edit: turn the pear a quarter turn so it lies along the band.
TURN = ("EDIT IMAGE 1. Change ONE thing only: the clear pear-shaped stone. At present it stands upright beside the green oval, parallel to "
        "it, its point down, like two eggs side by side. Turn it a quarter turn so it lies ALONG the gold band, its long axis following the "
        "band to the right: its single point now faces LEFT, toward the oval, and touches the oval's right-hand claws near the oval's upper "
        "end; its rounded end faces right, away from the oval, sitting on top of the band. Seen from the camera it is now a pear lying on its "
        "side, wider than it is tall, at a right angle to the upright oval, so the two stones make an offset L, exactly as the clear pear "
        "lies against the oval in IMAGE 2 (the supplier's own photograph of this exact ring; look at IMAGE 2 only for how the pear lies). "
        "The pear keeps its size (about four fifths the length of the oval), its facets, its sparkle and its own slim gold claws. Keep "
        "everything else in IMAGE 1 exactly as it is: the green oval and its claws, the band, the plaster cube, the background, the framing "
        "and the light. Same aspect ratio, same composition, nothing added, nothing removed.")
E["olive_Mt"] = ("nano", "400930cc-6b70-4f25-b9b8-e9ab5a0587eb", [R["olive"]], TURN)
E["olive_MtG"] = ("gpt", "400930cc-6b70-4f25-b9b8-e9ab5a0587eb", [R["olive"]], TURN + " " + END)

# Sapphire W1: the gpt edit of the 31 Oct photo 02 (134ddca8) drew the blue stone as a pointed marquise with the pear parallel to it, so
# the sapphire W1 is a colour-only edit of the approved olive W1 (same supplier design), as was done for the packshot.
if "olive_W1" in A:
    E["sapphire_W1c"] = ("nano", A["olive_W1"], [R["sapphire"]],
      "EDIT IMAGE 1. Change ONE thing only: the colour of the oval stone in the ring on her finger. It becomes the rich royal blue of the "
      "oval stone in IMAGE 2 (the supplier's own photograph of this exact ring in blue): a deep, saturated royal blue with darker navy "
      "depths and bright blue glints inside; never black, never purple, never pale sky blue, never teal, never green. The stone keeps its "
      "oval shape, its size, its facets, its sparkle and its hard white highlight points; only its colour changes. Keep everything else in "
      "IMAGE 1 exactly as it is: the ring, its gold band and claws, the clear pear and where it sits, the size and position of the ring, her "
      "hand, her fingers, her nails, her skin, her lips, her hair, the camisole, the background, the framing and the light. Same aspect "
      "ratio, same composition, nothing added, nothing removed.")

# Sapphire macro: colour-only edit of the approved olive macro (pear already turned along the band), as for the packshot.
if "olive_M" in A:
    E["sapphire_Mc"] = ("nano", A["olive_M"], [R["sapphire"]],
      "EDIT IMAGE 1. Change ONE thing only: the colour of the oval stone. It becomes the rich royal blue of the oval stone in IMAGE 2 (the "
      "supplier's own photograph of this exact ring in blue): a deep, saturated royal blue with darker navy depths and bright blue glints "
      "inside; never black, never purple, never pale sky blue, never teal, never green. The stone keeps its oval shape, its size, its facets, "
      "its sparkle and its hard white highlight points; only its colour changes. Keep everything else in IMAGE 1 exactly as it is: the ring, "
      "its gold band and claws, the clear pear and where it lies, the plaster cube, the background, the framing and the light. Same aspect "
      "ratio, same composition, nothing added, nothing removed.")

# Sapphire W1, second try (the nano colour edit 8742a410 re-drew the ring larger, with a grainy blue and a pave-looking pear): the gpt
# edit of the 31 Oct photo 02 again, with the stone shapes spelt out, since the first try (134ddca8) drew a pointed marquise.
SHAPES = ("SHAPES: the royal-blue stone is a true OVAL, evenly rounded at both ends like an egg seen from above, never pointed at either end, "
          "never a marquise, never a pear; the clear stone is a PEAR with one rounded end and ONE point, its point toward the oval, and it "
          "does not lie parallel to the oval. Both stones are clean, single faceted stones, crisp and clear, never grainy, never pave. ")
if "sapphire_H" in A:
    p = (RING.format(design=DESIGN["sapphire"], size=SIZE["oval"]) + SHAPES + KEEP.format(what="ring") + GOLD + END)
    E["sapphire_W1r"] = ("gpt", R["odr_old_w1"], [A["sapphire_H"]], p)

# Owner, 15 Dec: "Yellow setting of stones check once". Checked against the supplier photo (IMG_8775) and the owner's worn photo
# (IMG_8776): the yellow pear is the larger stone and the clear pear about four fifths of it, head to tail. The approved worn shots
# (8f9ab5d5, 8f3a9d00) drew two stubby, nearly heart-shaped stones of equal size, and in mirror image (the clear stone on the wrong side
# for the way it points); the macro (c2b762a9) has the two pears the same size. The DESIGN line above said "nearly as long", which was the
# cause. Redo: the worn shots as fresh gpt edits of the 31 Oct frames, with the owner's worn photo of the yellow ring turned to the same
# angle as her hand (IMAGE 2, rotated, never mirrored) for the layout and the supplier crop (IMAGE 3) for the cut; the macro as a nano
# edit that only makes the clear pear smaller. The packshot (af5f3dd2) stands: right layout, right side, clear pear 0.83 of the yellow.
CI = ("EDIT IMAGE 1, a finished photograph of a woman with her hand at her collarbone, wearing a gold ring with a green oval stone and a "
      "small clear pear on her ring finger. Make ONE change only: the ring becomes ours, a SLIM TWO-STONE ring on a plain, slim, highly "
      "polished gold band about 2mm wide with a softly rounded profile, closed all the way round, with no stones on the band. IMAGE 2 is a "
      "phone photograph of our exact ring worn on a finger, turned to the same angle as her hand: copy from it how the two stones sit on "
      "the finger. IMAGE 3 is the supplier's own close-up of the same ring: copy from it the cut, the colour and the claws of the stones. "
      "THE STONES: exactly two slender PEAR-shaped faceted stones, each clearly longer than it is wide, each with one rounded end and ONE "
      "sharp point, each held in its own slim gold claws, never round, never heart-shaped, never triangular: a bright canary-yellow pear "
      "and a clear pear about four fifths of its length, so the clear stone is visibly the smaller of the two. They sit side by side across "
      "the top of her finger, both long axes along her finger, HEAD TO TAIL like yin and yang, pointing in OPPOSITE directions, their claws "
      "touching. {layout} SIZE: the new ring sits on the same finger, in the same place and at the same angle as the present ring. The "
      "yellow pear is a little SMALLER than the present green oval, about four fifths of its size, its length only about a third of the "
      "width of her finger. The two stones together cover only about half the width of the top of her finger; each stone is clearly "
      "smaller than her fingernail. The band is a fine gold line, slimmer than the present band. Exactly two stones, never three. Keep "
      "everything else in IMAGE 1 exactly as it is: the model, her lips, her skin, her hand and its pose, her nails, the crop, the camisole, "
      "the hair, the background and the light. Look at IMAGE 2 and IMAGE 3 only for the ring; ignore their fingers, skin, backgrounds, blur "
      "and size. Both stones are clean, single faceted stones, crisp and clear, never grainy, never pave. ")
CI_LAYOUT = {
  "f1": ("In this photograph her fingertip points to the LEFT, so, exactly as in IMAGE 2: the canary-yellow pear is the UPPER stone of the "
         "pair and its point aims to the RIGHT, toward her knuckles; the smaller clear pear is the LOWER stone and its point aims to the "
         "LEFT, toward her fingertip."),
  "f2": ("In this photograph her fingertips point to the UPPER LEFT, so, exactly as in IMAGE 2: the canary-yellow pear is the UPPER stone "
         "of the pair and its point aims to the lower RIGHT, toward her knuckles; the smaller clear pear is the LOWER stone and its point "
         "aims to the upper LEFT, toward her fingertip."),
}
E["citrine_W1x"] = ("gpt", R["odr_old_w1"], [R["ci_worn_rot_f1"], R["citrine"]], CI.format(layout=CI_LAYOUT["f1"]) + GOLD + END)
E["citrine_W2x"] = ("gpt", R["odr_old_w2"], [R["ci_worn_rot_f2"], R["citrine"]], CI.format(layout=CI_LAYOUT["f2"]) + GOLD + END)
if "citrine_M" in A:
    E["citrine_Ms"] = ("nano", A["citrine_M"], [R["citrine"]],
      "EDIT IMAGE 1. Change ONE thing only: the clear pear-shaped stone on the right is too big. On the real ring it is visibly the smaller "
      "of the two stones, as IMAGE 2 (the supplier's own photograph of this exact ring) shows. Make the clear pear SMALLER, about four "
      "fifths of the yellow pear's length and width, with its own slim gold claws made to fit it. Keep its rounded top end where it is now, "
      "beside the yellow pear's point, so its own point now ends clearly higher than the yellow pear's wide rounded lower end, and keep it "
      "touching the yellow pear's claws. The clear pear keeps its facets, its sparkle and its hard white highlight points. Keep everything "
      "else in IMAGE 1 exactly as it is: the yellow pear, its size, shape, colour and claws, the gold band, the plaster cube, the background, "
      "the framing and the light. Same aspect ratio, same composition, nothing added, nothing removed.")

# Second try at the yellow worn shots. W1x (a812362a) and W2x (8c551e2c) drew good slender pears with the clear one smaller, but both in
# mirror image: the model put the stones where the text said (yellow on top) and pointed them the way the supplier crop shows them
# (clear to the right, yellow to the left), and that ring cannot exist. Layout B is the supplier's own layout (clear pear on top, point to
# the right; yellow below, point to the left), which is also how the ring sits when worn the other way round, so the text, IMAGE 2 (the
# owner's photo, turned, never mirrored) and IMAGE 3 all agree. Checked: centre-to-centre vector x clear pointing direction is negative.
CI_LAYOUT_B = {
  "f1": ("In this photograph her fingertip points to the LEFT. Place the two stones exactly as IMAGE 2 and IMAGE 3 both show them: the "
         "smaller CLEAR pear is the UPPER stone of the pair and its point aims to the RIGHT; the canary-yellow pear is the LOWER stone and "
         "its point aims to the LEFT; the yellow pear's wide rounded end sits right below the clear pear's point, and the clear pear's "
         "rounded end sits right above the yellow pear's point."),
  "f2": ("In this photograph her fingertips point to the UPPER LEFT. Place the two stones exactly as IMAGE 2 shows them: the smaller "
         "CLEAR pear is the UPPER-RIGHT stone of the pair and its point aims to the LOWER RIGHT; the canary-yellow pear is the LOWER-LEFT "
         "stone and its point aims to the UPPER LEFT; the yellow pear's wide rounded end sits right beside the clear pear's point, and the "
         "clear pear's rounded end sits right beside the yellow pear's point."),
}
E["citrine_W1y"] = ("gpt", R["odr_old_w1"], [R["ci_worn_rotB_f1"], R["citrine"]], CI.format(layout=CI_LAYOUT_B["f1"]) + GOLD + END)
E["citrine_W2y"] = ("gpt", R["odr_old_w2"], [R["ci_worn_rotB_f2"], R["citrine"]], CI.format(layout=CI_LAYOUT_B["f2"]) + GOLD + END)
# W1y (82cb19d0) and W2y (ebe946f0) came back with clean slender pears, the clear one about 0.83 of the yellow, the right size, but with
# both pears pointing the same way: in W1y the yellow points right like the clear one, in W2y the clear points to the upper left like the
# yellow one. One more one-change edit on each turns only the wrong stone round (the choice of stone is the one that gives the real ring,
# not its mirror image). Both a nano and a gpt edit of each, keep the better.
TURN_Y = ("EDIT IMAGE 1. Change ONE thing only: on her ring, the canary-yellow pear-shaped stone is set the wrong way round. Turn the "
          "yellow pear around in its place, half a turn, so its sharp POINT aims to the LEFT, toward her fingertip, and its wide ROUNDED "
          "end is on the RIGHT, directly below the clear pear's point, exactly as IMAGE 2 (a photograph of the real ring at the same angle) "
          "shows: the two pears lie HEAD TO TAIL, pointing in OPPOSITE directions. Keep the yellow pear's size, colour and slim gold claws; "
          "keep the clear pear exactly as it is, with its point aiming to the RIGHT. Keep everything else in IMAGE 1 exactly as it is: the "
          "band, the hand, the fingers, the nails, the skin, the model, her lips, the camisole, the hair, the background, the crop and the "
          "light. Look at IMAGE 2 only for which way the stones point; ignore its finger, skin, blur and size. Same aspect ratio, same "
          "composition, nothing added, nothing removed. ")
TURN_C = ("EDIT IMAGE 1. Change ONE thing only: on her ring, the small clear pear-shaped stone is set the wrong way round. Turn the clear "
          "pear around in its place, half a turn, so its sharp POINT aims to the LOWER RIGHT, toward her knuckles, and its wide ROUNDED end "
          "is at its upper left, right beside the yellow pear's point, exactly as IMAGE 2 (a photograph of the real ring at the same angle) "
          "shows: the two pears lie HEAD TO TAIL, pointing in OPPOSITE directions. Keep the clear pear's size and its slim gold claws; keep "
          "the canary-yellow pear exactly as it is, with its point aiming to the UPPER LEFT. Keep everything else in IMAGE 1 exactly as it "
          "is: the band, the hand, the fingers, the nails, the skin, the model, her lips, the camisole, the hair, the background, the crop "
          "and the light. Look at IMAGE 2 only for which way the stones point; ignore its finger, skin, blur and size. Same aspect ratio, "
          "same composition, nothing added, nothing removed. ")
W1Y, W2Y = "82cb19d0-dd22-4a35-b663-f3fcd240c52d", "ebe946f0-4359-41a5-94a0-24cccb9e577b"
E["citrine_W1z_n"] = ("nano", W1Y, [R["ci_worn_rotB_f1"]], TURN_Y)
E["citrine_W1z_g"] = ("gpt", W1Y, [R["ci_worn_rotB_f1"]], TURN_Y + END)
E["citrine_W2z_n"] = ("nano", W2Y, [R["ci_worn_rotB_f2"]], TURN_C)
E["citrine_W2z_g"] = ("gpt", W2Y, [R["ci_worn_rotB_f2"]], TURN_C + END)
# The macro edit a0108631 only took the clear pear from 0.98 to 0.92 of the yellow; one more pass on it, asking for three quarters.
E["citrine_Ms2"] = ("nano", "a0108631-2e67-4592-874e-318b443d690c", [R["citrine"]],
  "EDIT IMAGE 1. Change ONE thing only: the clear pear-shaped stone on the right is still too big. On the real ring it is clearly the "
  "smaller of the two stones, as IMAGE 2 (the supplier's own photograph of this exact ring) shows. Make the clear pear and its slim gold "
  "claws about one fifth SMALLER again, so the clear pear is only about three quarters of the yellow pear's length and three quarters of "
  "its width. Keep its rounded top end where it is now, beside the yellow pear's point, and keep it touching the yellow pear's claws, so "
  "its own point now ends well above the yellow pear's wide rounded lower end. The clear pear keeps its facets, its sparkle and its hard "
  "white highlight points. Keep everything else in IMAGE 1 exactly as it is: the yellow pear, its size, shape, colour and claws, the gold "
  "band, the plaster cube, the background, the framing and the light. Same aspect ratio, same composition, nothing added, nothing removed.")

# Ms2 (bdb6c891, run on nano_banana_2 by the server) barely moved: the clear pear is still about 0.9 of the yellow. A gpt edit instead.
E["citrine_Ms3"] = ("gpt", "bdb6c891-4c0c-462c-a0e9-7e89dc7f17f9", [R["citrine"]],
  "EDIT IMAGE 1, a macro photograph of a gold ring with two pear-shaped stones on a plaster block. Make ONE change only: the clear "
  "pear-shaped stone on the right is too big; on the real ring it is clearly the smaller stone, as IMAGE 2 (the supplier's own photograph "
  "of this exact ring) shows. Make the clear pear and its slim gold claws clearly SMALLER: its length only about three quarters of the "
  "yellow pear's length and its width about three quarters of the yellow pear's width. Keep its rounded top end beside the yellow pear's "
  "point and keep it touching the yellow pear's claws, so its own point now ends well above the level of the yellow pear's rounded lower "
  "end. Keep the yellow pear exactly as it is, its size, shape, colour, facets and claws, and keep everything else in IMAGE 1 exactly as it "
  "is: the gold band, the plaster block, the background, the framing and the light. Both stones are clean, single faceted stones, crisp "
  "and clear, never grainy, never pave. " + GOLD + END)

# Round 4 (16 Dec). W1z_n (nano, a858c924): pears head to tail and the right way round, clear about 0.8 of the yellow, but both stones
# about 1.3x too big against the emerald/sapphire/olive stones in the same frame, and grainy. W1z_g (gpt, 9805a657): right size, yellow
# still pointing the same way as the clear. W2z_g (gpt, 80f60d31): right way round, clear a little bigger than the yellow (1.07).
# W2z_n (nano, 49b29150): stones drawn twice too big, dropped. Ms3 (gpt, 0e68e53f): clear pear overshot to 0.67 of the yellow.
E["citrine_W1f"] = ("gpt", "a858c924-65ef-42cb-8796-a401eec79b4e", [],
  "EDIT IMAGE 1. Change ONE thing only: the two stones on her ring are drawn too big and too grainy. Make the two pear-shaped stones and "
  "their slim gold claws about 25 percent SMALLER, each staying exactly where it is now and pointing exactly the way it points now: the "
  "clear pear at the upper right with its point aiming to the lower right, the canary-yellow pear at the lower left with its point aiming "
  "to the upper left, head to tail, their claws touching; the clear pear stays about four fifths of the yellow pear's length. Both are "
  "clean, single faceted stones with crisp facets and a few hard white highlight points, never grainy, never pave, never a cluster of tiny "
  "stones. Keep everything else in IMAGE 1 exactly as it is: the gold band, the hand, the fingers, the nails, the skin, the model, her lips, "
  "the camisole, the hair, the background, the crop and the light. Same aspect ratio, same composition, nothing added, nothing removed. "
  + GOLD + END)
E["citrine_W2f"] = ("gpt", "80f60d31-ebab-4427-a583-42472ed2700c", [],
  "EDIT IMAGE 1. Change ONE thing only: the clear pear-shaped stone on her ring is too big; on the real ring it is clearly the smaller of "
  "the two stones, about four fifths of the yellow pear's length. Make the clear pear and its slim gold claws about one fifth SMALLER, "
  "keeping it exactly where it is and pointing exactly the way it points now, its point aiming to the lower right, its rounded end beside "
  "the yellow pear's point, their claws touching. Keep the canary-yellow pear exactly as it is, its size, shape, colour, claws and the way "
  "it points. Both are clean, single faceted stones, crisp and clear, never grainy, never pave. Keep everything else in IMAGE 1 exactly as "
  "it is: the gold band, the hand, the fingers, the nails, the skin, the model, her lips, the camisole, the hair, the background, the crop "
  "and the light. Same aspect ratio, same composition, nothing added, nothing removed. " + GOLD + END)
E["citrine_Ms4"] = ("gpt", "bdb6c891-4c0c-462c-a0e9-7e89dc7f17f9", [R["citrine"]],
  "EDIT IMAGE 1, a macro photograph of a gold ring with two pear-shaped stones on a plaster block. Make ONE change only: the clear "
  "pear-shaped stone on the right is a little too big; on the real ring, as IMAGE 2 (the supplier's own photograph of this exact ring) "
  "shows, it is about four fifths of the yellow pear's length. Make the clear pear and its slim gold claws only a LITTLE smaller, about one "
  "eighth smaller than now, so it is about four fifths of the yellow pear's length and width, no smaller. Keep its rounded top end beside the "
  "yellow pear's point and keep it touching the yellow pear's claws. Keep the yellow pear exactly as it is, its size, shape, colour, facets "
  "and claws, and keep everything else in IMAGE 1 exactly as it is: the gold band, the plaster block, the background, the framing and the "
  "light. Both stones are clean, single faceted stones, crisp and clear, never grainy, never pave. " + GOLD + END)

# Owner, 15 Dec: "Make necklace 15% smaller". Both worn photos (02: the 7 Nov frame; 03: 7b16b843) get one gpt edit that scales the whole
# necklace to 0.85; measured before and after against the body (jobs_log.md).
SMALL = ("EDIT IMAGE 1, a finished photograph of a woman wearing a flat silver snake chain necklace with a row of eleven small puffed "
         "hearts at the base of her throat. Make ONE change only: the necklace looks about 15 percent too big on her. Make the WHOLE "
         "NECKLACE 15 PERCENT SMALLER: every heart 0.85 of its present width and height, the row of eleven hearts 15 percent narrower and "
         "still centred where it is now, and the flat snake chain about 15 percent finer, following the same path round her neck. Keep "
         "their exact design as IMAGE 2 shows it: ELEVEN puffed hearts, all pointing down, alternating from one end of the row to the "
         "other: silver, gold, silver, gold, silver, gold, silver, gold, silver, gold, silver; six smooth, highly polished silver-tone "
         "hearts and five gold-tone hearts covered in tiny clear pave stones; never two silver or two gold hearts side by side; only their "
         "size changes. Keep everything else in IMAGE 1 exactly as it is: the model, her lips, her skin, her neck and collarbones, her hand "
         "where it shows, the crop, the camisole and its straps, the hair, the background and the light. Look at IMAGE 2 only for the "
         "design of the hearts; ignore its cube, its background and its size. ")
E["TTHS_W1x"] = ("gpt", R["tths_old_w1"], [R["tths_H_plate"]], SMALL + TT + END)
if "TTHS_W2" in A:
    E["TTHS_W2x"] = ("gpt", A["TTHS_W2"], [R["tths_H_plate"]], SMALL + TT + END)

# Round 5 (16 Dec). W1f (38abc79b): right size and crisp, clear pear right, but the yellow pear was turned round and now points the same
# way as the clear one (both to the lower right): fails. W2f (ac3af70d): head to tail and the real ring's handedness, but the clear pear
# is still about as long as the yellow (supplier: 0.76-0.83). Ms4 (9758a767): head to tail, handedness right, clear 0.83 of the yellow:
# approved as the citrine macro. One last edit on each worn frame; if either fails, that frame is dropped rather than shipped wrong.
E["citrine_W1g"] = ("gpt", "38abc79b-3732-4cfd-8702-b20e941503f2", [],
  "EDIT IMAGE 1. Change ONE thing only: on her ring, the canary-yellow pear-shaped stone is set the wrong way round; right now both pears "
  "point the same way, to the lower right. Turn ONLY the yellow pear half a turn in its place, so its sharp POINT aims to the UPPER LEFT, "
  "toward her fingertip, and its wide ROUNDED end is at its lower right, toward her knuckle, just beside the clear pear's point. Then the "
  "two pears lie HEAD TO TAIL, pointing in OPPOSITE directions, like two nested commas. Keep the yellow pear's size, colour, facets and "
  "slim gold claws; keep the clear pear exactly as it is, its size and its point aiming to the lower right. Keep everything else in IMAGE 1 "
  "exactly as it is: the band, the hand, the fingers, the nails, the skin, the model, her lips, the camisole, the hair, the background, the "
  "crop and the light. Same aspect ratio, same composition, nothing added, nothing removed. " + GOLD + END)
E["citrine_W2g"] = ("gpt", "ac3af70d-f55c-40ee-9e9e-1a9bfbfbcc98", [],
  "EDIT IMAGE 1. Change ONE thing only: the clear pear-shaped stone on her ring is as big as the yellow one; on the real ring it is clearly "
  "the smaller stone. Scale the clear pear and its slim gold claws to 0.75 of their present length and width, keeping it exactly where it "
  "is and pointing exactly the way it points now, its point aiming to the lower right, its rounded end beside the yellow pear's point, "
  "their claws touching. Keep the canary-yellow pear exactly as it is: its size, shape, colour, claws and the way it points. Both are clean, "
  "single faceted stones, crisp and clear, never grainy, never pave. Keep everything else in IMAGE 1 exactly as it is: the gold band, the "
  "hand, the fingers, the nails, the skin, the model, her lips, the camisole, the hair, the background, the crop and the light. Same aspect "
  "ratio, same composition, nothing added, nothing removed. " + GOLD + END)

# Lilac Flutter Studs (albyluxe-7nov L04), 16 Dec. The 7 Nov exports keep their colour (stones measure L 59-63, C 16-17, hue 325-330 in
# CIELCh, the same as the supplier photo and the owner's photo IMG_8834), but 01 and 04 carry drawn-on four-point star flares, 02 draws
# the stud about 0.41 of the ear's height (about 24 mm; the owner's photo gives about 0.24, 15 mm) and 03 about 0.30, and both worn
# frames render the stones as sugary glitter. One gpt edit each; the noses in 02 and 03 are cropped out afterwards.
STUD = ("FOUR pale lilac stones around ONE tiny round gold bead: two slim MARQUISE stones of equal length at the top, angled up and outward "
        "like a butterfly's upper wings, and two larger PEAR-shaped stones below, angled down and outward like its lower wings, their points "
        "meeting at the gold bead; every stone is held in fine gold-tone claws")
CRISP = ("The stones are clean, transparent, crisply faceted cubic zirconia with sharp facet edges and a few small hard highlights, never "
         "sugary, never glittery, never frosted. ")
LFS_W = ("EDIT IMAGE 1, a finished photograph of a woman wearing one small lilac butterfly stud earring on her earlobe. Make ONE change "
         "only: the earring is drawn far too big for a real earlobe. Make the WHOLE EARRING {k} of its present width and height: it stays on "
         "the same spot on her lobe, at the same angle, and only its size changes. The real stud is about 15 mm across, about the width of "
         "her little fingernail, and sits on the lower part of the lobe, only about a quarter of the height of her ear. Keep its exact design "
         "as IMAGE 2 (the supplier's own photograph of this exact earring) shows: " + STUD + ". Keep the stones' colour exactly as it is now. "
         + CRISP + "Keep everything else in IMAGE 1 exactly as it is: the model, her ear, her lips, her skin, her hair, her jaw and neck, "
         "her hand where it shows, the camisole and its strap, the crop, the background and the light. Look at IMAGE 2 only for the design "
         "of the earring; ignore its plastic ear, its hand and its size. Same aspect ratio, same composition, nothing added, nothing removed. ")
LFS_S = ("EDIT IMAGE 1, a finished product photograph of {what}. Make ONE change only: remove every drawn-on four-point star flare and "
         "sparkle star in the picture; they are painted on, not real. Where they were, show the stones and gold claws as they really are, "
         "with crisp facets and small hard highlights like the other stones. Keep the earrings exactly as they are: their design, as IMAGE "
         "2 (the supplier's own photograph of this exact earring) shows it, " + STUD + "; their size, position, angle and colour. " + CRISP
         + "Keep everything else in IMAGE 1 exactly as it is: the plaster block, the shadows, the background, the framing and the light. "
         "Look at IMAGE 2 only for the design of the earring. Same aspect ratio, same composition, nothing added, nothing removed. ")
E["LFS_H"] = ("gpt", R["lfs_01"], [R["L04_det"]], LFS_S.format(what="a pair of lilac butterfly stud earrings standing on a plaster block") + GOLD + END)
E["LFS_W1"] = ("gpt", R["lfs_02"], [R["L04_det"]], LFS_W.format(k="0.6") + GOLD + END)
E["LFS_W2"] = ("gpt", R["lfs_03"], [R["L04_det"]], LFS_W.format(k="0.8") + GOLD + END)
E["LFS_M"] = ("gpt", R["lfs_04"], [R["L04_det"]], LFS_S.format(what="one lilac butterfly stud earring, close up, on a plaster block") + GOLD + END)

MODEL = {"nano": {"model": "nano_banana_pro", "resolution": "2k", "aspect_ratio": "4:5"},
         "gpt": {"model": "gpt_image_2_6", "quality": "high", "resolution": "2k", "aspect_ratio": "4:5", "use_unlim": False},
         "seedream": {"model": "seedream_v5_pro", "resolution": "2k", "aspect_ratio": "3:4"}}

if __name__ == "__main__":
    start = int(sys.argv[1]); keys = sys.argv[2].split(","); out = []; idx = {}
    for i, k in enumerate(keys):
        m, src, extra, p = E[k]
        out.append({"index": start + i, "params": dict(MODEL[m], prompt=p,
                    medias=[{"value": v, "role": "image_references"} for v in [src] + extra])})
        idx[start + i] = f"{k} ({m} edit of {src[:8]})"
    json.dump(idx, open(f"{H}/idx_{start}.json", "w")); print(json.dumps(out, ensure_ascii=False))
