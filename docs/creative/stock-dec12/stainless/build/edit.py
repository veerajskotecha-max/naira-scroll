# Targeted edits of a generated frame with the same model (no hand retouching, no compositing): used when a frame is right in every
# way but one, so the model, the camera and the light stay as they are (as ../../../stock-2nov/build/edits.py).
# Usage: edit.py START KEY,KEY,... > req_START.json   (writes idx_START.json; each source is a job id, each extra a media or job id)
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
R = json.load(open(f"{H}/ref_ids.json")); A = json.load(open(f"{H}/approved.json"))
from build import END
GOLD = "Metal: warm 18k gold tone, never brassy, orange or greenish. "
E = {}
# 12 Dec (index 29): the cushion set came out three times with claws inside its bezels, which the supplier's set does not have; the
# third version (job 6bd9f243, index 24) is right in every other way, so only its claws go.
E["CBS_He"] = ("6bd9f243-b9ea-4521-8e7c-bb9f2e83de5d", [R["CBS_order"]],
  "EDIT IMAGE 1, a finished e-commerce product photograph of a cushion solitaire set (one necklace and a pair of studs) on a cream plaster cube. "
  "Change ONE thing only: each of the three clear cushion stones is held by four small round gold claws at its corners; remove those twelve claws "
  "completely, so every stone sits directly inside the smooth, continuous polished gold bezel lip that already surrounds it, the lip running "
  "unbroken round all four corners, as clean at the corners as along the sides, exactly like the supplier's own set in IMAGE 2 (look only at its "
  "bezels; ignore its card, its bag and its background). Keep everything else in IMAGE 1 exactly as it is: the same framing and crop, the same "
  "cube, background, light and shadows, the same chain and the same single round ring above the pendant, the same stone facets, sizes, shapes and "
  "positions, the same gold tone. Do not move, resize, redraw or restyle anything else. No lettering, no watermark.")

# 13 Dec: worn frames measured against the body came out too large (pendant 1.75-1.9x on MCP, fringe about 2x on WPN, studs and
# pendants 1.25-1.35x on RBS and TBS). New frames with stronger scale words came out the same or larger, so, as on 2 Nov (N02, A16),
# the clean frames are shrunk in place, named against her lips (about 5cm wide) and her earlobe. IMAGE 2 is the approved packshot.
KEEP = ("Keep everything else in IMAGE 1 exactly as it is: the model, her lips, her skin, {extra}the crop, the camisole, the hair, the "
        "background and the light. ")
MCP = ("EDIT IMAGE 1, a photograph of a woman wearing a small gold solitaire pendant on a fine cable chain. Make ONE change only: the PENDANT "
  "is far too large; shrink it to a little over HALF its present size, so the whole pendant, the clear stone and its gold frame together, is "
  "only about a QUARTER of the width of her lips and narrower than one of her fingertips. Keep its exact design as IMAGE 2 shows it: ONE clear "
  "ELONGATED HEXAGON step-cut stone with its long axis level, wider than tall, in a thick, smooth, high-polish gold frame with an irregular, "
  "softly molten outline, joined in line to the chain at its upper left and upper right, with no bail; only its size changes. It hangs in the "
  "same place, on the same fine cable chain, which keeps its thickness. ")
E["MCP_W1s"] = ("4fc29c3b-222a-4dc0-ab7b-91df8e76f5fc", [A["MCP_H"]], MCP + KEEP.format(extra="") + GOLD + END)   # from 52
E["MCP_W2s"] = ("55e5819a-0102-4bdc-9f1a-e44740688855", [A["MCP_H"]], MCP + KEEP.format(extra="") + GOLD + END)   # from 53
WPN = ("EDIT IMAGE 1, a photograph of a woman wearing a gold wave necklace with a fringe of five clear pear stones. Make ONE change only: the "
  "FRINGE is far too large; shrink it to HALF its present size: each of the five clear pear-cut stones in its thin gold rim becomes HALF as "
  "long and HALF as wide, so the middle pear is now only about a fifth of the width of her lips and the end pears about half that, and the "
  "small tight waves of the fine polished chain become HALF as long and HALF as deep, the chain itself HALF as thick, a fine wire, so the whole "
  "fringe of five now spans only about the width of her lips. Keep its exact design as IMAGE 2 shows it: five pears graduated symmetrically, "
  "the largest in the middle, each hanging point up from a small gold jump ring at one of five consecutive outer crests of the wave; only its "
  "size changes. The necklace still lies in the same place at the base of her throat on her collarbones. ")
E["WPN_W1s"] = ("7216d75e-12bf-4984-b6b7-815f7f4d460f", [A["WPN_H"]], WPN + KEEP.format(extra="her hand, ") + GOLD + END)   # from 49
E["WPN_W2s"] = ("1aa36ac2-5555-41fe-9a57-aa8289f51701", [A["WPN_H"]], WPN + KEEP.format(extra="") + GOLD + END)            # from 50
SET = ("EDIT IMAGE 1, a photograph of a woman wearing a gold {shape} bezel solitaire stud earring and a matching pendant on a fine chain. "
  "Make {n} only: {change}Keep their exact design as IMAGE 2 shows it: {design}; only their size changes. ")
STUDS = ("the STUD EARRING and the PENDANT are both too large; shrink EACH of them to about {f} of its present size, so the stud is only "
  "about HALF as wide as her earlobe, with bare lobe showing all round it, and the pendant is exactly the same size as the stud. ")
RAISE = ("(2) the fine chain is SHORTER, so the pendant now hangs HIGHER, just below the hollow of her throat, about two fingers' width below "
  "it, the chain lying close round the base of her neck. ")
RBS = ("ONE clear round brilliant-cut stone in a thick, smooth, high-polish gold bezel with rounded outer walls, and the pendant hangs from ONE "
  "small round gold jump ring at the top of its bezel")
TBS = ("ONE clear trillion-cut stone, a triangle with gently curved sides and softly rounded points, set POINT DOWN in a thick, smooth, "
  "high-polish gold bezel with rounded outer walls, and the pendant sits point down ON the fine chain, which meets it at its left and right "
  "upper corners, with no ring and no bail")
PLACE = "The stud stays in the same piercing and the chain keeps its thickness. "
E["RBS_W1s"] = ("c59c0efd-76b4-4c92-ab40-3e1b5124d521", [A["RBS_H"]], SET.format(shape="round", n="ONE change", change=STUDS.format(
  f="FOUR FIFTHS"), design=RBS) + PLACE + "The pendant hangs in the same place. " + KEEP.format(extra="her ear, ") + GOLD + END)   # from 55
E["RBS_W1r"] = ("c59c0efd-76b4-4c92-ab40-3e1b5124d521", [A["RBS_H"]], SET.format(shape="round", n="TWO changes", change="(1) " + STUDS.format(
  f="FOUR FIFTHS") + RAISE, design=RBS).replace("only their size changes", "only their size and the pendant's height change") + PLACE +
  KEEP.format(extra="her ear, ") + GOLD + END)                                                                                      # from 55
E["TBS_W1s"] = ("f827b9f6-0a3b-49f3-ac7c-eb46c1b409c7", [A["TBS_H"]], SET.format(shape="trillion", n="ONE change", change=STUDS.format(
  f="THREE QUARTERS"), design=TBS) + PLACE + "The pendant hangs in the same place. " + KEEP.format(extra="her ear, her hand, ") + GOLD + END)  # from 59

# 13 Dec, later: three macros are right in every way but one detail at 100%. The hexagon pendant's chain (79) is lumpy, its links doubled
# and fused, worst at the two joins; the cushion pendant (84) hangs from a thick loop with a second ring through it and the chain is not
# clearly through either; the round pendant (58) hangs from one thick tube. The order photos show each set pendant on ONE small ring.
FIX = ("Keep everything else in IMAGE 1 exactly as it is: the same framing and crop, the same cube, background, light and shadows, the same "
       "pendant, its stone, its facets, its gold frame, its size and its position. Do not move, resize, redraw or restyle anything else. ")
E["MCP_Mc"] = ("93fad80f-7e0f-4a79-9e24-5c6baf71f290", [A["MCP_H"]],                                                   # from 79
  "EDIT IMAGE 1, a finished macro product photograph of a gold pendant necklace resting on a cream plaster cube. Change ONE thing only: the "
  "fine gold cable chain on both sides of the pendant is lumpy, its links doubled, knotted and fused together, worst where it joins the frame; "
  "redraw the WHOLE chain on both sides as one clean, even, fine cable chain like the chain in IMAGE 2: every link a separate small oval ring of "
  "round wire, all the same size, each passing once through the next, alternately flat and edge-on, and the last link on each side passing once "
  "through the small loop at that side of the frame, the chain then running away smoothly in the same path as now. No knot, no tangle, no "
  "doubled or fused links, no extra rings. " + FIX + GOLD + END)
RING = ("Change ONE thing only: {now}; replace {it} with ONE small, slim, round gold jump ring of fine wire standing upright at the middle of the "
        "pendant's top edge, about a quarter as wide as the pendant, the fine cable chain passing straight through that one ring and running away "
        "on both sides in the same path as now, as IMAGE 2 shows (look only at the ring above its pendant and ignore everything else in IMAGE 2). "
        "No second ring, no loop, no tube, no bail. ")
E["CBS_MNb"] = ("39677325-fac1-4e89-83f1-da5aae8d808f", [A["CBS_H"]],                                                   # from 84
  "EDIT IMAGE 1, a finished macro product photograph of a gold cushion solitaire pendant on a fine cable chain resting on a cream plaster cube. "
  + RING.format(now="at the top of the pendant there is a thick round loop with a second ring hanging through it, and the chain does not clearly "
                    "pass through either", it="BOTH") + FIX + GOLD + END)
E["RBS_MNb"] = ("ff785e21-3fab-49af-a0c5-6fb8710fd689", [A["RBS_H"]],                                                   # from 58
  "EDIT IMAGE 1, a finished macro product photograph of a gold round solitaire pendant on a fine cable chain resting on a cream plaster cube. "
  + RING.format(now="at the top of the pendant there is one thick, heavy tube-like ring", it="it") + FIX + GOLD + END)
# The fish drops are one product in two colours. Their clear-stone worn close-ups came out 1.3 to 1.4 times too long twice (47, 91), so
# the white one is the approved blue close-up (44) with its two aqua stones made clear: the same frame, as the two colour variants share.
E["FDW_W2c"] = (A["FDB_W2"], [A["FDW_H"]],
  "EDIT IMAGE 1, a finished photograph of a woman wearing a gold fish drop earring. Change ONE thing only: the earring's two AQUA-BLUE stones, "
  "the small round eye stone near the tip of the gold head and the oval stone in fine gold claws below it, become CLEAR, colourless faceted "
  "stones with crisp white facet sparkle, exactly like the clear stones of the same earring in IMAGE 2 (look only at its stones and ignore its "
  "cube and background). Every other part of the earring stays exactly as it is: the gold head with its gill grooves, the gold claws, the small "
  "round clear stone in its bezel, the ribbed forked tail, the jump rings, the size, the shape and the position. Keep everything else in IMAGE 1 "
  "exactly as it is: the model, her skin, her ear, her hand, the crop, the camisole, the hair, the background and the light. No blue anywhere on "
  "the earring. " + GOLD + END)

# 13 Dec, later still: the plate swap (build.py SWAP, 100-103) kept the plate's model, pose and light, but our pieces still came out
# about 1.8 times the plate's pendant and the fringe about 2.4 times its span. As an EDIT of the plate photograph itself (IMAGE 1),
# with its own pendant or stud reshaped in place, the model keeps sizes as it keeps everything else in an edit; IMAGE 2, our approved
# packshot, gives the design only.
PKEEP = ("Keep everything else in IMAGE 1 exactly as it is: the model, her lips, her skin, {extra}the crop, the camisole, the hair, the background "
         "and the light. Look at IMAGE 2 only for the design of the piece; ignore its cube, its background and its size. ")
PFRONT = "EDIT IMAGE 1, a finished photograph of a woman wearing a fine gold chain with a small square clear solitaire pendant on a small bail. "
PQUART = ("EDIT IMAGE 1, a finished photograph of a woman, turned a quarter to the side, wearing a fine gold chain with a small square clear "
          "solitaire pendant on a small bail. ")
PSTUD = "EDIT IMAGE 1, a finished photograph of a woman's ear with one small pink octagon stud in her earlobe. "
PDROP = "EDIT IMAGE 1, a finished photograph of a woman's ear with one small gold hoop in her earlobe and a small clear pear stone hanging from it. "
SAME = ("The pendant stays EXACTLY the size of the present square pendant and in exactly the same place: the new pendant fits inside the outline "
        "of the old one, never larger. The chain is as fine as the present chain and follows exactly the same path round her neck. ")
NMCP = ("Change ONE thing only: the necklace becomes ours, shown in IMAGE 2: the square pendant becomes ONE clear ELONGATED HEXAGON step-cut stone "
        "with its long axis level, wider than tall, in a thick, smooth, high-polish gold frame with a softly molten, irregular outline, and the bail "
        "goes: a fine gold cable chain is joined in line to the frame at its upper left and its upper right, so the pendant sits level between the "
        "two sides of the chain. ")
NWPN = ("Change ONE thing only: the necklace becomes ours, shown in IMAGE 2: the chain becomes a FINE, light polished gold chain, as thin as the "
        "present chain, bent along its whole length into small, tight, even waves like a line of tiny ripples, never a rigid collar, never a thick "
        "wire; and the square pendant and its bail are replaced by a small fringe of FIVE clear pear-cut stones, each in a thin gold rim, hanging "
        "from small jump rings at five consecutive crests of the wave at the front, their points toward the chain, graduated symmetrically: the "
        "middle pear EXACTLY the size of the present square pendant, the next two a little smaller, the two end pears about half its size. The "
        "whole fringe of five spans only about three times the width of the present pendant, much narrower than her mouth, centred where the "
        "pendant is now. The chain follows exactly the same path round her neck. ")
NSET = ("Change ONE thing only: the necklace becomes ours, shown in IMAGE 2 (only its necklace; its earrings are NOT in this picture): the square "
        "stone becomes ONE clear {stone} faceted stone set in a THICK, smooth, high-polish gold BEZEL with rounded outer walls, with no claws or "
        "prongs, {hang}. ")
HANG_RING = "and the bail becomes ONE small, slim, round gold jump ring at the middle of its top edge, the fine gold cable chain passing straight through that one ring"
HANG_TBS = ("set POINT DOWN, and the bail goes: a fine gold cable chain meets the pendant at its LEFT and RIGHT upper corners, one side each, so it "
            "sits centred between the two sides of the chain")
STUD2 = ("Change ONE thing only: the pink octagon stud becomes ours, shown in IMAGE 2: ONE clear {stone} faceted stone in a THICK, smooth, "
         "high-polish gold BEZEL with rounded outer walls, with no claws or prongs{pt}. It stays EXACTLY the size of the present stud and in exactly "
         "the same place on the earlobe, never larger. The stone is CLEAR and colourless, never pink. ")
DROP2 = ("Change ONE thing only: the hoop and its pear become ours, shown in IMAGE 2: ONE linear drop earring of FOUR equal round clear brilliant "
         "stones in one straight vertical line, each in its own polished gold four-claw basket with the claws like a plus sign, joined stone to "
         "stone by small open round gold jump rings, the top stone on the earlobe exactly where the hoop goes in now and the line hanging straight "
         "down from it. Each stone is EXACTLY the size of the present small pear stone, and the whole earring hangs only about one and a half times "
         "the length of the present hoop, about half the height of her ear, ending well above her jaw line, never larger. ")
PL = {"front": "196749aa-2540-4a3e-9c06-ade415b41453", "quarter": "8b18dee8-81e8-4f38-91c7-6ba0385ee8d5",
      "s34": "5cbbbced-a6df-4d4d-918c-2a879f0a6e5b", "sclose": "bcf58881-0d72-411b-a425-a144883dbfca",
      "d34": "ab371c2b-9b29-4c7a-b025-3081d45e32ee", "dclose": "80504bc8-e8dc-4d16-9758-ed19cc515dfc"}
E["MCP_W1p"] = (PL["front"], [A["MCP_H"]], PFRONT + NMCP + SAME + PKEEP.format(extra="") + GOLD + END)
E["MCP_W2p"] = (PL["quarter"], [A["MCP_H"]], PQUART + NMCP + SAME + PKEEP.format(extra="her hand, ") + GOLD + END)
E["WPN_W1p"] = (PL["front"], [A["WPN_H"]], PFRONT + NWPN + PKEEP.format(extra="") + GOLD + END)
E["WPN_W2p"] = (PL["quarter"], [A["WPN_H"]], PQUART + NWPN + PKEEP.format(extra="her hand, ") + GOLD + END)
E["RBS_W1p"] = (PL["front"], [A["RBS_H"]], PFRONT + NSET.format(stone="ROUND brilliant-cut", hang=HANG_RING) + SAME + PKEEP.format(extra="") + GOLD + END)
E["CBS_W1p"] = (PL["front"], [A["CBS_H"]], PFRONT + NSET.format(stone="CUSHION-cut (a square with softly rounded corners)", hang=HANG_RING) + SAME + PKEEP.format(extra="") + GOLD + END)
E["TBS_W1p"] = (PL["front"], [A["TBS_H"]], PFRONT + NSET.format(stone="TRILLION-cut (a triangle with gently curved sides and softly rounded points)", hang=HANG_TBS) + SAME + PKEEP.format(extra="") + GOLD + END)
E["RBS_W2p"] = (PL["s34"], [A["RBS_E"]], PSTUD + STUD2.format(stone="ROUND brilliant-cut", pt="") + PKEEP.format(extra="her ear, ") + GOLD + END)
E["TBS_W2p"] = (PL["s34"], [A["TBS_E"]], PSTUD + STUD2.format(stone="TRILLION-cut (a triangle with gently curved sides and softly rounded points)", pt=", set POINT DOWN, its flat side at the top and its point at the bottom") + PKEEP.format(extra="her ear, ") + GOLD + END)
E["CBS_W2p"] = (PL["sclose"], [A["CBS_E"]], PSTUD + STUD2.format(stone="CUSHION-cut (a square with softly rounded corners)", pt=", set square") + PKEEP.format(extra="her ear, her hand, ") + GOLD + END)
E["FLD_W1p"] = (PL["d34"], [A["FLD_H"]], PDROP + DROP2 + PKEEP.format(extra="her ear, ") + GOLD + END)
E["FLD_W2p"] = (PL["dclose"], [A["FLD_H"]], PDROP + DROP2 + PKEEP.format(extra="her ear, her hand, ") + GOLD + END)

if __name__ == "__main__":
    start = int(sys.argv[1]); keys = sys.argv[2].split(",")
    out = []; idx = {}
    for i, k in enumerate(keys):
        src, extra, p = E[k]
        out.append({"index": start + i, "params": {"model": "nano_banana_pro", "resolution": "2k", "aspect_ratio": "4:5", "prompt": p,
                    "medias": [{"value": v, "role": "image_references"} for v in [src] + extra]}})
        idx[start + i] = f"{k} (edit of {src[:8]})"
    json.dump(idx, open(f"{H}/idx_{start}.json", "w")); print(json.dumps(out, ensure_ascii=False))
