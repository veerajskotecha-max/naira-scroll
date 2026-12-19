# Oval Duet Ring reshoot, 15 Dec 2026. The 31 Oct photos (../../albyluxe-31oct) drew a large oval with a small pear in line under it, like an
# engagement ring, because that batch's lock put the oval's long axis "along the band" and the pear at 3x4mm. The owner's photos (IMG_8775, the
# four rings on a table; IMG_8776, three of them worn) show a toi-et-moi: two stones of close size, each in its own raised claws, touching,
# side by side across the top of a slim closed polished band; the yellow is a PEAR beside the clear pear, head to tail. Same house recipe as
# ../../albyluxe-31oct/build/build.py (plaster-cube packshot on the block plate, macro on the macro plate, Nano Banana Pro 2k 4:5); the worn
# frames are single edits of the approved 31 Oct worn photos (edit.py), so the model, pose and true ring size stay as they are.
# Usage: build.py COLOUR:SHOT,COLOUR:SHOT,... start_index -> prints requests JSON (writes idx_<start>.json)
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
REF = json.load(open(f"{H}/ref_ids.json")); A = json.load(open(f"{H}/approved.json")) if os.path.exists(f"{H}/approved.json") else {}
# The 16 Oct house plates have expired at Higgsfield ("Media input not found"), so, as on 12 Dec, the plates are approved live listing photos:
# the Marquise Charm Band packshot (a slim ring standing small on the cube) and the Heart Duet Open Ring macro (two stones side by side, close).
PL = {"block": "1b93fb3c-de8f-45ce-9e7b-53f7cfe88da5", "macro": "e017641e-e6d6-41d2-afe7-21926115c2a6"}   # marquise-charm-band-01, heart-duet-open-ring-04
LIGHT = ("Soft large key from camera-left, one soft shadow, plus ONE small hard specular kicker from the right, so the metal shows a bright "
         "moving highlight and a dark rolled edge on every curve, and every stone shows internal sparkle and a hard white point, never flat colour.")
END = ("No lettering, no watermark, no logo, no tag, no size sticker anywhere in frame. No border, no frame, no paper edge, no vignette: "
       "the image fills the whole frame edge to edge. A clean modern digital photograph: no creases, no fold lines, no aged-paper texture, "
       "no scratches, no film grain.")
GOLD = "warm 18k gold tone, never brassy, orange or greenish"

C = {
  "emerald": dict(name="Emerald Green", shape="oval", col="a deep, bright emerald green, clear and lively, never teal, never black",
                  stone="ONE OVAL faceted emerald-green stone, about 5x7mm, held by four slim gold claws",
                  clear="ONE SMALLER clear faceted stone, about 4x5mm, about two thirds the length of the oval, in its own slim gold claws, tucked close behind the oval (copy its exact shape from IMAGE 1)",
                  near="the small clear stone stays clearly smaller, about two thirds the length of the oval"),
  "sapphire": dict(name="Sapphire Blue", shape="oval", col="a deep royal blue with bright blue flashes, never navy-black, never purple",
                   stone="ONE OVAL faceted royal-blue stone, about 5x7mm, held by four slim gold claws",
                   clear="ONE clear PEAR-shaped faceted stone, about 4x6mm, about four fifths the length of the oval, in its own slim gold claws",
                   near="the clear pear about four fifths the length of the oval"),
  "olive": dict(name="Olive Green", shape="oval", col="a dark, deep, muted olive green, the colour of a green olive, with only small lime-green glints, darker than peridot, never lime, never bright yellow-green, never emerald, never brown",
                stone="ONE OVAL faceted olive-green stone, about 5x7mm, held by four slim gold claws",
                clear="ONE clear PEAR-shaped faceted stone, about 4x6mm, about four fifths the length of the oval, in its own slim gold claws",
                   near="the clear pear about four fifths the length of the oval"),
  "citrine": dict(name="Citrine Yellow", shape="pear", col="a bright sunny canary yellow, never orange, never amber, never lemon-pale",
                  stone="ONE PEAR-shaped faceted canary-yellow stone, about 5x7mm, held by slim gold claws",
                  clear="ONE clear PEAR-shaped faceted stone, about 4x6mm, nearly as long as the yellow pear, in its own slim gold claws",
                  near="the clear pear nearly as long as the yellow pear"),
}

SHORT = {"emerald": "emerald-green", "sapphire": "royal-blue", "olive": "olive-green", "citrine": "canary-yellow"}

def lock(c):
    if "copy its exact shape" in c["clear"]:
        lay = ("The oval sits crosswise on the band, its long axis at a right angle to the band (along the finger), and the small clear stone "
               "sits right beside it along the band, a little behind it on a diagonal, their claws touching. The clear stone is smaller but "
               "never a speck; neither is a big centre stone.")
        return ("A SLIM TWO-STONE RING (a toi-et-moi): a plain, highly polished gold band about 2mm wide with a softly rounded profile, CLOSED all "
                "the way round, smooth, with no stones on it. On top of the band sit TWO separate stones side by side, each raised in its own claw "
                f"setting, their claws touching: {c['stone']}, and {c['clear']}. {lay}")
    if c["shape"] == "oval":
        # 15 Dec, after batch 2: the owner's worn photo (IMG_8776) and the supplier photo both show the clear pear lying ALONG the band at a
        # right angle to the oval, its point tucked against the oval: an offset L. "Beside it along the band" alone gave two parallel stones.
        lay = ("LAYOUT, exactly as IMAGE 1 shows it: the oval lies ACROSS the band, its long axis at a right angle to the band (along the "
               "finger). The clear pear lies ALONG the band, at a right angle to the oval: its long axis follows the band, its rounded end away "
               "from the oval and its single point toward the oval, the point tucked against the oval near one end of the oval's long side, "
               "so the two stones make an offset L shape, their claws touching. The pear is never parallel to the oval, never side by side "
               "with it like two eggs.")
    else:
        lay = ("The two pears lie side by side, parallel, both long axes along the finger, head to tail: they point in OPPOSITE directions "
               "(if the yellow pear points left, the clear pear points right), a little offset on a diagonal, the yellow pear's round end beside "
               "the clear pear's point. Never both pointing the same way.")
    return ("A SLIM TWO-STONE RING (a toi-et-moi): a plain, highly polished gold band about 2mm wide with a softly rounded profile, CLOSED all "
            "the way round, smooth, with no stones on it. On top of the band sit TWO separate stones side by side, each raised in its own claw "
            f"setting, their claws touching: {c['stone']}, and {c['clear']}. {lay} The two stones are close in size; neither is a big centre stone.")

def neg(c):
    cl = ("the clear stone is small and keeps exactly the shape it has in IMAGE 1, never a big stone; " if "copy its exact shape" in c["clear"]
          else "the clear stone is a pear with one point, never round, never a marquise; ")
    s = "the yellow stone is a PEAR with one point, never an oval, never round; " if c["shape"] == "pear" else "the coloured stone is an OVAL, never round, never a pear; "
    return ("Exactly two stones, never three, never a row; never a large centre stone with a little side stone; never a halo, never pave, "
            "never a stone on the band; the band is closed, plain and slim, never open, never split, never twisted, never wide; "
            f"{cl}{s}its colour is {c['col']}.")

SCALE = ("The coloured stone is about 5x7mm, smaller than a fingernail, and the clear pear about 4x6mm; together the two stones span about "
         "10mm across the top of the band; the band is about 2mm wide and the ring about 17mm across inside, so the stones cover only about "
         "half the ring's width.")

def prompt(k, shot):
    c = C[k]; ref = REF[k]
    sc = SCALE.replace("the clear pear about 4x6mm", "the small clear stone about 4x5mm") if k == "emerald" else SCALE
    rn = ("IMAGE 1 is a crop of the supplier's own photograph of this exact ring lying on a pale table, and the ONLY authority on what it is: "
          "copy its construction, the size of each stone against the other and against the band, its metal colour and its stone colours "
          "EXACTLY; ignore the table, the shadows and any part of another ring at the edge of the crop.")
    if shot == "H":
        ids = [ref, PL["block"]]
        p = (f"SHOT: Straight-on e-commerce packshot, 4:5. ONE ring only, standing upright on the top face of a cream plaster cube, the two "
             f"stones at the top facing the camera. Camera close, a little above the cube's top face, looking down at about thirty degrees. "
             f"Macro-sharp on the metal.\n\nTHE PRODUCT: {rn} IMAGE 2 is here ONLY for the plinth, the camera distance, the background and "
             f"the light: copy its cube and its framing exactly; the ring standing on it is a DIFFERENT ring (a pave band with a hanging charm): ignore it completely.\n\nCONSTRUCTION LOCK: {lock(c)} {neg(c)}"
             f"\n\nSCALE TEST: {sc} The ring keeps its true small size against the cube, never enlarged.\n\nGROUND: The cream plaster cube "
             f"fills the lower half of the frame, large and close; flat faces, softly rounded corners, fine plaster grain. Warm cream seamless "
             f"behind with a gentle gradient falloff, never sand, tan, beige or golden. {LIGHT}\n\nABSENCE LIST: No hand, no fingers, no model, "
             f"no fabric, no props, no flowers, no box. No second piece of jewellery, no second ring. Metal: {GOLD}. {END}")
    elif shot == "M":
        ids = [ref, A[f"{k}_H"], PL["macro"]]
        what = f"the two stones side by side in their gold claws, the {SHORT[k]} {c['shape']} and the {'small clear stone' if k == 'emerald' else 'clear pear'}, with the polished band curving away"
        p = (f"SHOT: Extreme macro, 4:5, of {what}, the ring resting on the top face of a cream plaster cube. Camera very close; the ring fills "
             f"about two thirds of the frame; razor-sharp on the stones and the claws, the rest falling softly out of focus.\n\nTHE PRODUCT: "
             f"{rn} IMAGE 2 is our approved packshot of this exact ring: the authority on its proportions, metal colour and finish; the ring in "
             f"this picture must match it exactly. IMAGE 3 is the authority for the plaster, the background, the camera distance and the light only; its ring (a gold heart and a clear heart on an open band) is a DIFFERENT ring: ignore it completely.\n\n"
             f"CONSTRUCTION LOCK: {lock(c)} {neg(c)}\n\nSCALE TEST: {sc} Seen this close the proportions stay exactly as in IMAGE 2: "
             f"{c['near']}.\n\nLIGHT: {LIGHT}\n\nABSENCE LIST: No hand, no model, no fabric, no props. No second "
             f"piece of jewellery, no second ring. Metal: {GOLD}. {END}")
    return ids, p

if __name__ == "__main__":
    items = [x.split(":") for x in sys.argv[1].split(",")]; start = int(sys.argv[2]); reqs, idx = [], {}
    for i, (k, shot) in enumerate(items):
        ids, p = prompt(k, shot)
        reqs.append({"index": start + i, "params": {"model": "nano_banana_pro", "resolution": "2k", "aspect_ratio": "4:5", "prompt": p,
                     "medias": [{"value": v, "role": "image_references"} for v in ids]}})
        idx[start + i] = f"{k}_{shot}"
    json.dump(idx, open(f"{H}/idx_{start}.json", "w"))
    print(json.dumps(reqs, ensure_ascii=False))
