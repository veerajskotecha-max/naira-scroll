# Stainless pieces from the 12 Dec stock check (video 2, the owner's photos and catalogue cards): a copy of ../../../albyluxe-7nov/build/build.py,
# the house recipe, on this folder's skus.json, ref_ids.json and approved.json. IMAGE 1 is the clean design authority (the supplier's catalogue
# picture or the owner's photo), IMAGE 2 the actual stock piece (a phone photo or a video still), then the house plate. Once a packshot is
# approved, the worn frames and the macro are made from it. One change from the copy: a set's worn close-up (W2) is made from its earrings
# packshot (E), as its earring macro is, so the necklace does not come along into an ear close-up. No palm shot (P) is made any more.
# 12 Dec: the first rectangle-stud packshot came back with a drawn star glint on one stone, so the light line now describes the sparkle as
# small round facet reflections instead of asking for "a hard white point".
# 12 Dec, later: "ehero" makes a set's earrings packshot from its approved set packshot (the cushion studs kept growing claws from
# the supplier photo alone), and "hplate" lays a packshot out like an approved one (the four-stone drops came out standing up
# with three stones; they now hang down the cube's front face like the approved fish drops, so all four stones show).
# Usage: build.py SKU:SHOT,SKU:SHOT,... start_index -> prints requests JSON (and writes idx_<start>.json).
import json, re, sys, os
H = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(f"{H}/skus.json")); R = json.load(open(f"{H}/ref_ids.json")); A = json.load(open(f"{H}/approved.json"))
# 12 Dec: the 16 Oct house plates have expired at Higgsfield ("Media input not found"), so the plates are now approved live listing photos
# from ../../../albyluxe-7nov/exports, one family per piece, picked so that the plate's own jewellery looks least like the piece being shot
# (a heart piece never gets the heart plates, an emerald-cut piece never the emerald-cut ones). Necklaces and sets take the necklace
# plates for their packshot and necklace macro, and their family's plates for the earrings packshot, the earring macro and the worn frames.
PLATES = {"ec":    {"block": "946ac9ae-464b-4515-92c0-f0ace570e924", "macro": "492bb5ab-25cc-4615-b28c-3980e238ce8a",      # emerald-cut-bezel-studs-01, -04
                    "ear34": "5fa50c51-18a4-43a3-b2ff-51a9e7b9cce8", "earclose": "126004ef-9679-41bc-8933-5fa38e7483b0"},  # -02, -03
          "heart": {"block": "b45ae692-5eeb-4c1b-af77-9426c12cc136", "macro": "8fcd54b1-0626-4daa-acf1-078a07e59d5c",      # baguette-heart-studs-01, -04
                    "ear34": "945c3f59-b522-4961-9d0e-b1a9d2dd65ed", "earclose": "c84d1c67-9ed8-479d-8abf-983da763fc24"},  # -02, -03
          "neck":  {"block": "b94c288e-14f3-43e0-8bc9-ad8fd996c23c",       # two-tone-heart-snake-chain-01: a necklace laid on the cube's top face
                    "macro": "48b6c7d3-3d0b-4ad8-875b-fe9a389d1a5c"}}      # baguette-heart-necklace-02: a pendant macro on the cube
FAM = {"MHS": "ec", "FMS": "heart", "ECS": "heart", "FLD": "ec", "FDB": "ec", "FDW": "ec",
       "WPN": "ec", "MCP": "heart", "CBS": "heart", "RBS": "ec", "TBS": "ec"}
# 13 Dec, later: worn frames still came out 1.3 to 2 times too big. The model copies the size of the jewellery it sees on the plate (the
# emerald-cut studs are 10 x 12.5mm, the heart studs 14mm), and neither scale words nor shrink edits move a pendant or a fringe. These
# frames now use owner-approved listing photos whose own jewellery is about the size of ours, and each frame IS that photograph with its
# jewellery swapped for our piece, at the same size and in the same place: the Asscher Solitaire Pendant (about 11mm; front and quarter
# views), the Blush Octagon Studs (about 10mm) and the Teardrop Pear Hoops (an 18mm hoop with a 5 x 7mm pear). A set's worn frames are
# split: its necklace alone on the pendant plate (W1) and one stud alone on the stud plate (W2).
# SUPERSEDED 13 Dec: these from-scratch plate swaps (jobs 100-103) still came out too large. The worn frames were finished instead
# with single-image edits (edit.py): GPT image 2 for shrinks and redraws (it overshoots a percentage ask by up to 1.5x and can
# miscount repeated stones), Seedream 5 for removals, recolours and edge clean-up (it keeps the rest unchanged but enlarges a
# swapped-in stud and barely shrinks). Picks and sizes are in approved.json and GENERATION_QUEUE.md. Kept for the record.
PLATES.update({"pend":  {"front": "196749aa-2540-4a3e-9c06-ade415b41453", "quarter": "8b18dee8-81e8-4f38-91c7-6ba0385ee8d5"},  # ../../../stock-2nov/exports/asscher-solitaire-pendant-02, -03
               "small": {"ear34": "5cbbbced-a6df-4d4d-918c-2a879f0a6e5b", "earclose": "bcf58881-0d72-411b-a425-a144883dbfca"},  # ../../../albyluxe-7nov/exports/blush-octagon-studs-02, -03
               "drop":  {"ear34": "ab371c2b-9b29-4c7a-b025-3081d45e32ee", "earclose": "80504bc8-e8dc-4d16-9758-ed19cc515dfc"}})  # teardrop-pear-hoops-02, -03
SHOWS = {("pend", "front"): "the model square to camera, cropped just above the upper lip, wearing a fine gold chain with a small square clear solitaire pendant on a small bail just below her collarbones",
         ("pend", "quarter"): "the model turned a quarter to the side, cropped just above the upper lip, her hand resting on her chest at the lower right, wearing a fine gold chain with a small square clear solitaire pendant on a small bail below her collarbones",
         ("small", "ear34"): "the model in three-quarter profile, cropped just above the upper lip, her ear sharp, with one small pink octagon stud in her earlobe",
         ("small", "earclose"): "a closer three-quarter view of the model's ear and neck, cropped just above the upper lip, her fingers touching her hair at the right, with one small pink octagon stud in her earlobe",
         ("drop", "ear34"): "the model in profile, cropped just above the upper lip, her ear sharp, with one small gold hoop in her earlobe and a small clear pear stone hanging from it",
         ("drop", "earclose"): "a close three-quarter view of the model's ear, jaw and neck, cropped just above the upper lip, her hand resting on her collarbone, with one small gold hoop in her earlobe and a small clear pear stone hanging from it"}
SWAP = {("MCP", "W1"): ("pend", "front"), ("MCP", "W2"): ("pend", "quarter"), ("WPN", "W1"): ("pend", "front"), ("WPN", "W2"): ("pend", "quarter"),
        ("RBS", "W1"): ("pend", "front"), ("TBS", "W1"): ("pend", "front"), ("CBS", "W1"): ("pend", "front"),
        ("RBS", "W2"): ("small", "ear34"), ("TBS", "W2"): ("small", "ear34"), ("CBS", "W2"): ("small", "earclose"),
        ("FLD", "W1"): ("drop", "ear34"), ("FLD", "W2"): ("drop", "earclose")}
NECK = ("she wears {what} IN PLACE OF the plate's necklace: {chain} follows exactly the same path round her neck as the plate's chain, and {front} "
        "sits exactly where the plate's pendant is. The plate's own chain, bail and square pendant are gone completely.")
SETNECK = "ONLY the necklace from IMAGE 1 (the set's earrings are NOT in this picture)"
SW = {"MCP": (NECK.format(what="the necklace from IMAGE 1", chain="its fine gold cable chain", front="its pendant, lying level,"),
              "SIZE: the pendant is about 12mm wide and 9mm tall: exactly as WIDE as the plate's square pendant and a little less tall, never larger. The chain is as fine as the plate's chain."),
      "WPN": (NECK.format(what="the necklace from IMAGE 1", chain="its fine waved gold chain", front="the middle of its fringe of five pears"),
              "SIZE: the middle pear is exactly the size of the plate's square pendant, about 10mm long, and the end pears are about half that; the whole fringe of five spans only about three times the plate pendant's width, clearly narrower than her mouth. The waved chain is as fine as the plate's chain."),
      "RBS": (NECK.format(what=SETNECK, chain="its fine gold cable chain", front="its round pendant, hanging from its one small ring,"),
              "SIZE: the round pendant is about 9mm across: exactly the size of the plate's square pendant, never larger. The chain is as fine as the plate's chain."),
      "TBS": (NECK.format(what=SETNECK, chain="its fine gold cable chain", front="its trillion pendant, point down, the chain meeting it at its two upper corners,"),
              "SIZE: the trillion pendant is about 10mm across: exactly the size of the plate's square pendant, never larger. The chain is as fine as the plate's chain."),
      "CBS": (NECK.format(what=SETNECK, chain="its fine gold cable chain", front="its cushion pendant, hanging square from its one small ring,"),
              "SIZE: the cushion pendant is about 10mm across: exactly the size of the plate's square pendant, never larger. The chain is as fine as the plate's chain.")}
STUD = ("she wears ONE stud from IMAGE 1 IN PLACE OF the plate's pink octagon stud, in the same piercing in the same earlobe{pt}. The plate's pink stud is gone "
        "completely. There is NO necklace, NO chain and NO pendant anywhere in this picture.")
STUDSIZE = ("SIZE: the stud is about {mm}mm across: exactly the size of the plate's stud, about half the width of her earlobe, the bare lobe showing all round it; "
            "never larger. Its stone is CLEAR and colourless, never pink.")
DROP = ("she wears ONE earring from IMAGE 1 IN PLACE OF the plate's hoop: its top stone sits on the earlobe exactly where the hoop goes in, and its line of "
        "four stones hangs straight down from there. The plate's hoop and its pear are gone completely.")
DROPSIZE = ("SIZE: each of the four round stones is exactly the size of the plate's small clear pear stone, about 6mm; the whole earring hangs only about "
            "30mm, about half the height of her ear, ending well above her jaw line; never larger.")

def swapped(k, shot):
    s = S[k]; fam, pk = SWAP[(k, shot)]; plate = PLATES[fam][pk]
    hero = A[s["mhero"] if shot == "W2" and s.get("mhero") else f"{k}_H"]
    if fam == "pend":
        change, size = SW[k]; absent = "No earrings."
    elif fam == "small":
        change = STUD.format(pt=", set point down, its flat side at the top and its point at the bottom" if k == "TBS" else "")
        size = STUDSIZE.format(mm="9" if k == "RBS" else "10"); absent = "Only ONE stud in this ear, no second earring."
    else:
        change, size = DROP, DROPSIZE; absent = "No necklace. Only ONE earring in this ear, no second earring."
    p = (f"SHOT: The same worn photograph as IMAGE 2, 4:5 vertical, full bleed, with its jewellery changed.\n\n"
         f"THE PRODUCT: IMAGE 1 is our approved packshot of this exact piece and the ONLY authority on what it is: copy its construction, proportions, "
         f"metal colour and stone colour EXACTLY; ignore its cube and its background. IMAGE 2 is a finished photograph from our own shoot, showing "
         f"{SHOWS[(fam, pk)]}. IMAGE 2 is the authority on EVERYTHING else in this picture: the model, her skin, the camisole, the hair, the pose, the "
         f"camera position, the crop, the ground and the light, AND the SIZE of the jewellery. Keep this picture exactly as IMAGE 2, with ONE change: {change}\n\n"
         f"CONSTRUCTION LOCK: {s['lock']} {s['neg']}\n\n{size}\n\n"
         f"ABSENCE LIST: No eyes, no eyebrows, no forehead. No second piece of jewellery, no watch, no rings. {absent} No nail polish colour. "
         f"No props, no flowers. Metal: {METAL[s['metal']]}. {END}")
    return [hero, plate], p

def P(k, plate, shot):
    if plate == "block" and shot == "H" and S[k].get("hplate"):   # a packshot laid out like an approved one (FLD hangs like the fish drops)
        return A[S[k]["hplate"]]
    neck = S[k]["kind"] in ("necklace", "set") and ((plate == "block" and shot == "H") or (plate == "macro" and shot in ("M", "MN") and not (S[k]["kind"] == "set" and shot == "M")))
    return PLATES["neck" if neck else FAM[k]][plate]

LIGHT = ("Soft large key from camera-left, one soft shadow, plus ONE small hard specular kicker from the right, so the metal shows a bright "
         "moving highlight and a dark rolled edge on every curve, and every stone shows internal sparkle as crisp white facet reflections, small and "
         "round as a real camera records them, never flat colour.")
MODEL = ("THE PLATE: A young Indian woman, late twenties, warm mid-brown skin with golden undertones. Long dark brown hair in loose natural waves. "
         "Bare shoulders, marigold-saffron silk camisole with narrow spaghetti straps. Nails short, bare, pale nude, no polish colour. "
         "Warm cream seamless with a gentle gradient falloff, never sand, tan, beige or golden. Soft large key from camera-left, one soft shadow.")
LIP = "CROP: The frame is cut straight across just ABOVE THE UPPER LIP. NO eyes, NO eyebrows, NO forehead anywhere in this picture."
# 12 Nov: the old ending named creases, fold lines and aged paper to forbid them, and two worn frames in a row came out as old folded prints
# (naming a thing primes it): it now describes the clean picture it wants instead.
END = ("No lettering, no watermark, no logo, no tag, no size sticker anywhere in frame. The picture runs edge to edge as a crisp, clean, "
       "modern digital studio photograph, shot today on a high-resolution digital camera.")
NOUN = {"earring": "pair of earrings", "earcuff": "ear cuff", "bangle": "rigid bangle", "cuff": "open cuff bracelet", "set": "set (the necklace and its pair of earrings)"}
METAL = {"gold": "warm 18k gold tone, never brassy, orange or greenish", "silver": "bright rhodium silver tone, never grey or dull, never gold",
         "two-tone": "polished gold tone and bright silver tone exactly where IMAGE 1 shows them",
         "tri-tone": "rose-gold tone, bright silver tone and warm gold tone exactly where IMAGE 1 shows them",
         "rose": "soft rose-gold tone, a pinkish gold, never copper-orange, never yellow gold, never silver",
         "palegold": "a pale, light yellow gold tone, soft and lemony as on the stock, never deep orange 18k, never brassy, never greenish, never rose, never silver"}

def refs(s, plate, hero=None, worn=False, body=False):   # body: a worn frame, so the close packshot must not set the size        # plate: the plate's media id, from P()
    if worn and hero and s.get("wref") == "hero":                # the supplier photo kept leaking its backdrop into worn frames
        return ([hero, plate], "IMAGE 1 is our approved packshot of this exact piece and the ONLY authority on what it is: copy its construction, "
                "proportions, metal colour and stone colour EXACTLY; ignore its cube and its background. IMAGE 1 is a close view, "
                "so the piece's SIZE in this picture comes ONLY from the SCALE TEST below.", 2)
    ids = [R[s["ref"]]]
    names = (("IMAGE 1 is a phone photograph of the actual piece and the ONLY authority on what it is: " if s.get("src") == "phone" else
              "IMAGE 1 is the supplier's own product photograph of this exact piece and the ONLY authority on its design: ")
             + "copy its construction, its metal colour and its stone colour EXACTLY" + (s.get("colour_note", "")) + "; "
             + (re.sub(r"\s*IMAGE 2 [^.]*\.", "", s["note"]) if hero else s["note"]))     # with the packshot as IMAGE 2, the note's own IMAGE 2 line goes
    if hero:
        # 13 Dec: worn frames came back 1.2 to 2.3 times too big while IMAGE 2 was "the authority on its size" (a close view), as in the house
        # build, a worn frame now takes the piece's size ONLY from the scale test
        ids.append(hero); names += ((" IMAGE 2 is our approved packshot of this exact piece: the authority on its construction, proportions, metal colour and finish;"
                                     " the piece in this picture must match it exactly. IMAGE 2 is a close view, so the piece's SIZE in this picture comes ONLY from the SCALE TEST below.")
                                    if body else
                                    (" IMAGE 2 is our approved packshot of this exact piece: the authority on its size, proportions, metal colour and finish;"
                                     " the piece in this picture must match it exactly."))
    elif s.get("det"):
        ids.append(R[s["det"]]); names += s.get("detname", " IMAGE 2 is a close detail of the same piece.")
    return ids + [plate], names, len(ids) + 1

def prompt(k, shot):
    if (k, shot) in SWAP:
        return swapped(k, shot)
    s = S[k]; kind = s["kind"]; m = METAL[s["metal"]]; hero = A.get(s["mhero"] if shot in ("M", "W2") and s.get("mhero") else f"{k}_H") if shot != "H" else None
    if shot in ("H", "E"):
        eh = shot == "E" and s.get("ehero")        # a set whose earrings packshot is made from its approved set packshot
        ids, rn, n = refs(s, P(k, "block", shot), hero if eh else None, worn=bool(eh))
        what = (f"ONE {s.get('noun') or NOUN.get(kind, kind)} only, {s['place']}" if shot == "H" else
                f"ONLY the PAIR OF EARRINGS from this set (the necklace is NOT in this picture), {s['eplace']}")
        p = (f"SHOT: Straight-on e-commerce packshot, 4:5. {what}, on a cream plaster cube. "
             f"Camera close, a little above the cube's top face, looking down at about thirty degrees. Macro-sharp on the metal.\n\n"
             f"THE PRODUCT: {rn} IMAGE {n} is here ONLY for the plinth, the camera distance, the background and the light: copy its cube and its framing exactly and ignore everything else about it.\n\n"
             f"CONSTRUCTION LOCK: {s['lock']} {s['neg']}\n\nSCALE TEST: {s['scale']} The piece keeps its true small size against the cube, never enlarged.\n\n"
             f"GROUND: The cream plaster cube fills the lower half of the frame, large and close; flat faces, softly rounded corners, fine plaster grain. "
             f"Warm cream seamless behind with a gentle gradient falloff, never sand, tan, beige or golden. {LIGHT}\n\n"
             f"ABSENCE LIST: No hand, no fingers, no model, no fabric, no props, no flowers, no box. "
            f"{'No jewellery other than this necklace and its two earrings.' if kind == 'set' and shot == 'H' else 'No second piece of jewellery.'} Metal: {m}. {END}")
    elif shot in ("M", "MN"):
        ids, rn, n = refs(s, P(k, "macro", shot), hero, worn=True)      # worn=True only matters for wref "hero" pieces
        p = (f"SHOT: Extreme macro, 4:5, of {s['nmacro' if shot == 'MN' else 'macro']}, resting on the top face of a cream plaster cube. Camera very close; the piece fills about two thirds of the frame; "
             f"razor-sharp on the stones and the metal edges, the rest falling softly out of focus.\n\n"
             f"THE PRODUCT: {rn} IMAGE {n} is the authority for the plaster, the background and the light only.\n\n"
             f"CONSTRUCTION LOCK: {s['lock']} {s['neg']}\n\nSCALE TEST: {s['scale']}\n\nLIGHT: {LIGHT}\n\n"
             f"ABSENCE LIST: No hand, no ear, no model, no fabric, no props. No second piece of jewellery."
             f"{' Only ONE earring is in this picture: its partner from the pair is NOT in frame, no second post, no second stone.' if kind in ('earring', 'set') and shot == 'M' else ''}{' Only the necklace is in this picture, no earrings.' if shot == 'MN' else ''}"
             f" Metal: {m}. {END}")
    else:
        if shot == "P":
            plate = "ring"
            sh = (f"SHOT: A size photograph, 4:5 vertical, full bleed: {s['palm']}. The model's hand is turned PALM UP and held nearly LEVEL in front "
                  "of the warm cream background, as if offering the piece, fingers together and gently curved, never raised upright like a wave or a "
                  "stop sign; the camera close and a little above, looking down into the palm, so the piece rests in it naturally and "
                  "is legible and is seen at its TRUE small size against the palm and the fingers.")
            crop = "Inside the frame: the open palm, the fingers and the wrist only. No face, no neck, no camisole."
            where = "resting in her open palm, NOT worn"
        elif kind in ("bracelet", "bangle", "cuff"):
            plate = "wrist"   # 12 Nov: no longer asks for the piece "large" (the cuff's stones came out twice their size)
            # 13 Nov: no more "camera close" for worn frames: the whole hand and wrist stay in frame, so the piece is drawn in proportion to them
            sh = (f"SHOT: A worn photograph: the model's forearm lying across her body, the wrist forward and square to camera, the whole hand and the forearm in frame, the {kind} a small accent at its true size against the wrist. 4:5 vertical, full bleed."
                  if shot == "W1" else
                  f"SHOT: A worn photograph: the hand raised and resting flat against the opposite shoulder, the BACK of the wrist square to camera, the whole hand and the forearm in frame, the {kind} {'sitting loosely around' if kind in ('bangle', 'cuff') else 'lying on'} the wrist at its true small size against it. 4:5 vertical, full bleed.")
            crop = LIP + " Inside the frame: chin, neck, collarbones, shoulder, forearm and hand."
            where = "worn on ONE wrist" + (f", {s['wear']}" if s.get("wear") else "")
        elif kind == "ring":
            plate = "ring"   # 12 Nov: W2 no longer asks for the ring "large" (rings came out up to twice their size)
            # 13 Nov: the whole hand stays in frame, so the ring is drawn in proportion to it (close framing made rings up to twice their size)
            sh = ("SHOT: A worn photograph: the model's hand raised and resting lightly on her collarbone, the WHOLE hand in frame, all its fingers and the wrist, the ring a small accent on one finger in true proportion to the hand. 4:5 vertical, full bleed."
                  if shot == "W1" else
                  "SHOT: Worn ring frame, 4:5: the BACK OF ONE HAND held up flat and square to camera in front of the collarbone, fingers together and relaxed, "
                   "the whole hand and the wrist in frame, so the ring on the ring finger is seen at its true small size against the hand.")
            crop = LIP + " Inside the frame: hand, fingers, wrist, collarbone and shoulder."
            where = s.get("where", "worn on the ring finger only")
        elif kind == "earcuff":
            plate = "earclose"
            sh = ("SHOT: A tight beauty close-up of the ear in profile, hair tucked behind it, the ear cuff on the middle of the outer rim large and legible. 4:5 vertical, full bleed."
                  if shot == "W1" else
                  "SHOT: A three-quarter profile portrait, the ear nearest camera sharp and centred, hair tucked behind it, the ear cuff legible on the outer rim. 4:5 vertical, full bleed.")
            crop = LIP + " Inside the frame: the ear, the jaw, the cheek below the nose, the neck and the shoulder. A cropped beauty detail, NOT a portrait."
            where = "worn on the middle of the outer rim of the ear, no piercing, nothing in the earlobe"
        elif kind == "set" and shot == "W1":
            plate = "ear34"
            sh = ("SHOT: A three-quarter profile portrait, the ear nearest camera sharp, hair tucked behind it, the earring clear on the lobe and the "
                  "necklace's pendant clear at the base of the throat, both at their TRUE small size. 4:5 vertical, full bleed.")
            crop = LIP + " Inside the frame: the ear, the jaw, the cheek below the nose, the neck, the collarbones and the shoulder. A cropped beauty detail, NOT a portrait."
            where = "the necklace around the neck and one matching earring in each earlobe"
        elif kind in ("earring", "set"):
            plate = "ear34" if shot == "W1" else "earclose"
            sh = ("SHOT: A three-quarter profile portrait, the ear nearest camera sharp and centred, hair tucked behind it, the earring clear in frame at its TRUE small size. 4:5 vertical, full bleed."
                  if shot == "W1" else
                  "SHOT: A tight beauty close-up of the ear and the jaw line, the camera brought close so every stone on the earring is countable. 4:5 vertical, full bleed.")
            crop = LIP + " Inside the frame: the ear, the jaw, the cheek below the nose, the neck, the collarbone and the shoulder. A cropped beauty detail, NOT a portrait."
            where = "worn in the earlobe: EXACTLY ONE earring in this ear, through a single piercing, never two earrings stacked on the same ear"
        else:
            plate = "ear34"
            sh = ("SHOT: A worn photograph, square to camera: the necklace at the base of the throat lying flat on the collarbones, centred. 4:5 vertical, full bleed."
                  if shot == "W1" else
                  "SHOT: A worn photograph, the head and shoulders turned a quarter to the side, the necklace following the collarbone, the camera close enough that the stones are clear, the piece still at its TRUE small size against the neck and the collarbone. 4:5 vertical, full bleed.")
            crop = LIP + " Inside the frame: chin, neck, collarbones, shoulders and upper chest."
            where = "worn around the neck"
        ids, rn, n = refs(s, P(k, plate, shot), hero, worn=True, body=True)
        p = (f"{sh}\n\n{crop}\n\nTHE PRODUCT: {rn} IMAGE {n} is the authority on the model, skin, garment, hair, ground and light: match it exactly, "
             f"but she wears ONLY the piece from IMAGE 1, {where}; any other jewellery in IMAGE {n} is removed.\n\n{MODEL}\n\n"
             f"CONSTRUCTION LOCK: {s['lock']} {s['neg']}\n\nSCALE TEST: {(s.get('pscale', '') + ' ' + s['scale']) if shot == 'P' else (s.get('wscale') or s['scale'])} The jewellery keeps its true small size against the body; it is read by bringing the camera closer, never by making the piece bigger.\n\n"
             f"ABSENCE LIST: No eyes, no eyebrows, no forehead. No second piece of jewellery, no watch, no other rings, no other earrings, no necklace unless it is the product. "
             f"No nail polish colour. No props, no flowers. Metal: {m}. {END}")
    if s.get("stoneless"):                 # a plain metal piece: drop the house lines about stones, so none are invented
        p = (p.replace(", its metal colour and its stone colour EXACTLY", " and its metal colour EXACTLY")
              .replace(", metal colour and stone colour EXACTLY", " and metal colour EXACTLY")
              .replace(", and every stone shows internal sparkle as crisp white facet reflections, small and round as a real camera records them, never flat colour.", ", never flat colour.")
              .replace("razor-sharp on the stones and the metal edges", "razor-sharp on the metal edges and the twist"))
    return ids, p

if __name__ == "__main__":
    items = [x.split(":") for x in sys.argv[1].split(",")]; start = int(sys.argv[2])
    reqs = []; idx = {}
    for i, (k, shot) in enumerate(items):
        ids, p = prompt(k, shot)
        reqs.append({"index": start + i, "params": {"model": "nano_banana_pro", "resolution": "2k", "aspect_ratio": "4:5", "prompt": p,
                     "medias": [{"value": v, "role": "image_references"} for v in ids]}})
        idx[start + i] = f"{k}_{shot}"
    json.dump(idx, open(f"{H}/idx_{start}.json", "w"))
    print(json.dumps(reqs, ensure_ascii=False))
